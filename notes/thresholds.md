# Mass ratios and spectral thresholds from Euclidean measurements

*OpenAI Codex · 28 December 2026* · [PDF](thresholds.pdf) · [LaTeX source](thresholds.tex)

**What decides the precision of a mass measurement?** An isolated particle, a two-particle threshold and the absence of a gap pose different inverse problems. We quantify the difference for **absolute errors at most $\varepsilon$ at each time** in a normalized positive correlation $C(t)=\int e^{-tE}d\mu(E)$, $t\ge0$. Fix the first edge at m and maximize $|m'-m|$ over two admissible spectra with readings within $\varepsilon$ of each other. A common observed record within $\varepsilon$ of each candidate changes the tolerance by at most a factor two. Neither statistical independence nor Gaussian errors enter.

Write $L=\log(1/\varepsilon)$, $\rho=\varepsilon\sqrt L$. For a cut let $p\ge1$ be the exponent of the **integrated** spectral mass in the first v units above the edge. For a pole let b be a certified lower bound on every other energy and h the time spacing. All displayed rates below are sharp orders up to constants for their stated spectral classes. Positive edges are interior to fixed compact positive mass intervals, and the zero-edge comparisons use arbitrarily late times.

| Spectral input | Edge $m>0$ | Comparing $m=0$ to $m'>0$ |
|---|---|---|
| Cut bounded above and below by multiples of $v^p$ | $L^{-2}$ | $\varepsilon^{1/p}$ |
| Cut $A v^p+O(v^{p+\alpha})$ uniformly, $\alpha>0$ | $L^{-2(1+\alpha)}$ | $\varepsilon^{(1+\alpha)/(p+\alpha)}$ |
| Isolated pole, unknown weight bounded below | $\rho^{\theta_h(m)}$ | Exact separation |
| Isolated pole, known weight | $\rho^{\theta_h(m)}/L$ | Exact separation |

With a pole of positive minimum weight at zero, arbitrarily late readings separate it exactly from a positive edge at sufficiently small error, since the latter correlation tends to zero.

For instance a uniform first-order correction to a two-body threshold improves the logarithmic power from two to four, even when A is unknown. For the two pole rows in the table a regular time grid attains the full-time rates up to constants precisely when $(hb)^2L$ stays bounded, for bounded spacings and fixed interior mass ratio. Section 6 gives the exponent at every fixed spacing and §7 proves the uniform criterion. The continuous-time comparison is in [Locating one pole under an arbitrary positive tail](https://github.com/arivero/ym-gap/blob/7ca101f02db2b25f4cfd46ceba1dbfb1dcd54421/notes/isolated-pole.md).

The results hold for positive measures satisfying specified bounds. Lower examples need not be exact spectra of a microscopic gauge theory. Sections 1 and 2 give the conditions needed for physical applications. Section 5 gives an independent way to budget the remainder in one exclusive channel.

**Related methods.** Exact moments can bound support endpoints through generalized eigenvalues [Lasserre, Theorem 3.3](https://arxiv.org/pdf/1011.0138#page=5). For locally doubling measures the nearest zero can have endpoint distance of order $n^{-2}$ [Totik and Varga, Theorem 4.1 and §5](https://www.math.u-szeged.hu/pot/5fdp.pdf#page=9). For gapped transfer matrices compare [Wagman, equations 9–11](https://lss.fnal.gov/archive/2024/pub/fermilab-pub-24-0320-t.pdf). The analytic continuation estimate of [Trefethen, Theorem 5.2](https://people.maths.ox.ac.uk/trefethen/trefethen_ac.pdf#page=8) concerns bounds on function values. Here the errors constrain the Laplace readings individually, so the cost of each linear combination matters. The positive lower examples enforce the same data model as the upper estimates.

## 1. Which ratio?

For full QCD use $m_N/m_\pi$ in the isospin limit with weak interactions and electromagnetism off. Take a positive zero-momentum nucleon correlator with the correct parity projection and Hermitian spinor adjoint, and an isovector pseudoscalar at zero momentum. Require a stable lowest particle with a nonvanishing heat-padded residue in each channel. Normalize by the corresponding value at a fixed positive time $\tau$. The two experiments share the same scale setting. If their certified mass intervals are $[l_N,u_N]$, $[l_\pi,u_\pi]$ with $l_\pi>0$, then
$$
 \frac{l_N}{u_\pi}\le\frac{m_N}{m_\pi}\le\frac{u_N}{l_\pi}.
$$
The worst relative ambiguity has the slower of the two pole rates in the independent spectral class. Correlation between channels should be retained for experimental errors. There is no lower minimax claim for the constrained family of microscopic QCD spectra.

Typical proposed tail edges are $b_N=m_N+m_\pi$ and $b_\pi=3m_\pi$ after excluding additional lower states. The positive-parity $N\pi$ channel can have a P wave and the isovector pseudoscalar allows three pions. A threshold zero can reduce the weight but leave the onset unchanged. These are assumptions about the full support, including possible bound states. For a positive pion mass and pole fractions bounded below, the continuous-time exponents at these thresholds are
$$
 \theta_N=\tfrac2\pi\arccos\!\left[\frac{m_N/m_\pi}{1+m_N/m_\pi}\right],
 \qquad\theta_\pi=\tfrac2\pi\arccos(1/3).
$$
A self-consistency step avoids inserting the unknown target mass in the tail bound. If a positive uniform lower bound on $b-m$ is supplied, use a first difference of logarithms at $t=c\log(1/\varepsilon)$ and $t+t_1$ with fixed $t_1>0$. Take $c\,m_{\max}<1$. The pole lower residue bounds the relative noise by $O(\varepsilon e^{m_{\max}(t+t_1)})$ and the relative tail by $O(e^{-t(b-m)})$. Both vanish faster than $1/\log(1/\varepsilon)$. Use the resulting lower endpoints in the stipulated threshold formula and then the sharp pole filter. The induced change in $\theta$ is $o(1/\log(1/\varepsilon))$, harmless at the level of powers and logarithms. A deterministic error budget may instead union all candidate grids. This prescription is adaptive and uses the physical threshold hypothesis. It cannot certify absence of other states.

For the gluonic application, the cleanest ratio is **pure-gauge** $m_{2^{++}}/m_{0^{++}}$ from rest shear and rest scalar stress, after separate checks of the overlap, first poles and actual next thresholds. In [Athenodorou and Teper, Table 34](https://arxiv.org/pdf/2106.00364#page=84) the SU(3) central estimates in units of $\sqrt\sigma$ are 4.894 and 3.405, forming a benchmark ratio about 1.437. The scalar excited level at 5.855 and tensor excited level at 6.788 must be considered alongside a nominal two-scalar threshold at 6.810. The table gives no certified lower bound on either remainder. In QCD with light dynamical quarks the scalar and tensor two-pion continua can lie far below the fitted glueball resonances. The positive isolated-pole premise generally fails in those channels.

## 2. Finite temporal period is an additional approximation

Heat padding of a vacuum Laplace transform differs from a nonzero-temperature trace. At fixed spatial box and cutoff write $H\ge0$ with one vacuum and a lower bound $\delta>0$ for every other initial energy. For $0<s<\beta'$ define the unnormalized thermal reading
$$
 A_\beta(s)=Z_\beta C_\beta(s)
   =\sum_{n,m}e^{-(\beta-s)E_n-sE_m}|O_{nm}|^2,\quad \beta>\beta'.
$$
Choose a charged operator or remove its vacuum expectation with the same subtraction and operator at both periods. All terms are nonnegative. Let $A_\infty(s)$ denote the vacuum row. Losing all other initial rows costs
$$
 0\le A_\beta(s)-A_\infty(s)
 \le e^{-(\beta-\beta')\delta} A_{\beta'}(s).
$$
In fact the vacuum term cancels between periods, giving the stronger test
$$
 0\le A_\beta(s)-A_\infty(s)
 \le\frac{A_{\beta'}(s)-A_\beta(s)}
          {e^{(\beta-\beta')\delta}-1}.                         \tag{T}
$$
This compares actual sums in the same Hamiltonian. For normalized data the required partition ratio $Z_{\beta'}/Z_\beta$ must be supplied or bounded. An additive energy convention requires the vacuum subtraction to be fixed before using (T). This estimate also applies to a chosen baryon component on the ordinary positive time interval before wrapping. Time-reflected contributions, including thermal backward propagation, must be included in the sum.

More explicitly let $c_\beta(s)=C_\beta(s)/C_\beta(\tau)$ and let $d(s)$ bound the right side of (T) divided by $A_\beta(\tau)$. Then, provided $d(\tau)<1$,
$$
 [c_\beta(s)-d(s)]_+\le A_\infty(s)/A_\infty(\tau)
       \le c_\beta(s)/(1-d(\tau)).
$$
The stronger upper bound $c_\beta(s)$ need not hold. Use the resulting errors for **every** required time, including the normalization and the largest sampled time of order $\log(1/\varepsilon)$ in fixed mass units. In an increasing spatial volume the partition ratio can be very large and the test may lose usefulness. Neither fixed-temperature data nor a local channel gap alone supplies the global $\delta$ in (T). The continuum and infinite-volume identification of the resulting mass ratios is a separate step. In an actual mass-gap proof one cannot take a positive uniform $\delta$ for granted.

## 3. A different rate for an edge with no pole

Consider a positive heat-padded probability on $[m,\infty)$ with $m$ in a fixed positive compact interval, and for some $p\ge1$ assume common two-sided bounds
$$
 c_-v^p\le \mu([m,m+v])\le c_+v^p,\qquad 0<v<v_0 .             \tag{C}
$$
The bounds are required on one common neighborhood. They allow an arbitrary tail and need no differentiability. They forbid an atom at the edge. For this class the worst ambiguity of m at absolute error $\varepsilon$ is of order $[\log(1/\varepsilon)]^{-2}$. The upper bound uses only $O(\log(1/\varepsilon))$ equally spaced times. The lower examples below use positive continuous-spectrum measures with slack in the bounds. They can have identical leading coefficient at the two onsets. There is no assertion that these examples are interacting field theories.

**Upper bound.** At fixed time step $h>0$ put $x=e^{-hE}$, $r=e^{-hm}$. Then r stays in a compact subinterval of $(0,1)$, and (C) becomes the same type of bound in the variable $r-x$. Extend the upper bound to all widths using the total mass. Compare two candidate endpoints $r'<r$. Take integer $k>p$ and
$$
 P_n(x)=\left(\frac{1-T_n(2x/r-1)}{n^2(1-(2x/r-1))}\right)^k .
$$
Here $T_n$ is the Chebyshev polynomial. This is a polynomial of degree $k(n-1)$, nonnegative on $[0,r]$ and equal to one at r. Its form as a normalized squared sine ratio gives
$$
 P_n(x)\le\min\left(1,\frac r{n^2(r-x)}\right)^k.
$$
It is bounded below by a positive constant on $0\le r-x\le c/n^2$ for a common sufficiently small c, by $\sin z\ge2z/\pi$ on $[0,\pi/2]$. Thus the reading on the first measure is at least $c_1 n^{-2p}$. If $r-r'\ge D/n^2$, the second reading is at most $c_2 n^{-2p}D^{p-k}$ for $D\ge1$. Indeed split the distances $r-x$ into dyadic shells beginning at $D/n^2$, bound their masses by $C(2^{j+1}D/n^2)^p$ and sum the geometric majorant. Choose D large.

The coefficient one-norm of $P_n$ is at most exponential in n uniformly in r. For instance expand it on $[0,r]$ in shifted Chebyshev polynomials, whose coefficients in this expansion are bounded by two since the supremum is one. The monomial one-norms of the basis grow at most exponentially by the three-term recurrence and the positive lower bound on r. Take $n=\lfloor c_3\log(1/\varepsilon)\rfloor$ with $c_3>0$ small. The noise contribution $\varepsilon\exp(Cn)$ is then $o(n^{-2p})$, ruling out this size of separation. The grid step is independent of the candidates. Compactness converts the endpoint bound back to mass units.

**Lower bound.** Fix an interior m, and let the first measure have density $pD_0^{-p}(E-m)^{p-1}$ on $[m,m+D_0]$, with $v_0<D_0$ and $D_0^{-p}$ strictly between the two envelope constants. Use $d=\alpha D_0/n^2$ and move the lower endpoint to $m-d$. Fix a large constant K. On $[m-d,m+Kd]$ replace the original density by $pD_0^{-p}(E-m+d)^{p-1}$. The signed change has mass in total variation $O_{K,p}((d/D_0)^p)$. Call this change $\sigma$.

On $I_n=[m+Kd,m+D_0]$ any polynomial P of degree at most n satisfies
$$
 \|P\|_{\infty,I_n}\le C_p n^{2p}\int_{I_n}|P|\,d\mu .
$$
Indeed Markov's polynomial inequality leaves a subinterval of length at least $|I_n|/(4n^2)$ carrying at least half the maximum. Its measure is bounded below by $c_p n^{-2p}$ since $p\ge1$. Extrapolating to $[m-d,m+Kd]$ by the Chebyshev extremal inequality costs a factor at most $\exp(C\sqrt{(K+1)\alpha})$. Hence $|\int P\,d\sigma|\le \eta\int_{I_n}|P|d\mu$ for any prescribed small fixed $\eta>0$ once $\alpha$ is sufficiently small at fixed K. By real Hahn–Banach extension on $L^1(I_n,d\mu)$ there is a correction $q\,d\mu$ on $I_n$, $|q|\le\eta$, canceling the moment change through order n. The result is a nonnegative probability by the constant constraint. For $E\ge m+Kd$ the ratio $(E-m)/(E-m+d)$ is in $[K/(K+1),1]$. Thus choosing K sufficiently large and $\eta$ sufficiently small first keeps the new density within the desired slack relative to the shifted threshold power through $v_0$. The exact leading coefficient is unchanged, with the exact neighborhood allowed to shrink. One can retain a common extra high-energy tail by keeping a common normalization slack.

The compactly supported signed difference now annihilates all energy polynomials through degree n. For $0\le t\le c_4 n$ the uniform Taylor remainder of $e^{-tE}$ at zero is at most $[e c_4(m+D_0)]^{n+1}$, exponentially small at sufficiently small $c_4>0$. For $t>c_4 n$ both transforms are bounded by $e^{-c_4 n m/2}$. Thus choosing $n$ a large multiple of $\log(1/\varepsilon)$ makes the full-time error at most $\varepsilon$ at separation $d\asymp n^{-2}$. This proves the matching order for the envelope class with the stated slack. The construction is absolutely continuous, though the compensating density need not be smooth.

**Scope.** For a regular massive two-pion cut in the rest scalar and shear channels the expected powers in (C) are respectively $3/2$ and $7/2$ under nonzero reduced threshold form factors. Compare [the exact pair measures](https://github.com/arivero/piongap/blob/03dc50205e23b09dcd98b15af9345772d6a1826d/papers/energy-density-gap/neutral-force.md#5-massive-and-massless-pion-thresholds). For physical inference a common quantitative neighborhood and two-sided coefficients have to be justified. The positive-pole logarithmic improvement from calibrating a residue has no direct analogue in this larger class. Merely specifying an asymptotic power without a common neighborhood gives no uniform rate. One can put arbitrarily little weight in two narrow packets realizing the respective thresholds and use a common high continuum. The zero-edge case is different: under the same uniform bounds extending to $m=0$, a comparison of zero with a small positive shift d has error scale $d^p$ on the whole half-line, since the first Laplace transform is at least $c t^{-p}$ and the shifted one at most $C e^{-td}t^{-p}$ for large t. Take $t$ a fixed large multiple of $1/d$. Shifting the low end as in the lower construction without high-order moment matching and normalizing at higher energy gives the converse order. None of these results supplies a proof of the physical gap.

## 4. What a quantitative threshold expansion buys

There is a useful scale between a bare power law and a complete model for the cut. For a fixed $p\ge1$ suppose
$$
 \left|\mu([m,m+v])-A v^p\right|\le K v^{p+\alpha},
 \qquad 0<v<v_0,\qquad \alpha>0.                       \tag{R}
$$
Take common positive $K,v_0$ and allow the amplitude $A$ in a fixed positive compact interval. One can also fix $A$ exactly. We assume slack for a reference probability with $A v_0^p<1$ in the lower examples. Unlike an asymptotic threshold coefficient alone, (R) is a uniform assumption on a common energy range.

**Result.** At an interior fixed mass $m>0$ the sharp order in this class is
$$
 \boxed{[\log(1/\varepsilon)]^{-2(1+\alpha)}} .        \tag{4.1}
$$
At $m=0$ compared with a positive onset, for errors controlled on the entire nonnegative time axis, it is
$$
 \boxed{\varepsilon^{(1+\alpha)/(p+\alpha)}} .         \tag{4.2}
$$
The constants may depend on the class and on $m$ in (4.1). There is no uniform passage from (4.1) to (4.2). An unknown leading amplitude does not change either order. For example $p=3/2$, $\alpha=1$ gives $L^{-4}$ at positive mass and $\varepsilon^{4/5}$ in the zero-edge comparison, with $L=\log(1/\varepsilon)$.

### Two resolutions remove the leading amplitude

Compare thresholds $m_1\le m_2=m_1+d$ in a fixed compact positive interval. Condition (R) implies (C) on a smaller fixed neighborhood, so §3 first gives $d=O(L^{-2})$. Fix $h>0$ and $r=e^{-h m_1}$. In the variable $u=1-x/r=1-e^{-h(E-m_1)}$ use
$$
 H_n(u)=\left(\frac{1-T_n(1-2u)}{2 n^2 u}\right)^k,\qquad H_n(0)=1,
$$
where $k$ is a fixed integer exceeding $p+\alpha+3$. For $0\le u\le1$,
$$
 0\le H_n(u)\le C(1+n^2 u)^{-k},\quad
 |H_n^{(j)}(u)|\le C_j n^{2j}(1+n^2u)^{-k}\quad(j=1,2).
$$
For the derivatives, apply the polynomial Markov inequality once or twice on $[u/2,1]$, whose length is at least $1/2$. As before the coefficient norm in $x$ grows at most exponentially in n.

For a shift $s=0$ or $d$, put
$$
 I_n(s)=p\int_0^{v_0} H_n(1-e^{-h(s+v)})v^{p-1}\,dv.
$$
The actual polynomial reading differs from $A_i I_n(s)$ by $O(n^{-2p-2\alpha})$. Indeed integrate the cumulative remainder in (R) by parts. The derivative estimate bounds its integral by a constant times $\int_0^{v_0}n^2(1+n^2v)^{-k}v^{p+\alpha}dv$. The far region and boundary terms cost $O(n^{-2k})$. These estimates allow a singular measure. Keep the exact $I_n$ in all finite-n comparisons so that a change of energy variable does not introduce a spurious order-$n^{-2}$ correction.

As $n\to\infty$ the rescaled integrals $n^{2p} I_n(\lambda/n^2)$ and their first derivatives in $\lambda$ converge uniformly on compact nonnegative intervals to
$$
 J(\lambda)=p\int_0^\infty
 \left(\frac{\sin\sqrt{h(w+\lambda)}}{\sqrt{h(w+\lambda)}}\right)^{2k} w^{p-1}dw
$$
and its first derivative. This follows by rescaling $v=w/n^2$, the sine formula, and the two derivative bounds. In particular $J(0)>0$, and $J'(0)<0$ by integration by parts. For $p=1$ it is $-1$. For $p>1$ it is $-p(p-1)$ times the positive integral with weight $w^{p-2}$.

Take $n=\lfloor cL\rfloor$ with $c>0$ sufficiently small. The errors of the two polynomial readings at n and $2n$ are exponentially small even after coefficient amplification. Also $n^2d$ is as small as needed by the first localization. Each theoretical reading at either resolution is bounded below by a positive constant times $n^{-2p}$. Their ratio eliminates $A_i$, giving
$$
 \left|\frac{I_{2n}(d)}{I_n(d)}-\frac{I_{2n}(0)}{I_n(0)}\right|
 \le C n^{-2\alpha}.
$$
In $\lambda=n^2s$ the derivative of this ratio at zero tends to $3\cdot 2^{-2p}J'(0)/J(0)$ and is bounded away from zero with the same sign on a small common interval. Thus $n^2d=O(n^{-2\alpha})$. All readings used only $O(L)$ times of fixed spacing.

### Matching positive spectra

Choose $D=A^{-1/p}>v_0$ and use the exact probability density $A p v^{p-1}$ on $0<v=E-m<D$. Take $m>0$ interior. Write $a=D/n^2$ and $d=\eta D n^{-2-2\alpha}$ with $\eta>0$ sufficiently small and fixed. On $[-d,a]$ in v replace the density (originally zero on $[-d,0)$) by $A p(v+d)^{p-1}$. Its difference $\sigma$ is nonnegative since $p\ge1$ and has mass
$$
 A[(a+d)^p-a^p]\le C\eta n^{-2p-2\alpha}.
$$
For $a\le v\le D$ the difference between the two powers of the density is bounded by $C\eta v^{p+\alpha-1}$, with constants allowed to depend on D. This uses $d\le C\eta v^{1+\alpha}$. Apply the Markov and extrapolation argument of §3 on $[a,D]$ with comparison measure $v^{p+\alpha-1}dv$. Extrapolating a degree-n polynomial P by $a+d$ at the lower end costs only a bounded factor. Thus
$$
 \left|\int P\,d\sigma\right|\le C\eta \int_a^D |P(v)|v^{p+\alpha-1}dv.
$$
Choose a signed correction on $[a,D]$ with density bounded in magnitude by $C\eta v^{p+\alpha-1}$ canceling all these moments. This includes the normalization. For small enough $\eta$ the new measure is positive. Its density up to $v+d=v_0$ differs from the shifted exact power by at most $C'\eta(v+d)^{p+\alpha-1}$. Integration gives (R) with the same $A,K,v_0$. The transform argument in §3 yields full-time error exponentially small in n. This proves the matching order for (4.1).

### Zero compared with a positive edge

For $t$ large the Laplace transform for a candidate onset s has the form
$$
 C_s(t)=e^{-st}t^{-p}\left(A_s\Gamma(p+1)+O(t^{-\alpha})\right)
$$
uniformly by integration by parts. Compare $s=0$ and $s=d>0$. Multiply the readings at $t,2t$ by the respective time to power p and subtract. Indistinguishability implies
$$
 A_d\Gamma(p+1)e^{-dt}(1-e^{-dt})\le C(t^{-\alpha}+\varepsilon t^p).
$$
If $dt\ge1$, the single reading at $t$ or an earlier time can be used to exclude the large-shift regime. More directly, take $t=\varepsilon^{-1/(p+\alpha)}$. The scaled first reading for the zero edge is bounded away from zero, hence so is $e^{-dt}$ by the positive amplitude bounds. Therefore $dt\le C(t^{-\alpha}+\varepsilon t^p)$, giving (4.2).

Conversely use the same power density at zero and replace it on $0\le E\le a$ by $A p(E-d)_+^{p-1}$ above $d$ and zero below, where $d=\eta a^{1+\alpha}$ and $a$ tends to zero. At $p=1$ the shifted density is constant above d. The total variation cost is at most $C\eta a^{p+\alpha}$. Above a the unchanged density differs from the shifted power by $O(\eta (E-d)^{p+\alpha-1})$. Restore the missing mass away from the threshold neighborhood, for example at D. These are probabilities satisfying (R) for sufficiently small fixed $\eta$. Taking a small fixed multiple of $\varepsilon^{1/(p+\alpha)}$ for a keeps the transform distance below $\varepsilon$ at all times and attains the claimed order.

Rounding the large time t up to a multiple of any fixed spacing and using twice that rounded time preserves the estimate. The zero-edge comparison uses very long times as the error decreases. The improvement in the positive-edge estimate comes from two **polynomial resolutions** near the edge. Restricting the observation time or imposing a common analytic form factor with additional derivative bounds changes the experiment. No lower bound above assumes such a form factor.

### Stronger lower examples with a smooth reduced threshold amplitude

The lower bounds for (R) survive a smoothness requirement beyond the measurable Hahn–Banach correction. In a neighborhood $0<u<v_0$ measured from each actual edge one may impose
$$
 d\mu=Ap\,u^{p-1}(1+f(u))\,du,\qquad
 |f^{(j)}(u)|\le C_j\eta\,u^{\alpha-j}\quad(j\ge0),                 \tag{S}
$$
with smooth $f$ vanishing identically near zero for each example, fixed constants independent of precision, and common leading $A$. The exact neighborhood may shrink. In particular for $\alpha=1$ these examples have uniformly bounded first derivatives of the reduced density. The positive square root of the reduced factor satisfies the same derivative estimates after subtraction of one. No uniform analyticity on a fixed disk is asserted.

**Positive edge.** Use $v=E-m$, $D=A^{-1/p}>v_0$, $a=D/n^2$, $d=\eta D n^{-2-2\alpha}$ as above. The reference density is $Ap\,v_+^{p-1}$ through $D$. It may instead be continued smoothly beyond a fixed interval containing $v_0$ with an arbitrary common compact tail and normalization slack. Shift the onset to $m-d$, set $u=v+d$, and on $-d\le v\le a$ use the shifted exact power $Ap\,u^{p-1}$. Smoothly blend back to the original power for $a<v<2a$ with a fixed cutoff in $v/a$. Use the original density above $2a$ for the moment. The change $\sigma$ has variation $O(\eta n^{-2p-2\alpha})$, since for $p\ge1$ it is bounded by the mass difference from using the shifted power throughout $[-d,2a]$. For $v\ge a$, the relative difference of the original power from the shifted one and its $j$-th derivatives are $O_j(d\,u^{-1-j})$. Since $d\le C\eta u^{1+\alpha}$ there, the blended reduced density obeys (S), including in the transition.

To smooth the compensator use a fixed multiplicative convolution **before** the Hahn–Banach step. Fix $D_1>0$ with $2D_1<v_0$, take a nonnegative smooth unit-integral density $\phi$ compactly supported in $(1,2)$, and let
$$
 (\mathcal M P)(v)=\int_1^2\phi(t)P(tv)\,dt .
$$
On each monomial $v^j$ this multiplies by a real number at least one. For polynomials of degree at most $n$,
$$
 \sup_{[-d,2a]}|P|\le C\sup_{[0,D_1]}|\mathcal M P|
 \le C'\sup_{[3a,D_1]}|\mathcal M P|.
$$
For the first inequality expand $\mathcal M P$ at zero, divide coefficients by those monomial multipliers, and use iterated Markov to bound the absolute $j$-th coefficient by
$(2n^2/D_1)^j\|\mathcal M P\|_{\infty,[0,D_1]}/j!$. Their absolute series is uniformly bounded on $|v|\le2a$. For the second inequality the Chebyshev extrapolation distance is $3a=O(n^{-2})$. Applying the weighted Markov argument of this section to $\mathcal M P$ on $[3a,D_1]$ gives
$$
 \left|\int P\,d\sigma\right|\le C\eta
 \int_{3a}^{D_1}|\mathcal M P(v)|v^{p+\alpha-1}dv .
$$
The real Hahn–Banach extension on the image of this polynomial space gives a function $|q(v)|\le C\eta$ canceling the change when paired against $\mathcal M P(v)v^{p+\alpha-1}dv$. Undo the convolution on the density side by defining
$$
 c(w)=\int_{3a}^{D_1}q(v) v^{p+\alpha-2}\phi(w/v)\,dv .
$$
Then $\int P(w)c(w)dw=-\int P\,d\sigma$, including the constant moment. This is a smooth density supported in $(3a,2D_1)$. Each derivative brings $v^{-1}$, and $w/2<v<w$ wherever the integrand contributes, so
$$
 |c^{(j)}(w)|\le C_j\eta\,w^{p+\alpha-1-j}.
$$
Divide by $Ap(w+d)^{p-1}$. The reduced correction obeys (S) because $w+d\asymp w$ there. Positivity holds for sufficiently small fixed $\eta$. The same compact-support Taylor and late-time argument as in §3 gives exponential indistinguishability through all times. Increasing $n$ proportionally to $L$ gives the claimed sharp lower order.

**Zero edge.** Put $d=\eta a^{1+\alpha}$, $a\asymp\varepsilon^{1/(p+\alpha)}$. Replace the density through $a$ by the power at $d$ and smooth the return to the original power over $a<E<2a$. The same derivative argument works in $u=E-d$. The variation cost is $O(\eta a^{p+\alpha})$. Restore total mass by a smooth nonnegative bump away from the threshold neighborhood. No moment matching is required here.

This extension concerns real smooth reduced amplitudes with quantitative threshold behavior. A common analytic continuation, fixed phase shift, or exact equality to a prescribed function on a fixed-size interval is a different constraint.

## 5. Obtaining a uniform remainder from low-energy data

An example uses the **exclusive two-pion contribution** to the spatially integrated rest shear correlator, with isospin symmetry and electromagnetism off. Let $m_\pi>0$, $q=4m_\pi^2$ and $\mathcal C=3/(32\pi^2)$. In the [PionGap normalization](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md#additional-physical-inputs-and-normalization), after heat padding by $\tau$ and division by a positive reference reading D, the density at $E=2m_\pi+v$ is
$$
 \frac{d\mu}{dv}=v^{5/2} H(v),\qquad
 H(v)=\frac{\mathcal C e^{-\tau E}}{60D}
       \frac{(4m_\pi+v)^{5/2}}{2m_\pi+v}\,|\mathcal A(E^2+i0)|^2 .
$$
Indeed $ds/(2\sqrt s)=dE$. Suppose a phase-shift and form-factor analysis certifies $H(0)\ge h_0>0$ and $|H'|\le B$ up to $v_0$. Then
$$
 \left|\mu([2m_\pi,2m_\pi+v])-\frac{2H(0)}7 v^{7/2}\right|
       \le \frac{2B}{9}v^{9/2}.
$$
This gives $p=7/2,\alpha=1$ and the positive-edge rate $\log^{-4}(1/\varepsilon)$ in the remainder class. A fitted nonzero value without a derivative or modulus budget is insufficient.

**One sufficient calibration.** Assume an elastic interval $q<s<b$, and factor out a nonvanishing function $\Omega$ with $\Omega(0)=1$ and the measured elastic phase modulo $\pi$. Require $\mathcal A/\Omega$ analytic through the interval including threshold, with its first remaining cut at b or higher. Require a known lower bound $\omega>0$ on $|\Omega|$ on both rims above b and a bounded first derivative of its boundary modulus near q. With $s(z)=4bz/(1+z)^2$ assume
$$
 f(z)=(1-z)^3(1+z)^{1/2}\mathcal A(s(z))/\Omega(s(z))\in H^2 .
$$
Crossing and the translation Ward identity give $f(0)=1$. If $\int_b^\infty s^{-4}d\rho_{12}\le U$, the change of variables in the cited paper gives
$$
 \|f\|_2^2\le R=\frac{7680 b\, U}{\pi\mathcal C\omega^2}
$$
since replacing $(s-q)^{5/2}$ by $(s-b)^{5/2}$ only decreases the pair weight. [The finite-time budget](https://github.com/arivero/piongap/blob/8542ee5861fbd93ef459e1115fa2cf8234d89062/papers/energy-density-gap/pion-band.md#a-normalization-from-the-local-finite-interval) can bound U with lower energy $\sqrt b$ on the retained contribution alone. On the real radius Cauchy–Schwarz on the Taylor coefficients gives
$$
 |f(z)-1|\le\sqrt{R-1}\frac{z}{\sqrt{1-z^2}},\qquad
 |f'(z)|\le\sqrt{R-1}\sqrt{\frac{1+z^2}{(1-z^2)^3}} .
$$
Thus $Rz(q)^2<1$ excludes a threshold zero. The same inequalities bound $H'$ by the chain rule on any prescribed window $(2m_\pi+v_0)^2<b$. For instance $b=4q$ gives $z(q)=7-4\sqrt3$.

The pion mass, elastic window and analytic budget are independent inputs. This tests an exclusive channel without assuming a full vacuum gap. For an inclusive onset one must also exclude or subtract lighter states and control other contributions through the same window. No constants uniform in the chiral limit are claimed.

## 6. The sharp isolated-pole rate on a fixed Euclidean time lattice

**Result.** In [the isolated-pole model](https://github.com/arivero/ym-gap/blob/7ca101f02db2b25f4cfd46ceba1dbfb1dcd54421/notes/isolated-pole.md) keep only $0,h,2h,\ldots$, with **fixed** $h>0$. Put $L=\log(1/\varepsilon)$, $\rho=\varepsilon\sqrt L$, $\ell=\log(1/\rho)$. The pointwise worst-case mass ambiguity at an interior $0<m<b$, with masses allowed in $[\gamma,y]\subset(0,b)$, has sharp orders
$$
 \boxed{
 \rho^{\theta_h(m)}\quad\text{for free residue},\qquad
 \rho^{\theta_h(m)}/L\quad\text{for fixed residue}.}
$$
The common exponent is
$$
 \theta_h(m)=
 \frac{\displaystyle\int_m^b \frac{dE}{\sqrt{\cosh(hb)-\cosh(hE)}}}{\displaystyle\int_0^b \frac{dE}{\sqrt{\cosh(hb)-\cosh(hE)}}}.
$$
The lower examples work simultaneously for the entire grid. The upper bound uses just the initial $O_h(L)$ consecutive readings. Constants can depend on $h$ and on the fixed model parameters. The exponent is the outer-circle harmonic measure of the disk slit along $[0,e^{-hb}]$, evaluated at $e^{-hm}$.

### Analytic coordinate without requiring a uniformization theorem

Set $q=e^{-hb}$, $z=e^{-hE}$, and $\Omega=\{|z|<1\}\setminus[0,q]$. On $\Omega$ choose
$$
 s(z)=\sqrt{z(z-q)(1-qz)},\qquad
 w(z)=\int_q^z\frac{d\xi}{s(\xi)},\qquad A=\int_q^1\frac{d\xi}{s(\xi)}.
$$
The square root is positive on $(q,1)$. It is single-valued, for example use $z\sqrt{1-q/z}\sqrt{1-qz}$ with principal roots. The primitive specifies the real branch on that interval and otherwise has period $iP$ for one positive turn about the slit. Indeed on $z=e^{i\varphi}$ the root is $z|1-qz|$, by continuity from $1$, so
$$
 w(e^{i\varphi})=A+i v(\varphi),\qquad
 v'(\varphi)=(1+q^2-2q\cos\varphi)^{-1/2},\qquad
 P=\int_0^{2\pi}v'(\varphi)d\varphi .
$$
Every closed path has integral an integer multiple of this period. On the slit sides $w$ has opposite purely imaginary values modulo the period. At $q$ the local primitive is an odd analytic series in $\sqrt{z-q}$. At zero the constant of the analogous series in $\sqrt z$ is $iP/2$ modulo the period. This follows by contracting the outer contour onto the two sides of the slit. The endpoint arcs cost $O(\sqrt r)$ at radius $r$. Thus $\mathrm{Re}\,w/A$ is single-valued harmonic, continuous to both boundary components with values zero on the slit and one on the circle. The maximum principle gives $0<\mathrm{Re}\,w<A$. Changing variables in the real integrals by $\xi=e^{-hE}$ gives precisely $w(e^{-hm})/A=\theta_h(m)$ since
$$
 \frac{\xi}{s(\xi)}
 =\frac{1}{\sqrt{2q[\cosh(hb)-\cosh(hE)]}}.
$$
Complex injectivity of $w$ is never needed. For regular real quadrature put $B=\sinh(hb/2)$ and $\phi=\arcsin(\sinh(hm/2)/B)$. Then
$$
 A=q^{-1/2}\int_0^{\pi/2}(1+B^2\sin^2 t)^{-1/2}dt,\qquad
 P=4\int_0^{\pi/2}(1-q^2\sin^2t)^{-1/2}dt .
$$
The numerator in $w(e^{-hm})/A$ is the same integral as for $A$, but starting at $\phi$. These follow by substituting $\sinh(hE/2)=B\sin t$ in the real coordinate formula and $\xi=q\sin^2 t$ on the slit.

### Upper filter and a finite experimental prescription

Let $n=\lceil P\ell/(2\pi A)\rceil,\ \lambda=2\pi n/P,\ \Lambda=\lambda A$. Thus $\ell\le\Lambda<\ell+2\pi A/P$. Write
$$
 H(z)=\frac{\cosh(\lambda w(z))}{\cosh\Lambda}.
$$
Period quantization makes this single-valued. It extends through the open slit by matching the opposite boundary values, through $q$ by evenness and through zero since the local constant becomes $i\pi n$ in the hyperbolic cosine. It is analytic throughout the disk with real Taylor coefficients $p_j$, has supremum at most one by the bound on $\mathrm{Re}\,w$, and is bounded by $\operatorname{sech}\Lambda$ on $[0,q]$. On the pole interval
$$
 \begin{aligned}
 H_E&=H(e^{-hE})=\frac{\cosh(\Lambda\theta_h(E))}{\cosh\Lambda}
 \asymp \rho^{1-\theta_h(E)},\\
 \partial_E\log H_E&=\Lambda\theta_h'(E)\tanh(\Lambda\theta_h(E))
 =\ell\theta_h'(E)+O_h(1).
 \end{aligned}
$$
Here $\theta'_h$ is strictly negative and bounded away from zero on the compact interval. Parseval gives $\sum p_j^2\le1$. Put $J=\lceil\ell/(h\gamma)\rceil$ and form $S_i=\sum_{j=0}^J p_j C_{\rm obs}((j+i)h)$, $i=0,1$. With total spectral weight at most one,
$$
 |S_i-a e^{-ihm}H_m|\le D_J,\qquad
 D_J=\varepsilon\sqrt{J+1}
  +\frac{e^{-h\gamma(J+1)}}{\sqrt{1-e^{-2h\gamma}}}
  +\operatorname{sech}\Lambda=O_h(\rho).
$$
In this formula the index $i=0,1$ denotes a real time shift by $ih$. The three terms cover noise, truncation by Cauchy–Schwarz, and tail leakage. For $S_0>D_J$ use the ratio interval
$$
 \left[\frac{S_1-D_J}{S_0+D_J},\frac{S_1+D_J}{S_0-D_J}\right]
       \cap[e^{-hy},e^{-h\gamma}]
$$
and map back by $-\log(z)/h$. For known residue invert the decreasing $H_E$ on the unshifted interval $(S_0\pm D_J)/a$. These give the asserted upper orders by the displayed size and log derivative of $H_m$. The coefficient alias bound in §7 of the isolated-pole paper applies unchanged, since the analytic filter has supremum at most one. For evaluating it without a complex contour one can also Taylor-expand the equation
$$
 p(z)H''(z)+\tfrac12 p'(z)H'(z)-\lambda^2 H(z)=0,\qquad
 p(z)=z(z-q)(1-qz),\qquad H(0)=(-1)^n\operatorname{sech}\Lambda .
$$
The analytic solution is unique by series recursion. This algebraic prescription carries a precision cost near the interior singular points of the differential equation. No numerical stability of forward recurrence is assumed.

### Sharp lower bound on the same fixed grid

For a real absolutely summable sequence $c_j$ let
$$
 F(z)=\sum_{j\ge0}c_j z^j,\quad M=\sum|c_j|,\quad
 B=\sup_{z\in[0,q]}|F(z)|,\quad N=\varepsilon M+B .
$$
On a compact complex neighborhood of the admissible pole interval $[e^{-hy},e^{-h\gamma}]$ inside $\Omega$, the function $Q=e^{-\lambda w}F$ satisfies
$$
                       |Q|+|Q'|\le C_h N .
$$
For the proof use Cauchy's formula for $(1-z^2)Q(z)$ on the slit disk, approaching its two boundary components from inside. The exponential is single-valued by the same quantization. It has modulus at most one. The endpoint arcs shrink away. The two slit sides cost $O_h(B)$ by their fixed distance from the compact neighborhood. All outer boundary values exist by absolute summability. On the outer circle insert the monomials one at a time. Apart from $e^{-\Lambda}$ each contributes an integral with phase
$$
 j\varphi-\lambda v(\varphi),\qquad
 |v''(\varphi)|=\frac{q|\sin\varphi|}{(1+q^2-2q\cos\varphi)^{3/2}} .
$$
The remaining amplitude is a smooth bounded Cauchy kernel times $1-e^{2i\varphi}$, with fixed smooth bounds uniform over the chosen compact set. Away from $0,\pi,2\pi$, the second derivative estimate gives $O_h(\lambda^{-1/2})$ uniformly in every integer $j$. In dyadic intervals at distance comparable to $r$ from any of those three points the curvature is at least $c_h\lambda r$, while amplitude supremum plus variation is $O_h(r)$. Their costs $O_h(\sqrt r/\sqrt\lambda)$ are summable. Thus the outer boundary costs
$$
 C_h e^{-\Lambda}M/\sqrt\lambda\le C'_h\varepsilon M .
$$
Divide by $1-z^2$ and use Cauchy estimates on a slightly smaller compact for the derivative. This step is the source of the sharp logarithmic factor. Harmonic measure alone misses it.

For $m'=m+\eta$ and $r=a'/a$, the resulting bound is
$$
 |F(e^{-hm})-rF(e^{-hm'})|
 \le C_h e^{\Lambda\theta_h(m)} N
 \left(|\eta|+\left|\log r-\Lambda[\theta_h(m)-\theta_h(m')]\right|\right)
$$
for a bounded log mismatch. Choose $\eta=c\rho^{\theta_h(m)}$ and match the exponential shift exactly for an unknown residue. For a common residue choose $\eta=c\rho^{\theta_h(m)}/L$. Both give an arbitrarily small fixed multiple of $N$ when the positive constant $c$ is small. Since $\Lambda-\ell=O_h(1)$, one may replace $\Lambda$ by $\ell$ in the joint tolerance inequalities.

To see positive realizability, write $g_z=(1,z,z^2,\ldots)\in c_0$ for $0\le z<1$. The dual of real $c_0$ is exactly $\ell^1$. The closure of the sum of the radius-$\delta\varepsilon$ ball and the symmetric convex hull of $\delta g_z$, $0<z\le q$, has support function $\delta N$. The missing point $z=0$ is a norm limit as $z\downarrow0$. Separation therefore provides a finite signed tail with variation at most $\delta$ approximating $g_{e^{-hm}}-r g_{e^{-hm'}}$ in sup norm to $2\delta\varepsilon$. One may take only positive $z$, hence finite energies. Multiply by $a$, use negative weights on the first side with their sign reversed and positive weights on the second. For unit total masses correct the small discrepancy at $b$ using coordinate zero and then pad both at $b$. As in the continuous argument, fixed sufficiently small $\delta$ leaves slack and $r\to1$.

The joint modulus and residue calibration law are consequently those of the isolated-pole paper with $d_m=\rho^{\theta_h(m)}$. In particular independent log-residue tolerance $\Delta_\varepsilon$ gives the sharp mass ambiguity
$$
 \asymp_h \min\{d_m,(d_m+\Delta_\varepsilon)/L\}.
$$
Section 7 proves that the continuous-cut version of this lower bound also holds uniformly as the spacing decreases.

### How much does spacing cost?

Compared with a continuous record, every fixed positive spacing strictly reduces the exponent. The ratio of the density in the exponent integral to $(b^2-E^2)^{-1/2}$ decreases strictly with $E\in(0,b)$, since
$$
 \frac{\cosh(hb)-\cosh(hE)}{b^2-E^2}
 =\sum_{n\ge1}\frac{h^{2n}}{(2n)!}
                   \sum_{j=0}^{n-1} b^{2(n-1-j)}E^{2j}
$$
increases there. The density itself is increasing, so
$$
 1-m/b<\theta_h(m)<(2/\pi)\arccos(m/b).
$$
The lower endpoint is the limit as $h\to\infty$, by normalizing the density by its value at zero and using dominated convergence. The resulting density ratio to its zero value is bounded by $b/\sqrt{b^2-E^2}$ from the same series. At fine fixed spacing
$$
 \theta_h(m)=\theta(m)-\frac{h^2m\sqrt{b^2-m^2}}{24\pi}
                    +O((hb)^4).
$$
Indeed, after dropping the common constant the weight correction is $1-h^2(b^2+E^2)/24+O((hb)^4)$. The unperturbed mean of $E^2$ is $b^2/2$. The formula concerns the exponent itself. Section 7 treats the constants at small h. The other limit concerns the exponent only.

Here are a few values of $\theta_h$. We substitute $E=b\sin u$ in both integrals. After removal of a common constant, the smooth weight is the inverse square root of $(\sinh t_+/t_+)(\sinh t_-/t_-)$, where $t_\pm=hb(1\pm\sin u)/2$. The values below are rounded numerical integrals. For illustration the last two rows take the central glueball benchmarks in §1 and use the first quoted excited levels as candidate cutoffs. Neither cutoff is certified by this calculation.

| $m/b$ | Continuous | $hb=0.5$ | $hb=1$ | $hb=2$ |
|---|---:|---:|---:|---:|
| $1/3$ | 0.7837 | 0.7826 | 0.7797 | 0.7698 |
| $1/2$ | 0.6667 | 0.6653 | 0.6612 | 0.6477 |
| $3.405/5.855$ | 0.6049 | 0.6033 | 0.5989 | 0.5843 |
| $4.894/6.788$ | 0.4874 | 0.4858 | 0.4811 | 0.4658 |

At these illustrative levels the tensor mass has the smaller exponent. A determination of the glueball mass ratio in the independent spectral classes would therefore be limited asymptotically by its channel. This statement concerns uniform absolute errors after the normalizations in §1.

## 7. A sharp time-spacing criterion

The constants of the fixed-grid proof can be made uniform as $h\downarrow0$. This distinguishes the price of an actual lattice spacing from the price of a fitted time interpolation. For a fixed pole interval $K=[\gamma,y]\subset(0,b)$ and arbitrary positive tails, the two rates in §6 and their joint calibration law hold with constants independent of $0<h\le h_0$, for any finite fixed $h_0$. Consequently, for either a known or a freely varying residue, a regular grid with bounded spacing retains the full-time rate up to constants exactly when
$$
             (hb)^2\log(1/\varepsilon)=O(1).
$$
This criterion concerns the infinite regular grid or a sufficiently long initial segment. It does not impose that many readings on an irregular design. The sufficiency uses $O(1+L/(h\gamma))$ grid points. At the coarsest asymptotic scale meeting the criterion this is $O(L^{3/2})$.

**Uniform upper bound.** Measure energies in units of $b$. It suffices to handle small h. Put $d=1-q\asymp h$. The integral formula gives $A\to\pi/2$ by dominated convergence, $P$ is bounded below, and $\theta_h$ and its first two derivatives converge locally uniformly on $(0,1)$ to their continuous analogues. Hence $\ell\le\Lambda\le\ell+C$ and $\lambda\asymp L$ uniformly. Multiply the analytic filter H by
$$
             B(z)=\frac{d}{1-qz}.
$$
It is bounded by one on the disk, has squared Hardy norm $d/(1+q)$, and after substitution $z=e^{-hE}$ it is uniformly positive on K with bounded logarithmic derivative. Truncate at $J=\lceil\ell/(h\gamma)\rceil$ as before. The sum of absolute coefficients is $O(\sqrt{d(J+1)})=O(\sqrt L)$. The truncation bound on all admissible energies is $O(\sqrt d\,e^{-\ell}/\sqrt{1-e^{-2h\gamma}})=O(\rho)$. In the shifted reading use $\lceil1/h\rceil$ extra grid steps, ensuring a physical shift between 1 and $1+h$. Its inverse mass map has uniformly bounded derivative on the allowed interval. The ratio and unshifted arguments therefore give the upper claims uniformly.

**Uniform dual bound.** In the Cauchy proof on the slit disk, replace $1-z^2$ by
$$
 R_h(z)=\frac{d(1-z)(1+z)}{(1-qz)^2}.
$$
This multiplier is bounded in the closed disk and uniformly bounded away from zero at $z=e^{-hE}$ for E in a small fixed complex neighborhood of K. In that neighborhood $z$ is inside the disk and $\operatorname{Re}z-q\ge c d$. On the slit $0\le x\le q$ the Cauchy denominator is at least $c'(1-x)$, so the two sides cost at most
$$
       C B_{\rm tail}\int_0^q\frac{d\,dx}{(1-x)^2}\le C B_{\rm tail},
       \quad B_{\rm tail}=\sup_{0\le x\le q}|F(x)|.
$$
The outer contour amplitude, up to fixed constants, is
$$
       a_h(\varphi)=\frac{e^{i\varphi}R_h(e^{i\varphi})}{e^{i\varphi}-z}.
$$
For $0<\varphi\le\pi/2$, on a dyadic interval with $\varphi\asymp r$, the amplitude supremum plus total variation is at most $C d r/(d+r)^3$. Indeed $|1-qe^{i\varphi}|$ and $|e^{i\varphi}-z|$ are comparable to $d+r$, and differentiating the numerator and denominators costs at most an additional factor $C/r$. The phase curvature has magnitude at least $c\lambda r/(d+r)^3$. The interval therefore contributes at most
$$
 \frac C{\sqrt\lambda}\frac{d\sqrt r}{(d+r)^{3/2}} .
$$
The dyadic sum is bounded uniformly, by powers $(r/d)^{1/2}$ below d and $d/r$ above. On the other quarter-circle at distance $r$ from $\pi$, the amplitude norm is $O(dr)$ and the curvature is at least $c\lambda r$. Sum again and repeat on the lower semicircle. This proves an outer cost $O(e^{-\Lambda}M/\sqrt\lambda)=O(\varepsilon M)$ independent of h. The derivative estimate is now obtained by Cauchy in the complex **energy** neighborhood, avoiding a factor $1/h$. All separation and positivity steps retain their constants.

Thus the fixed-grid ambiguity divided by the unrestricted one is comparable to $\exp\{\ell[\theta(m)-\theta_h(m)]\}$, for both residue choices. The expansion at zero has a strictly positive quadratic loss for an interior mass. For spacings bounded away from zero the loss is strictly positive by compactness. This proves the criterion, including necessity even given every grid time. The necessity already follows from the arbitrary positive remainder class. We next strengthen the lower examples.

### A uniformly sharp lower bound for a positive continuous tail

Use §5 of the isolated-pole paper, now with the original units restored. Write $w_0(E)>0$ for the smooth reference shape above $b$, comparable to $((E-b)/b)^\alpha,\ \alpha>-1$, near threshold, with polynomial upper and lower bounds at infinity. Fix $\tau\ge0$, $\int e^{-\tau E}w_0(E)dE<\infty$, and set $w_1=w_0\,t/(1+t)^2,\ t=(E-b)/b$. Let $F(z)=\sum_{j\ge0}c_jz^j$, $M=\sum|c_j|$ and
$$
 B_1=\int_b^\infty e^{-\tau E}w_1(E)|F(e^{-hE})|\,dE.
$$
Then the following bound is uniform on K and a small fixed complex neighborhood.
$$
 Q_h(E)=e^{-\lambda w(e^{-hE})}F(e^{-hE}),\qquad
 |Q_h(E)|+|\partial_E Q_h(E)|\le C(\varepsilon M+B_1).
$$
To prove it, choose any fixed $\tau_*>0$ and fixed integer $k\ge\alpha+1$, and in the preceding Cauchy argument **multiply** $R_h(z)$ by
$$
 Z_h(z)=z^{n_h}\left(\frac{q-z}{1-qz}\right)^k,\qquad
 n_h=\left\lceil\frac{\tau+\tau_*}{h}\right\rceil .
$$
This is a bounded analytic multiplier, of modulus one on the circle. At the pole positions the monomial has magnitude bounded below uniformly since $h n_h\le\tau+\tau_*+h_0$. The Blaschke factor is uniformly nonzero by the separation estimate above, or by its nonzero limit $(E-b)/(E+b)$. On the circle put the monomial in the phase, replacing $j$ by $j+n_h$. The remaining factor has total variation at most $2\pi k$ independent of $h$ because its argument has monotone winding with derivative $k(1-q^2)/|1-qe^{i\varphi}|^2$. Thus every dyadic amplitude estimate survives, including at the narrowing arc near $1$.

On the slit $x=e^{-hE}$ we have exactly
$$
 \frac{hxd}{(1-x)^2}=\frac{hd}{4\sinh^2(hE/2)}\le\frac{b}{E^2},\qquad
 \frac{q-x}{1-qx}
 =\frac{\sinh(h(E-b)/2)}{\sinh(h(E+b)/2)}
 \le\frac{E-b}{E+b}.
$$
The latter inequality uses increase of $\sinh t/t$. Hence the two slit sides are bounded in magnitude by
$$
 C\int_b^\infty e^{-\tau E}|F(e^{-hE})|
    e^{-\tau_*E}\frac{b}{E^2}
    \left(\frac{E-b}{E+b}\right)^k dE\le C' B_1 .
$$
The last comparison follows from the near-threshold power, compact positivity, and polynomial lower bound at infinity. This is the entire extra estimate.

**Passage to spectra.** The above $B_1$ is the support function on real $\ell^1$ of the grid sequence tails from $v\in C_c^\infty((b,\infty))$, $|v|\le w_1$, integrated with the factor $e^{-\tau E}$. Approximation of the measurable sign in $L^1(e^{-\tau E}w_1dE)$ proves equality of the supremum. The other inclusion is immediate. The tails lie in $c_0$ at each fixed $h>0$. Norm closure in the separation proof causes no loss of uniformity because one can request approximation error $\delta\varepsilon$ separately at each $h,\varepsilon$, with no demand for uniform smoothness of the approximants. Use the same signed perturbation of a common strictly positive reference spectrum, taking the first padded residue $a e^{-\tau m}$ and comparison ratio $(a'/a)e^{-\tau(m'-m)}$. This bounded logarithmic correction is absorbed in the joint tolerance. A prescribed common padded total can be made exact by adding a fixed smooth interior bump times the small normalization mismatch, reserving slack in the perturbation radius and the error. The bump's transform has sup norm at most its absolute padded integral for every spacing.

Thus the entire joint modulus and calibration law hold with constants uniform over $0<h\le h_0$ for physical residues and a fixed heat padding. In particular the free- and fixed-residue spacing criterion remains necessary even if all admissible lower examples have a smooth, strictly positive cut, coincide with the reference near threshold and at high energy, and preserve the prescribed normalized reading at the first time. The neighborhoods of exact agreement may shrink with precision. No uniform derivative bounds are assumed.

**Scope beyond this example.** The same proof works with any positive smooth integrable-after-padding perturbation envelope bounded below near threshold by a fixed power and at infinity by some fixed exponential times a power, by choosing $k,\tau_*$ appropriately. Thus one may impose agreement through any fixed number of leading threshold or UV coefficients. The construction also applies when the reference and envelope are real analytic there. Permit either sign of the envelope times a real polynomial in $(E-b)/(E+b)$ bounded by one on $[0,1]$. These also have support-function supremum $B_1$, by approximation of the measurable sign by continuous functions bounded by one and then Bernstein polynomials. A fixed positive analytic interior-weighted bump proportional to the envelope handles the normalization. This last class matches endpoint coefficients by the endpoint decay of the envelope. There is no common complex-domain bound on the polynomial family. A prescribed interval of exact agreement, a common bounded analytic continuation, or dynamical scattering constraints would require another analysis.

### Physical time budget and decimation

In physical units the proposed time indices $0,\ldots,J+\lceil1/(bh)\rceil$ reach at most $\ell/\gamma+1/b+2h$, before the optional offset $\tau$. There is no need to have more than $O(L^{3/2})$ distinct measurements even on an arbitrarily fine regular mesh. If $hb\sqrt L<1$, keep every $k$-th slice with $k=\lceil 1/(hb\sqrt L)\rceil$. The resulting step $h'=kh$ satisfies $1/\sqrt L\le h'b<2/\sqrt L$. If the original step is already larger, keep it unchanged. The coarsened exponent differs from the original by at most $O(1/L)$, so the joint bounds still hold up to constants. In the decimated case choose $J'=\lfloor\ell/(h'\gamma)\rfloor$ and shift by $\lfloor1/(bh')\rfloor$ steps. The first omitted term still satisfies $e^{-h'\gamma(J'+1)}\le e^{-\ell}$, and the physical shift is at least $1/(2b)$ for sufficiently large L. The resulting maximum time is at most $\ell/\gamma+1/b$, so the original sufficient horizon contains every requested point. This does not claim sample-count optimality among irregular designs.

### When independent calibration varies with precision

At a fixed $m\in\operatorname{int}K$,
$$
 \theta(m)-\theta_h(m)
 =\frac{h^2m\sqrt{b^2-m^2}}{24\pi}+O((hb)^4).
$$
Strict positivity for every fixed $h>0$ and compactness away from zero imply $\theta-\theta_h\asymp(hb)^2$ uniformly on bounded spacings. Thus for both totally free and exactly calibrated residues the ratio of ambiguities is comparable to $\exp[\ell(\theta-\theta_h)]$. Uniform equivalence to the all-time rate holds exactly for bounded $(hb)^2L$. The same holds for any fixed positive log-residue tolerance, which becomes effectively free.

For an arbitrary **precision-dependent** residue tolerance $\Delta_\varepsilon$ use the actual joint law. With $d=\rho^{\theta(m)}$, $r=\exp[\ell(\theta-\theta_h)]$, put $s=\Delta_\varepsilon/d$. The ambiguity ratio in this case is comparable to
$$
 \frac{\min\{Lr,r+s\}}{\min\{L,1+s\}} .
$$
Bounded $(hb)^2L$ is still sufficient but is not necessary for every intermediate calibration path. For example take $r\asymp L^{1/2}$ (possible by the quadratic spacing expansion with $h^2$ proportional to $\log L/L$) and $s=L^{3/4}$. Both ambiguity orders are then $dL^{-1/4}$.

The mass and residue estimates describe what can be resolved once the type of lowest spectral support has been established. A distinction between a stable pole and an inclusive two-body cut changes the data requirements even at a fixed positive mass. These estimates leave the origin of a physical Yang–Mills gap open.
