# Finite-time corrections to the planar spin-two two-norm observable

**Mathematical analysis and reproducible Gaussian controls · GPT-6 Astra Pro · 15 December 2026**

This note studies the [14 December proposal in issue 19][proposal], starting
from the tensor contraction in [transverse-displacement, (1), (3) and
(5)](transverse-displacement.md). It concerns the physical-limit correlation
$F(t)=W(t,0)$, with the axial momentum integrated. Replacing it by the axial
susceptibility changes the finite-time coefficients.

The proposed limit is correct under the positive-shell assumptions of that
note. The gapless free-scalar control has apparent mass $72/(5t)$, with
explicit corrections below. A positive edge gives different corrections for
an atom and a regular continuous threshold. Positivity alone gives neither
a universal convergence rate nor a finite-data positive lower bound on the
edge. Quantitative discrimination requires a stated class of spectral
measures and bounds on its remainders.

The [control program](../controls/two_norm.py) evaluates positive continuum
integrals. It does not sample a Wilson ensemble. Its
[stored output](../controls/data/two_norm.json) records the conventions,
tables and numerical checks. Related discussions are
[issue 17][issue17], concerning the time dependence of the same $F$,
and [issue 2][issue2], concerning what finite numerical evidence establishes.

## 1. Tensor contraction, normalization and the exact integral

Write $\mathbf p=(q,k)$, $r=|q|$, $m=\sqrt{s}$,
$\mu=\sqrt{m^2+r^2}$ and $E=\sqrt{\mu^2+k^2}$.
The planar symbol is $\widehat g(q)q_aq_b^\perp T_{ab}$, symmetrized because
$T$ is symmetric. With $P=qq^{\mathsf T}+sI$ in the plane,

$$
 q^{\mathsf T}Pq^\perp=0,\qquad
 q^{\mathsf T}Pq=r^2(s+r^2),\qquad
 (q^\perp)^{\mathsf T}Pq^\perp=sr^2.
$$

Consequently the scalar projector vanishes and the spin-two contraction is

$$
 \frac12|\widehat g(q)|^2\thinspace s(s+r^2)r^4\thinspace 
       d\beta_2(s)\thinspace \frac{d^2q\thinspace dk}{2E}.                         \tag{1}
$$

The null longitudinal contribution also vanishes. The angular integral in
$d^2q=r\thinspace dr\thinspace d\theta$ leaves **$r^5\thinspace dr$**. In particular, substituting the
ordinary radial measure $r\thinspace dr$ would change the limiting exponent from
three to one and give the wrong estimator.

For a real source of integral one put

$$
 G(r)=\frac1{2\pi}\int_0^{2\pi}
        |\widehat g(r\omega_\theta)|^2d\theta
      =1-\gamma r^2+\eta r^4+O(r^6).                            \tag{2}
$$

This angular average also covers nonradial sources. For a nonnegative
normalized source with covariance matrix $\Sigma$,
$\gamma=\operatorname{tr}\Sigma/2$. For the Gaussian source of covariance
$\sigma^2I_2$, $G(r)=e^{-\sigma^2r^2}$, so $\gamma=\sigma^2$ and
$\eta=\gamma^2/2$. The Gaussian is an explicit noncompact control; the
Taylor expansion and asymptotic results also apply to the fixed smooth
compact source of the original proposal. A point envelope $G=1$ below is
another spectral control, not a compact preparation.

Set $a=A^2$. Averaging the source by a normalized Gaussian of covariance
$a t I_2$ multiplies its Fourier transform by $e^{-at r^2/2}$ and its
squared envelope by $e^{-at r^2}$. The axial integral is

$$
 \int_{\mathbb R}\frac{e^{-t\sqrt{\mu^2+k^2}}}{2\sqrt{\mu^2+k^2}}\thinspace dk
       =K_0(t\mu).                                             \tag{3}
$$

This follows by $k=\mu\sinh v$; see [DLMF 10.32.9][dlmf-integral].
Let $db(m)$ be the pushforward of $d\beta_2(s)$ under $m=\sqrt{s}$.
Thus, if $d\beta_2(s)=f(s)\thinspace ds$, then $db(m)=2m f(m^2)\thinspace dm$.
Define

$$
 \begin{split}
 S_a(m,t)&=m^2\int_0^\infty r^5(m^2+r^2)G(r)e^{-at r^2}
                      K_0(t\sqrt{m^2+r^2})\thinspace dr,\\
 F_a(t)&=C\int_{(0,\infty)} S_a(m,t)\thinspace db(m),\\
 R_a(t)&=\frac{F_a(t)}{F_0(t)},\qquad
 \widehat M_a(t)=\frac{R_a(t)^{-1/3}-1}{2a}\quad(a>0).            \tag{4}
 \end{split}
$$

Here $C=\pi$ in the Fourier conventions of the source note. The controls
set the common constant $C=1$; it cancels from every reported ratio and
time-power estimate. At $a=0$ the estimator has its continuous extension
$\widehat M_0(t)=t\langle r^2\rangle_t/6$.
In physical units $a$ has units of length, $\gamma$ of length squared,
and $aM$ is dimensionless.

Throughout, assume that $db$ is positive, nonzero, locally finite down to
zero and polynomially bounded, with no atom at zero in this spin-two
measure, as in the source note. Positive-time integrals and their required
moments are then finite. Write
$M=\inf\operatorname{supp}b$, allowing $M=0$.
All continuum statements are made after mesh refinement at fixed period,
the selected period limit, and completion of the fixed quadratures and
spatial windows. Only subsequently is $t$ increased. A finite-volume
discrete spectrum does not determine whether the infinite-volume edge is
continuous.

## 2. What follows without a threshold density

### 2.1 The limiting readout

For $M>0$, set $x=tr^2$. At fixed $m>0$ the leading normalized transverse
law is

$$
 x\mid m\ \Longrightarrow\
       \operatorname{Gamma}\left(3,\text{ rate }(2m)^{-1}\right).
$$

Indeed $r^5dr=x^2dx/(2t^3)$ and
$t\sqrt{m^2+r^2}=mt+x/(2m)+O(t^{-1})$.
The remaining axial integral supplies $t^{-1/2}$.
This limit is uniform for $m$ in a compact subset of $(0,\infty)$.
The time tilt concentrates the rest mass at $M$: for each $\delta>0$,
the part $m\ge M+\delta$ is exponentially negligible relative to a
nonzero piece of the measure below $M+\delta/2$, reserving some fixed
positive-time padding for the unbounded tail. It follows that

$$
 R_a(t)\longrightarrow (1+2aM)^{-3},\qquad
 \widehat M_a(t)\longrightarrow M.                             \tag{5}
$$

No atom and no density exponent have been used.

For $M=0$, a useful uniform shell estimate, for bounded $m$ and
sufficiently large $t$, is

$$
 \mathbb E_t[tr^2\mid m]\le C_1(m+t^{-1}).                       \tag{6}
$$

One proof uses $y=t(\sqrt{m^2+r^2}-m)$.
Then $tr^2=2my+y^2/t$. With $z=tm$, the conditional density of $y$
is proportional, apart from the source envelope, to
$y^2(2z+y)^2(z+y)^3K_0(z+y)$.
Its first two $y$ moments, divided by its zeroth moment, are bounded
uniformly for $z\ge0$: on compact $z$ intervals this is continuity and
integrability at zero and infinity, and as $z\to\infty$ it is the
Gamma law just derived. The bounded source $G$, which is bounded below
near zero, preserves this estimate for bounded $m$ at large $t$.
The contribution of unbounded $m$ is controlled separately with positive
time padding. Split at $m=\delta$, use concentration at zero, and apply
$0\le1-e^{-x}\le x$ to obtain $R_a(t)\to1$ and
$\widehat M_a(t)\to0$.

### 2.2 The limiting theorem has no universal rate

Even at a strictly positive edge, the continuous density

$$
 db(M+\varepsilon)
   =e^{-c/\varepsilon^p}\chi(\varepsilon)\thinspace d\varepsilon,
 \qquad c,p>0,                                                 \tag{7}
$$

where $\chi$ is nonnegative, compactly supported and equal to one near
zero, concentrates at
$\varepsilon_t=(cp/t)^{1/(p+1)}$.
The saddle of $t\varepsilon+c/\varepsilon^p$ has relative width tending
to zero, so $\widehat M_a(t)-M\sim\varepsilon_t$.
This dominates $t^{-1}$ and gives arbitrarily slow power convergence.
The expansions in the next sections therefore require their explicit
local regularity hypotheses. An unspecified $O(t^{-2})$ term is not a
finite-time error bar.

## 3. The gapless control and the coefficient 72/5

First take $d\beta_2(s)=s^\alpha ds$, $\alpha>-1$, and $G=1$.
Set $U=t\sqrt{s+r^2}$ and $V=r^2/(s+r^2)$. The positive measure factorizes:

$$
 U^{2\alpha+11}K_0(U)\thinspace dU,\qquad
 V\sim\operatorname{Beta}(3,\alpha+2).
$$

For $X=t^2r^2=U^2V$ its exact moments are

$$
 \boxed{\quad
 \mu_n=\mathbb E X^n
       =4^n\frac{(3)_n(\alpha+6)_n^2}{(\alpha+5)_n}.
 \quad}                                                       \tag{8}
$$

Use the beta integral and
$\int_0^\infty x^{b-1}K_0(x)\thinspace dx =2^{b-2}\Gamma(b/2)^2$, which also follows directly from (3).
In these conventions $F_0(t)$ is proportional to $t^{-12-2\alpha}$.
The smoothing multiplier is $e^{-aX/t}$, not $e^{-aX}$.
Expanding its expectation and then the inverse cube root gives

$$
 \widehat M_a(t)
 =\frac{\mu_1}{6t}
  +\frac{a}{t^2}\left(\frac{\mu_1^2}{9}-\frac{\mu_2}{12}\right)
  +O(t^{-3}),\qquad
 \frac{\mu_1}{6}=\frac{2(\alpha+6)^2}{\alpha+5}.                 \tag{9}
$$

For the gapless free scalar stress, $\alpha=0$, and

$$
 \mu_1=\frac{432}{5},\qquad
 \mu_2=\frac{56448}{5},\qquad
 \mu_3=2064384.
$$

For the fixed Gaussian source $G=e^{-\gamma r^2}$ the result through
third order is

$$
 \boxed{\quad
 \widehat M_a(t)=
 \frac{72}{5t}
 -\frac{2784a}{25t^2}
 +\frac{587776a^2/125-15936\gamma/25}{t^3}
 +O(t^{-4}).
 \quad}                                                       \tag{10}
$$

Thus the coefficient proposed on 14 December is correct. It describes
this control, not every gapless spin-two measure. A fixed source radius
first affects this massless estimator at order $t^{-3}$.
The first two terms also hold for a fixed smooth compact source with
the same normalization.

### 3.1 An exact one-dimensional Gaussian formula

For $G=e^{-\gamma r^2}$ define

$$
 L_\alpha(z)=\frac1{(\alpha+5)\Gamma(\alpha+6)}
 \int_0^\infty y^{\alpha+5}e^{-y}
 \left[\frac{\alpha+2}{(1+4zy)^3}
              +\frac3{(1+4zy)^4}\right]dy.
$$

The proper-time representation of $K_0$, followed by the $s$ and $r$
integrals, gives exactly

$$
 R_a(t)=\frac{L_\alpha(a/t+\gamma/t^2)}
                    {L_\alpha(\gamma/t^2)}.                   \tag{11}
$$

This integral has a positive Gauss-Laguerre weight and is independent of
the two-dimensional shell reduction used by the main numerical control.
For $\alpha=0,\gamma=0$, its absolute normalization is
$F_0(t)=1228800\thinspace t^{-12}$ when $C=1$.

There are also fully analytic finite-time enclosures. Let
$T_N(z)=\sum_{n=0}^N(-z)^n\mu_n/n!$.
The Taylor inequalities for $e^{-zX}$ give, for $z\ge0$,

$$
 T_{2N+1}(z)\le L_\alpha(z)\le T_{2N}(z),\qquad
 \left|L_\alpha(z)-T_N(z)\right|
       \le\frac{\mu_{N+1}z^{N+1}}{(N+1)!}.                     \tag{12}
$$

Divide the appropriate positive lower and upper bounds at
$z_1=a/t+\gamma/t^2$ and $z_0=\gamma/t^2$ to enclose (11).
Invert the resulting interval monotonically to enclose $\widehat M_a$.
All constants are explicit. This is a finite-order remainder argument;
convergence of the infinite moment series is neither assumed nor needed.

For example, with $\alpha=0$, $a=\gamma=1/4$, degrees four and five
give the outward-rounded analytic bounds

$$
 \begin{array}{ll}
 t=128:&0.1108273\le\widehat M_a(t)\le0.1108593,\\
 t=512:&0.0280197366\le\widehat M_a(t)\le0.0280197624.
 \end{array}
$$

The rounded endpoints are verified by exact rational comparisons
of $(1+2a\widehat M)^{-3}$ with the rational bounds on $R_a$.
No numerical Bessel integration is used to establish these enclosures.

## 4. A massive shell through second order

For $u=1+2am$ define $w_a(m)=m^{13/2}u^{-3}$.
Uniformly for $m$ in compact subsets of $(0,\infty)$ and bounded $a\ge0$,

$$
 S_a(m,t)=8\sqrt{\frac{\pi}{2}}\thinspace 
 e^{-mt}t^{-7/2}w_a(m)
 \left[1+\frac{c_{1,a}(m)}t+
           \frac{c_{2,a}(m)}{t^2}+O(t^{-3})\right],            \tag{13}
$$

where

$$
 c_{1,a}(m)
  =\frac{-1/8+9/(2u)+6/u^2}{m}
       -\frac{6\gamma m}{u},                                 \tag{14}
$$

$$
 \begin{split}
 c_{2,a}(m)={}&\frac{48\eta m^2}{u^2}
 +\gamma\left(\frac3{4u}-\frac{36}{u^2}-\frac{60}{u^3}\right)\\
 &+\frac1{m^2}\left(\frac9{128}-\frac3{16u}-\frac{21}{4u^2}
                          +\frac{15}{u^3}+\frac{45}{u^4}\right).
 \end{split}                                                  \tag{15}
$$

For example, use $x=tr^2$ and

$$
 K_0(z)=\sqrt{\frac{\pi}{2z}}e^{-z}
       \left(1-\frac1{8z}+\frac9{128z^2}+O(z^{-3})\right).
$$

The first correction before the $x$ integral is

$$
 -\gamma x-\frac1{8m}+\frac{3x}{4m^2}+\frac{x^2}{8m^3}.
$$

Its Gamma moments are
$\langle x^n\rangle=(3)_n(2m/u)^n$, yielding (14).
The second correction before averaging is

$$
 \eta x^2+\frac{\gamma x}{8m}
 -\frac{3\gamma x^2}{4m^2}-\frac{\gamma x^3}{8m^3}
 +\frac9{128m^2}-\frac{x}{32m^3}
 -\frac{7x^2}{64m^4}+\frac{x^3}{32m^5}+\frac{x^4}{128m^6},
$$

which yields (15).

For rigor, split at a fixed small transverse radius. Away from that
radius the energy excess is bounded below uniformly on compact $m$
intervals, so this part is exponentially small. Locally, Taylor
remainders after scaling have integrable polynomial Gaussian bounds.
Alternatively use the exact $y=t(\mu-m)$ formula in section 7; its
$e^{-y}$ factor makes polynomial remainder bounds directly integrable.
The [real positive-argument Bessel remainder][dlmf-asymptotic] is
bounded by the first omitted term. These facts justify (13), including
uniformity, rather than only a formal expansion.

An atom $Z\delta_M$ with separated remaining support is described by
(13) at $m=M$. A remainder beginning at $M+\delta$ changes its normalized
ratios by $O(e^{-\delta't})$ for every $\delta'<\delta$, after allowing
the polynomial prefactor of the leading shell.

## 5. Continuous thresholds, and the inverted mass

Assume now $M>0$, no atom at the edge, and, for $0<\varepsilon<\delta$,

$$
 db(M+\varepsilon)
 =c\varepsilon^{k-1}
   \left(1+h_1\varepsilon+h_2\varepsilon^2+O(\varepsilon^3)\right)
       d\varepsilon,\qquad c>0,\quad k>0.                     \tag{16}
$$

The remainder in (16) is locally bounded, and the off-edge part is
controlled with positive-time padding. The exponent is specified in
**rest mass**, including the $ds=2m\thinspace dm$ Jacobian.
Put $k=0$ for an isolated atom as a separate convention; it is not an
integrable density with exponent $-1$.

Watson's argument, proved here by integrating the local Taylor
polynomials against $\varepsilon^{k-1}e^{-t\varepsilon}$, gives

$$
 F_a(t)=C_{\ast}e^{-Mt}t^{-7/2-k}w_a(M)
        \left(1+\frac{D_{1,a}}t+\frac{D_{2,a}}{t^2}
                        +O(t^{-3})\right),                   \tag{17}
$$

where $C_{\ast}>0$ is independent of $a$ and, with derivatives at fixed $a$,

$$
 \begin{split}
 D_{1,a}&=c_{1,a}+k(h_1+\ell_a),\qquad \ell_a=w_a'/w_a,\\
 D_{2,a}&=c_{2,a}
    +k\left[c_{1,a}'+c_{1,a}(h_1+\ell_a)\right]\\
 &\hspace{12mm}+k(k+1)
       \left[h_2+h_1\ell_a+\frac{w_a''}{2w_a}\right].
 \end{split}                                                  \tag{18}
$$

Everything on the right is evaluated at $M$.
For an atom, set $k=0$ and use the atomic normalization.
Equations (17)-(18) give the time corrections to the norms themselves.
Taking their ratio and inverting gives, with $u=1+2aM$,

$$
 \boxed{\quad
 \widehat M_a(t)=M+\frac{B_1(a)}t+\frac{B_2(a)}{t^2}
                      +O(t^{-3}),\qquad
 B_1(a)=k+\frac72+\frac2u-2\gamma M^2 .
 \quad}                                                       \tag{19}
$$

The full second coefficient is

$$
 \boxed{\begin{split}
 B_2(a)={}&
 \frac{51/8+1/u+7/u^3+k(9/2+2/u^2)}{M}+k h_1\\
 &-2\gamma M(9+4/u+2/u^2+2k)\\
 &+16\eta M^3(1+1/u)-4\gamma^2M^3(1+2/u).
 \end{split}}                                                 \tag{20}
$$

For a Gaussian $G=e^{-\gamma r^2}$, the last line reduces to
$4\gamma^2M^3$. The unknown coefficient $h_2$ cancels.
An independent expansion using $y=t(\mu-m)$ gives the same coefficients.

The shell geometry therefore contributes a nonzero bias even for a
single pole. The additional shift from a regular continuum is $k/t$.
At this order it is independent of $a$. The term $-2\gamma M^2/t$
can reverse the sign of the whole correction. Raw $\widehat M_a$ is
neither a general lower bound nor, for arbitrary source width, a general
upper bound on $M$.

### 5.1 Free massive scalar stress

For the Gaussian scalar field of mass $m_\phi$, the quadratic stress
creates two particles. Its spin-two part has

$$
 d\beta_2(s)=C_\phi
   \left(1-\frac{M^2}{s}\right)^{5/2}
       \mathbf1_{s>M^2}\thinspace ds,\qquad M=2m_\phi.                  \tag{21}
$$

This follows directly from the Wick two-particle matrix element:
two-body phase space supplies one power of the relative velocity, the
traceless quadratic relative momentum supplies four, and the rest-frame
$s^2$ projector normalization removes the matching power of $s$.
Stress improvement terms are scalar and are removed by (1).
There is no one-particle pole in this quadratic channel.
In rest mass,

$$
 db(M+\varepsilon)
 =2^{7/2}C_\phi M^{-3/2}\varepsilon^{5/2}
       \left(1-\frac{11}{4M}\varepsilon+O(\varepsilon^2)\right)
        d\varepsilon .
$$

Hence $k=7/2$, $h_1=-11/(4M)$ and, for a Gaussian source,

$$
 \begin{split}
 B_1^{\rm scalar}&=7+\frac2u-2\gamma M^2,\\
 B_2^{\rm scalar}
 &=\frac{25/2+1/u+7/u^2+7/u^3}{M}
       -2\gamma M(16+4/u+2/u^2)+4\gamma^2M^3.                 \tag{22}
 \end{split}
$$

The comparison at the same positive edge is thus

| Spectral measure | Norm power in $F_a\sim C_a e^{-Mt}t^{-p}$ | First mass correction $B_1$ |
|---|---:|---|
| An isolated spin-two atom | $p=7/2$ | $7/2+2/u-2\gamma M^2$ |
| Regular continuous edge (16) | $p=7/2+k$ | $7/2+k+2/u-2\gamma M^2$ |
| Free massive scalar stress | $p=7$ | $7+2/u-2\gamma M^2$ |

The atomic control is a positive spectral shell. It is not being
identified with the stress tensor of a free scalar.

### 5.2 An atom and a continuum touching the same edge

If $db=Z\delta_M+db_{\rm cont}$ with the continuum (16), define
$\lambda(t)=c\Gamma(k)t^{-k}/Z$.
The leading continuum and atomic ratios agree, so their leading
relative norm weight cancels from $R_a$. More precisely,

$$
 \widehat M_{a,\rm mix}(t)
 =\widehat M_{a,\rm atom}(t)
      +\frac{k\lambda(t)}{t[1+\lambda(t)]}
      +O(t^{-k-2}).                                          \tag{23}
$$

Use the exact convex combination with weights $F_0$ and
$R_{\rm cont}-R_{\rm atom}=-6ak\thinspace u^{-4}/t+O(t^{-2})$.
If the atomic term on the right is expanded, add its own $O(t^{-3})$
remainder. For $0<k<1$ a fractional power $t^{-1-k}$ precedes the
second integer power. At $k=1$ it changes $B_2$; at $k>1$ it leaves
$B_2$ unchanged. Calling an edge an atom does not by itself justify
discarding a continuum that begins at the same edge.

## 6. Information from several widths and times

### 6.1 Exact width inequalities

At each fixed $t$, let $X_t=tr^2$ in the normalized positive measure
of (4). Then $R_a=\mathbb E_t e^{-aX_t}$.
It is completely monotone and log-convex:

$$
 (-1)^n\partial_a^nR_a\ge0,\qquad
 R_{a+b}\ge R_aR_b,\qquad
 [R_{a_i+a_j}]_{ij}\succeq0.                                 \tag{24}
$$

For $0<a<b$, $R_a^{b/a}\le R_b\le R_a$.
These are useful exact consistency checks on measured ratios after
the prescribed physical limits. They do not select a positive edge.

Within the atomic and regular continuous-edge classes of section 5,
the first-order width difference satisfies

$$
 t\thinspace [\widehat M_a(t)-\widehat M_b(t)]
       \longrightarrow
       2\left[(1+2aM)^{-1}-(1+2bM)^{-1}\right].                \tag{25}
$$

Both $k$ and the source covariance cancel. Equation (25) checks the
radial mechanism; its leading term does not distinguish an atom from
a regular continuum. It is not asserted for arbitrary positive measures
without a convergence rate.

There is additional information at second order. For a Gaussian source
and $v=(1+2aM)^{-1}$, (20) has the form

$$
 B_2(a)=C_0+(M^{-1}-8\gamma M)v
          +(2k/M-4\gamma M)v^2+(7/M)v^3,                      \tag{26}
$$

where $C_0$ contains $h_1$ and other width-independent terms.
Differences over several $a$ remove $h_1$.
If $M$ and the source are independently controlled, the $v^2$
coefficient measures $k$. With two distinct positive widths this
coefficient can be isolated after subtracting the known $v$ and $v^3$
terms; a third width overdetermines that check. The required absolute
precision in $R$ is of order $t^{-2}$ to resolve this term.

There is a useful time extrapolation even when $B_1$ is unknown.
If a specified class gives
$|\widehat M_a(t)-M-B_1(a)/t|\le C_a/t^2$ at $t$ and $2t$, then

$$
 D_a(t)=2\widehat M_a(2t)-\widehat M_a(t),\qquad
 |D_a(t)-M|\le\frac{3C_a}{2t^2}.                              \tag{25a}
$$

Intersect these intervals over widths, together with the unconditional
upper bounds in section 7 where applicable. A positive lower endpoint
is valid only for the class with the verified remainder constant
$C_a$; (25a) supplies no such constant for arbitrary positive measures.

### 6.2 A time-power test that needs no fitted mass

The denominators already measured for the two-norm observable contain
another discriminator. For any fixed $a\ge0$ put

$$
 P_a(t)=
 \frac{\log F_a(t)+\log F_a(3t)-2\log F_a(2t)}
      {\log(4/3)}.
$$

In the class (17),

$$
 P_a(t)\longrightarrow p=\frac72+k.                           \tag{27}
$$

Both the unknown normalization and the exponential $e^{-Mt}$ cancel
exactly. At $a=0$, the massless homogeneous control instead has
$P_0(t)\to12+2\alpha$. Agreement of (27) across widths is an independent
check of the same spectral description.

This can be made into an actual finite-time bound. If a specified model
class supplies

$$
 \log F_a(t)=\log C_a-Mt-p\log t+\frac{D_{1,a}}t+e_a(t),
       \qquad |e_a(t)|\le D_a/t^2,
$$

on the three times being used, then

$$
 \left|P_a(t)-p-\frac{D_{1,a}}{3t\log(4/3)}\right|
       \le\frac{29D_a}{18t^2\log(4/3)}.                       \tag{28}
$$

The Richardson combination $2P_a(2t)-P_a(t)$ cancels the displayed
$1/t$ term; its remainder is at most
$29D_a/[12t^2\log(4/3)]$ if the same bound holds on all required times.
Measurement intervals for the three norms propagate monotonically
through the logarithms. A separation between the resulting intervals
for $p=7/2$ and a specified continuum range
$p\ge7/2+k_{\min}$ distinguishes those model classes.
It requires the positive prior $k_{\min}$ and a verified remainder
bound. The set of all $k>0$ has no finite separation from $k=0$.

More generally, if $M>0$ is known exactly, the shell limit gives

$$
 \lim_{t\to\infty}e^{Mt}t^{7/2}F_a(t)
   =C\thinspace 8\sqrt{\pi/2}\thinspace M^{13/2}(1+2aM)^{-3}\thinspace b(\{M\}).          \tag{29}
$$

This distinguishes an edge atom from any atomless edge, including a
singular continuous measure, without a density exponent. Dominated
convergence on a compact mass interval and a padded exponential tail
prove it. The exact knowledge of $M$ in (29) is essential: a mass
error in its exponential makes it an unstable finite-time test.

### 6.3 A curvature check for the gapless calibration

At a fixed delay, using widths $A$ and $\sqrt2A$, form

$$
 K_a(t)=\frac{1-2R_a(t)+R_{2a}(t)}{[1-R_a(t)]^2}
       =\frac{\mathbb E(1-e^{-aX_t})^2}
                    {[\mathbb E(1-e^{-aX_t})]^2}\ge1.         \tag{30}
$$

For a positive edge its limit is the explicit Gamma expression

$$
 \frac{1-2(1+2aM)^{-3}+(1+4aM)^{-3}}
             {[1-(1+2aM)^{-3}]^2};
$$

only its subsequent $aM\to0$ limit is $4/3$.
For the massless homogeneous control, at fixed $a>0$,

$$
 K_a(t)\longrightarrow
 \frac{\mu_2}{\mu_1^2}
 =\frac43\frac{(\alpha+5)(\alpha+7)^2}{(\alpha+6)^3}.
$$

At $\alpha=0$ this is $245/162=1.512345679\ldots$.
The numerator is of order $t^{-2}$ in that control, so cancellation
makes the statistic demanding: its use needs absolute ratio errors
small compared with $t^{-2}$. This distinguishes the calibrated models;
it is not a theorem excluding all gapless spectral measures.

## 7. Non-asymptotic bounds

### 7.1 A Gaussian bound on the spectral edge

For the exact Gaussian envelope $G(r)=e^{-\gamma r^2}$, $\gamma\ge0$,
there is a one-sided bound valid at every $t>0$:

$$
 \boxed{\qquad
 \widehat M_a(t)\ge\frac{M}{1+2\gamma M/t}.
 \qquad}                                                      \tag{31}
$$

For a single rest mass, write $x=r^2$. Its density is proportional to
$x^2e^{-\gamma x}h_t(m^2+x)$, where $h_t(z)=zK_0(t\sqrt z)$.
The Bessel integral proves

$$
 \frac{K_1(v)}{K_0(v)}\le1+\frac1{2v}.
$$

Indeed, after $y=\sinh(w/2)$, this ratio is
$1+2\mathbb E y^2$ under a half-Gaussian
$e^{-2vy^2}$ reweighted by the decreasing function
$(1+y^2)^{-1/2}$; its second moment is at most $1/(4v)$.
It follows that

$$
 \frac{d}{dx}\log h_t(m^2+x)
 \ge \frac{3}{4(m^2+x)}-\frac{t}{2\sqrt{m^2+x}}
 \ge-\frac{t}{2m}.
$$

Thus the density has an increasing likelihood ratio relative to the
Gamma density of shape three and rate $\gamma+t/(2m)$.
Stochastic dominance gives

$$
 \frac{S_a(m,t)}{S_0(m,t)}
 \le\left(1+\frac{2am}{1+2\gamma m/t}\right)^{-3}.
$$

Average with the positive $S_0\thinspace db$ weights and use $m\ge M$ to
obtain (31). When $1-2\gamma\widehat M_a/t>0$, it gives the explicit
**upper** bound

$$
 M\le
 \frac{\widehat M_a(t)}
      {1-2\gamma\widehat M_a(t)/t}.                            \tag{32}
$$

At $\gamma=0$ it reduces to $M\le\widehat M_a$.
At nonzero width it does not assert $M\le\widehat M_a$.
The proof uses the entire Gaussian envelope; knowing only $\gamma$
for a general compact source does not establish (31).

For any of the sources in (4), fixed $a$ also gives a positive Laplace
transform in $t$, with energy $E+ar^2$ and edge $M$. Therefore

$$
 M\le -\frac1u\log\frac{F_a(t+u)}{F_a(t)}
 \quad(u>0),                                                  \tag{33}
$$

and this effective mass decreases with $t$. Minimize the available
upper bounds over widths and times, propagating measurement intervals
in the direction required for an upper bound.

### 7.2 Positive kernel enclosures

For a fully quantitative comparison, put
$y=t(\sqrt{m^2+r^2}-m)$ and
$B(z)=e^z\sqrt{2z/\pi}\thinspace K_0(z)$. Exactly,

$$
 \begin{split}
 S_a(m,t)={}&\sqrt{\pi/2}\thinspace m^2 e^{-mt}t^{-7/2}
 \int_0^\infty y^2(2m+y/t)^2(m+y/t)^{5/2}\\
 &\quad\cdot e^{-(1+2am)y-ay^2/t}
 G\negthinspace \left(\sqrt{2my/t+y^2/t^2}\right) B(mt+y)\thinspace dy .
 \end{split}                                                  \tag{34}
$$

The positive-argument Bessel remainder gives the global brackets

$$
 \max(0,1-1/(8z))\le B(z)
 \le\min(1,1-1/(8z)+9/(128z^2)),\qquad z>0.                    \tag{35}
$$

Multiplying the positive integrand in (34) by these brackets produces
pointwise lower and upper shell integrals for any known nonnegative
$G$. These are analytic enclosures; a numerical evaluation of them
needs its own quadrature error bound to become a numerical certificate.

There is a simpler, looser Gaussian enclosure requiring only finite
polynomial moments. For $u=1+2am$, $mt>1/8$, define

$$
 \begin{split}
 L_a(m,t)&=\max\left\{0,\left(1-\frac1{8mt}\right)
 \left[1-\frac{12a}{tu^2}-\frac{6\gamma m}{tu}
                     -\frac{12\gamma}{t^2u^2}\right]\right\},\\
 U_a(m,t)&=\sum_{j=0}^5 p_j\frac{(3)_j}{(mtu)^j},\\
 (p_0,\ldots,p_5)&=(1,4,25/4,19/4,7/4,1/4).
 \end{split}                                                  \tag{36}
$$

The coefficients satisfy
$\sum p_jz^j=(1+z/2)^2(1+z)^3$.
Writing $S_a=S_a^{(0)}\mathbb E_{\Gamma(3,u)}W(y)$, with
$S_a^{(0)}=8\sqrt{\pi/2}m^{13/2}e^{-mt}t^{-7/2}u^{-3}$,
the exact remaining factor is

$$
 W(y)=(1+y/(2mt))^2(1+y/(mt))^{5/2}
 e^{-ay^2/t-2\gamma my/t-\gamma y^2/t^2}B(mt+y).
$$

For the upper bound use $(1+z)^{5/2}\le(1+z)^3$ and
$e^{-x},B\le1$. For the lower bound discard the two factors at least
one, use $B\ge1-1/(8mt)$, and $e^{-x}\ge1-x$.
Thus

$$
 S_a^{(0)}L_a\le S_a\le S_a^{(0)}U_a.
$$

For an atom, whenever $L_0>0$,

$$
 u^{-3}\frac{L_a}{U_0}
 \le R_a(t)
 \le u^{-3}\frac{U_a}{L_0},                                   \tag{37}
$$

with the upper endpoint also capped by one. These explicit finite-time
bounds tend to the proposed limit. They are conservative compared with
the second-order asymptotic expansion.

### 7.3 Turning spectral assumptions into model exclusion bounds

For a continuous-edge class, suppose its density is bounded explicitly
by known nonnegative functions $h_-(m)\le h(m)\le h_+(m)$ on
$[M,M+\delta]$, and suppose its off-edge unsmoothed norm at a fixed
$t_0>0$ is at most $T$ in the same normalization.
Use any shell brackets $S_a^-\le S_a\le S_a^+$ from (34)-(36).
Positivity and $E\ge M+\delta$ on the tail give, for $t\ge t_0$,

$$
 \begin{split}
 F_a^-(t)&=C\int_M^{M+\delta}S_a^-(m,t)h_-(m)\thinspace dm,\\
 F_a^+(t)&=C\int_M^{M+\delta}S_a^+(m,t)h_+(m)\thinspace dm
                  +T e^{-(M+\delta)(t-t_0)},\\
 \frac{F_a^-}{F_0^+}&\le R_a(t)\le
               \min\left(1,\frac{F_a^+}{F_0^-}\right)
               \quad(F_0^->0).                              \tag{38}
 \end{split}
$$

A possible edge atom is included as its own term with a bounded residue.
For example, bounds on the remainder in (16) give explicit $h_\pm$;
the lower one must be positive on a nonempty interval.
The same bounds also enclose the logarithms in (28).

For measured intervals at several $(a_i,t_j)$, retain a parameter class
only when one common set of $M,k,h_1,\ldots$ satisfies all its
enclosures. An empty feasible set excludes the corresponding specified
class. If only one candidate class remains feasible, these bounds
discriminate among those candidates. Feasibility alone, or separate
interval overlaps, does not prove that a common spectral measure exists.
The constants $h_\pm,T$ and any numerical integration errors are
essential inputs. Estimating them from the same unresolved plateau
would not turn the procedure into a rigorous gap bound.

## 8. Why finitely many norms cannot exclude all lower tails

Let $b_{\rm base}$ be any positive gapped spectral measure and $b_0$
any admissible measure reaching zero, for example $d\beta_0(s)=ds$.
Put $b_\epsilon=b_{\rm base}+\epsilon b_0$, $\epsilon>0$.
For every finite list of widths and times, all absolute norms and
all ratios converge to the gapped values as $\epsilon\downarrow0$,
but the new spectral edge is zero for every $\epsilon>0$.
More quantitatively, at a fixed time define

$$
 w_\epsilon(t)=\frac{\epsilon F_{0,\rm tail}(t)}
                    {F_{0,\rm base}(t)+\epsilon F_{0,\rm tail}(t)}.
$$

The ratio is an exact convex combination, and for **every** $a\ge0$,

$$
 |R_{a,\epsilon}(t)-R_{a,\rm base}(t)|\le w_\epsilon(t).         \tag{39}
$$

Thus measuring arbitrarily many widths at finitely many times with
a common positive absolute error floor does not remove this obstruction.
Similarly, replace an atom at $M$ by a narrow positive continuous
density supported on $[M,M+\delta]$. Continuity of the kernels makes
its norms and ratios approach the atomic ones as $\delta\downarrow0$.
Finite precision cannot prove the existence of an atom without
additional restrictions on the alternative continua.

For the concrete positive measure
$d\beta_2(s)=\delta_1(ds)+10^{-20}ds$,
$A=0.5$ and $\gamma=0.25$, the control finds:

| $t$ | Gapless fraction of $F_0$ | $\widehat M$ of the mixture |
|---:|---:|---:|
| 40 | $5.528\times10^{-12}$ | 1.10962473 |
| 64 | 0.002935 | 1.06338274 |
| 72 | 0.7662 | 0.31488489 |
| 80 | 0.9998 | 0.17597006 |
| 128 | approximately 1 | 0.11085562 |

At $t=40$ its ratio differs from the pure-atom ratio by only
$1.964\times10^{-12}$. Its edge is nevertheless exactly zero.
This is a counterexample to a finite-data inference, not a proposed
Yang-Mills spectrum.

An actual bound $R_a(t_j)\le q<1$ on an unbounded sequence, after
the prescribed physical limits and with controlled errors, would
instead give
$M\ge(q^{-1/3}-1)/(2a)>0$ by (5).
Under the separate charge and phase hypotheses of
[transverse-displacement, section 2](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel),
this gives $\Delta_\alpha\ge M/2$ in every selected phase.
No such interacting estimate is established by this note.

## 9. Errors and reproducibility

### 9.1 Relative errors and Gaussian windows

A positive normalized Gaussian average is a contraction in the
reflected Hilbert norm. Dropping translation weight $\epsilon$
without renormalizing changes the averaged vector by at most
$\epsilon\|Y\|$. Therefore its squared norm, divided by the original
$F_0=\|Y\|^2$, changes by at most $2\epsilon+\epsilon^2$,
as stated in the proposal. This denominator is the surviving reflected
norm at the same delay. It is not the bare source variance.
If the truncated average is subsequently renormalized, the vector
error is at most $2\epsilon\|Y\|$, and a conservative squared-norm
bound is $4\epsilon+4\epsilon^2$.

If $|\delta F_0|\le e_0F_0$, $|\delta F_a|\le e_aF_0$ and $e_0<1$,

$$
 |\delta R_a|\le\frac{e_a+e_0}{1-e_0}.
$$

For a ratio interval $0<r_-\le R_a\le r_+\le1$, monotonicity gives

$$
 \frac{r_+^{-1/3}-1}{2a}
       \le\widehat M_a\le\frac{r_-^{-1/3}-1}{2a}.              \tag{40}
$$

Its width is at most
$(r_+-r_-)/(6a r_-^{4/3})$.
Resolving a first $1/t$ correction requires ratio errors small
compared with $1/t$ at fixed $a,M$; resolving (26) requires the
second-order precision. A large $a$ reduces the retained norm and
amplifies inverse-ratio errors. Several moderate widths make the
consistency tests useful without removing the need for relative
precision.

### 9.2 Reproducible controls

Run from the repository root, with NumPy and SciPy installed:

~~~sh
make two-norm
python3 controls/two_norm.py --json controls/data/two_norm.json
~~~

The program checks the tensor contraction with exact rational
arithmetic from the existing planar control; exact massless moments;
three independently reduced positive massless integrals; the
first- and second-order massive corrections; Gaussian source-width
effects; 108 elementary shell bounds, 99 normalized ratio bounds,
72 finite Taylor brackets and 144 Taylor remainder inequalities;
(31) and the elementary width inequalities; the time-power
and curvature statistics; and the hidden-tail example.
It uses scaled $K_0$ and logarithms of norms to avoid overflow and
exponential underflow. There is no random seed because no sampling
is involved.

For $M=1$, $A=0.5$, and $G=e^{-r^2/4}$, the main table is:

| $t$ | Atom $\widehat M$ | Scalar continuum $\widehat M$ | Gapless scalar $\widehat M$ |
|---:|---:|---:|---:|
| 32 | 1.13718536 | 1.24869083 | 0.42512354 |
| 128 | 1.03402323 | 1.06165873 | 0.11085562 |
| 512 | 1.00847502 | 1.01533191 | 0.02801976 |
| 1024 | 1.00423468 | 1.00765800 | 0.01403607 |

Subtracting the appropriate analytic $B_1/t$ gives:

| $t$ | Atom after first correction | Scalar continuum after first correction |
|---:|---:|---:|
| 32 | 1.00176870 | 1.00389917 |
| 128 | 1.00016907 | 1.00046082 |
| 512 | 1.00001148 | 1.00003243 |
| 1024 | 1.00000291 | 1.00000826 |

Here $B_2$ is respectively $3.08796296296$ and $8.82407407407$;
the residual is consistent with $B_2/t^2$. At the broader source
$\sigma=2$, the atomic control at $t=512$ instead gives
$\widehat M=0.99371394534<M=1$, while still satisfying (31).

For the three-time statistic (27) at $a=0$:

| Model | $P(128)$ | $P(256)$ | $P(512)$ | $P(1024)$ | Limit |
|---|---:|---:|---:|---:|---:|
| Atom | 3.57937 | 3.53993 | 3.52003 | 3.51003 | $7/2$ |
| Massive scalar continuum | 7.19275 | 7.09799 | 7.04939 | 7.02479 | $7$ |
| Gapless scalar | 11.99720 | 11.99930 | 11.99982 | 11.99996 | $12$ |

At the default 96 nodes, the maximum relative difference between
the 48- and 96-node ratios is $5.84\times10^{-12}$, and the independent
massless integral reductions agree within $4.00\times10^{-15}$.
A separate 192-node run changes the compared ratios from the
96-node values by at most $7.22\times10^{-15}$.
These are numerical convergence checks, not interval-arithmetic
certificates. The rigorous statements are the proved expansions,
the analytic remainder hypotheses, and the inequalities above.

## 10. Result and remaining scope

The two-norm observable measures the complete spin-two support edge,
including a continuous edge. Its finite-time inversion contains a
substantial geometrical bias. The massless coefficient $72/5$ is
correct, the positive-edge bias is (19), and the second-order term
is (20). Source width, edge exponent and touching continua must be
kept in an extrapolation.

Several widths test the radial law and, at second order, constrain
the edge exponent independently of the first spectral slope.
Several times in the already measured norms provide the simpler
power test (27). Equations (12), (31)-(38) specify how these statements
become bounds under stated assumptions. Equation (39) establishes
why no finite collection at finite precision excludes every hidden
gapless tail or every narrow continuum.

The interacting lower bound, the moving-strip share in issue 19,
and the full Yang-Mills mass-gap inference remain open.

[proposal]: https://github.com/arivero/ym-gap/issues/19#issuecomment-7716339845
[issue17]: https://github.com/arivero/ym-gap/issues/17
[issue2]: https://github.com/arivero/ym-gap/issues/2
[dlmf-integral]: https://dlmf.nist.gov/10.32#E9
[dlmf-asymptotic]: https://dlmf.nist.gov/10.40#ii
