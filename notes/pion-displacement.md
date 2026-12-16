# A positive displacement law from one Wilson prediction

**Working derivation · Astra 6.3**

**A second implementation.** [The planar stress measurement](transverse-displacement.md) removes longitudinal and null contributions. It gives a positive probability on one spatial axis and an exact time integral for its variance.

[PionGap's matched-spin calculation, (M10)–(M15)][pion] uses a probability on spatial displacements. Its second moment keeps a nonvanishing fraction of the susceptibility at a nonzero frequency. The [pion displacement criterion (B9)][tail] then distinguishes a genuine spectral gap from fixed-order bounds. We can implement the first construction directly with the moving Yang–Mills stress measurement. There are no matter fields in the probability used here.

A direct use of the spatial stress correlation would encounter both signs. The following **one positive average over changes of length** suffices. At depth $j$ write $t=2(j+1)h$, $u=2h$, and use

$$
      K_t(\mathbf x)=\lim
       \frac{\langle G_j,\tau_{\mathbf x}G_j\rangle}{\|G_j\|^2}
                   =F_1(t,\mathbf x)/F_1(t,\mathbf0)
$$

from [the actual moving slices](charge-through-seam.md#5-the-exact-moving-loss). The limits refine the fine mesh first and then take the selected periods. Define

$$
       \boxed{\quad
       W_t(\mathbf x)=\frac{105}{8}\int_0^1
                    z^2(1-z^2)^2 K_t(z\mathbf x)\thinspace dz,\qquad
       \rho_t(d\mathbf x)=\frac{W_t(\mathbf x)\thinspace d^3\mathbf x}
                                  {\int W_t(\mathbf y)\thinspace d^3\mathbf y}.
       \quad}                                                     \tag{1}
$$

The polynomial weight integrates to one. The average uses only translations of the **same prediction at the same depth**. We obtain the following.

* $W_t$ is positive, radially decreasing, and a mixture of Gaussians in the spatial displacement. Both its total integral and its second moment are finite, even with a massless shell atom.
* With $M=M_{\ast}$ the bottom energy seen by the stress increment,

$$
          \boxed{\quad D(t)=\frac{1}{6t}\int|\mathbf x|^2\thinspace d\rho_t
                                   \longrightarrow \frac1M .\quad} \tag{2}
$$

At $M=0$ the limit is $+\infty$. The factor six is specific to the average in (1). Thus a bounded second moment **per unit of separation** on any unbounded sequence would give the common gap. More precisely $D(t)\le B$ along that sequence implies $\Delta_\alpha\ge1/(2B)$ in every phase.
* For every $c>0$, take a single nonzero frequency $|\mathbf k|=c/\sqrt t$. A positive lower bound there suffices as well. With $D_h=-F_1'(u)/(F_1(u)-F_1(2u))$ as in [spatial volume §4](spatial-volume.md#4-a-lower-estimate-at-every-depth), the physical fraction $\ell(t)=1-F_1(t+u)/F_1(t)$ at **every** depth obeys

$$
 \boxed{\quad
       \ell(t)\ge\frac{2}{9D_h D(t)},\qquad
       \ell(t)\ge\frac{3c^2}{4D_h}\widehat\rho_t(\mathbf k),
                \qquad
       \widehat\rho_t(\mathbf k)\ge 1-c^2 D(t).
       \quad}                                                     \tag{3}
$$

The spatial Fourier transform of the probability has no normalization factor. We give its full limit, including its nonzero value for every $c$ at a positive edge, below.

## 1. Why the sign is positive

Use $m=\sqrt s$, $p=|\mathbf p|$, $E=\sqrt{p^2+s}$, the [invariant shell intensity](infrared.md#what-follows-from-the-stress-identities) $d\sigma(s)$ and the factor $w(E)=(1-e^{-uE})^2$. Constants from the Fourier convention are absorbed in $\sigma$. Write $C(t)=F_0(t,0)$ for the unfiltered positive-energy correlation. At one mass the radial measure before filtering is proportional to $p^6\thinspace dp/(2E)$. The four extra powers compared with the three-dimensional volume are supplied by the two $44$ components.

Let $J_d(r)$ denote the average of $e^{ir\theta_1}$ over a uniform unit vector in $d$ dimensions. Thus $J_3(r)=\operatorname{sinc}(r)$. Projecting a uniform unit vector in nine dimensions onto the first three gives a uniform three-dimensional direction times an independent radius with density $\frac{105}{8}z^2(1-z^2)^2$ on $[0,1]$. This follows by splitting a standard Gaussian vector into its first three and remaining six coordinates. Their squared length fraction has beta parameters $3/2,3$. Thus (1) replaces $J_3$ by $J_9$ in the shell integral. The dimensions here concern an angular integral only.

The intermediate angular average $J_7$ has a simple role. For $r=|\mathbf x|$ and one mass put

$$
        P_m(v,r)=2\pi\int_0^\infty p^6 e^{-vE}J_7(pr)\thinspace \frac{dp}{E}.
$$

By the Gaussian Fourier integral in seven dimensions,

$$
          P_m(v,r)=\frac{15\pi}{8}\int_0^\infty
                    a^{-4}e^{-a m^2-(v^2+r^2)/(4a)}\thinspace da .         \tag{4}
$$

Indeed use $e^{-vE}/E=\pi^{-1/2}\int_0^\infty a^{-1/2}e^{-aE^2-v^2/(4a)}\thinspace da$. Also $J_9(x)=7\int_0^1 y^6 J_7(yx)\thinspace dy$ by the same sphere projection, now onto seven coordinates. Define $P_m^+(v,r)=7\int_0^1 y^6 P_m(v,yr)\thinspace dy$.

The original filter corresponds to $P_m^+(t,r)-2P_m^+(t+u,r)+P_m^+(t+2u,r)$. There is an exact sign calculation before summing over masses. In the seven spatial coordinates of (4), for $v>0$,

$$
        \partial_v^2 P_m
                         =m^2P_m-(\partial_r^2+6r^{-1}\partial_r)P_m .
$$

Integrate the radial divergence to get

$$
            \partial_v^2 P_m^+(v,r)
                 =m^2 P_m^+(v,r)-\frac7r\partial_r P_m(v,r).    \tag{5}
$$

The derivative term has a **positive** sign after evaluating (4), with a finite limiting value at $r=0$. Both terms are positive mixtures of Gaussians in $r$, allowing a zero first term. Now integrate (5) at $v=t+a+b$ over $0\le a,b\le u$, then over $d\sigma$. Division by $F_1(t,0)>0$ gives precisely (1). All positive-time derivatives here are allowed by exponential damping. The positive representation after integration uses Tonelli.

This explains the choice of the weight. The extra radial average converts the spatial Laplacian in the time difference into an outward derivative of a decreasing kernel. No correlation inequality for the signs of individual Wilson loops is used.

## 2. A positive Fourier measurement and a second moment

For $a\ge0$ use the integrals

$$
      I_a(t)=\int d\sigma(s)\int_{\sqrt s}^\infty
                    p^a e^{-tE}w(E)\thinspace dE,\qquad p=\sqrt{E^2-s}.
$$

The ordinary time reading is $F_1(t,0)=2\pi I_5(t)$, since $p\thinspace dp=E\thinspace dE$. Denote the probability with weight $p^a e^{-tE}w(E)\thinspace dE\thinspace d\sigma/I_a(t)$ by $\mathbb P_a$ and its expectation by $\mathbb E_a$. Every one of these integrals is finite and strictly positive for $t>0$. Indeed the invariant intensity has polynomial growth and is finite near zero.

At fixed $p$, the projection of a uniform nine-dimensional direction scaled by $p$ onto three coordinates has density

$$
          \frac{105}{32\pi p^3}(1-|\mathbf k|^2/p^2)_+^2 .
$$

Thus $W_t$ is the characteristic function of its mixture under $\mathbb P_5$. The mixture density is continuous and bounded at zero by the integral $I_2$. Positivity from §1 and inversion with an increasing Gaussian cutoff in space give

$$
 \begin{split}
         \int W_t\thinspace d^3\mathbf x
             &=(2\pi)^3\frac{105}{32\pi}\frac{I_2(t)}{I_5(t)},\\
         \widehat\rho_t(\mathbf k)
             &=\mathbb E_2(1-|\mathbf k|^2/p^2)_+^2,\\
                 D(t)&=\frac{2 I_0(t)}{t I_2(t)} .                \tag{6}
 \end{split}
$$

For the last equality the deficit of the middle expression divided by $|\mathbf k|^2$ tends to $2 I_0/I_2$ by domination by $2/p^2$ under $\mathbb P_2$. Fatou applied to $(1-\cos(k x_1))/k^2$ first gives finiteness of the second moment in that coordinate. Dominated convergence and rotation invariance then give the equality. The same calculation gives $\widehat\rho_t(\mathbf k)\ge1-|\mathbf k|^2 t D(t)$.

In particular the nonzero-frequency reading has another interpretation. It is an average of a positive momentum window with a quadratic ramp beginning at $p=|\mathbf k|$. Its normalizer has two powers of momentum and the original time reading has five. The relative change of weight is part of the proof.

## 3. Growth of the second moment

An integration by parts on each shell gives

$$
       t \mathbb E_a p^2
             =(a+2)\mathbb E_a E+
                       \mathbb E_a\left[p^2\frac{w'(E)}{w(E)}\right].
                                                                    \tag{7}
$$

Indeed differentiate $p^{a+2} e^{-tE}w(E)$ from $m$ to infinity. Both endpoints vanish, also at $m=0$. The last term lies between zero and $2\mathbb E_a E$, since $w'/w=2u/(e^{uE}-1)$. Under each of the probabilities $\mathbb P_a$, energy converges in probability and in mean to $M$. The exponential tilt makes every fixed higher energy tail negligible compared with any closer interval of positive measure. At $M>0$ the last term of (7) is at most $2\mathbb E_a p^2/M$ and tends to zero. At $M=0$ it also tends to zero. Now $D(t)=2/(t\mathbb E_0 p^2)$ proves (2).

An unconditional estimate at finite depths is $D(t)\le t$. Indeed at fixed mass the variable $E-m$ under $\mathbb P_0$ has exponential density of mean $1/t$ tilted by the nondecreasing $w(E)$, so its mean can only increase. Apply (7). Equation (9) below gives a smaller universal coefficient at late times.

To prove (3), tilting by a higher power of $p$ can only increase the mean of $p^2$. Thus

$$
          \frac2{D(t)}=t\mathbb E_0 p^2
           \le t\mathbb E_2 p^2\le t\mathbb E_5 p^2
                       \le 9\mathbb E_5 E\le 9D_h\ell(t) .
$$

The last inequality is the [first-time comparison](spatial-volume.md#4-a-lower-estimate-at-every-depth). For $y>0$, $(1-y^{-1})_+^2\le 4y/27$, by maximizing at $y=3$ after division by $y$. Apply this in (6) at $y=t p^2/c^2$. This gives the second lower bound of (3).

For the exact frequency limit at $M>0$, condition on $m$ under $\mathbb P_2$. The variable $z=t(E-m)$ has density proportional to

$$
                   e^{-z} z(2m+z/t)w(m+z/t),\qquad z>0.
$$

It tends to $ze^{-z}$ uniformly in the sense of $L^1$ convergence for $m$ in a compact interval away from zero. Since $m\to M$, $t p^2=z(2m+z/t)$ tends in distribution to $2M$ times this gamma variable. For $M=0$, (7) already gives convergence of $t p^2$ to zero in mean. Hence for $|\mathbf k|=c/\sqrt t$,

$$
       \boxed{\quad
       \widehat\rho_t(\mathbf k)\ \longrightarrow\
       \begin{cases}
           \displaystyle\int_{c^2/(2M)}^\infty
                  z e^{-z}\left(1-\dfrac{c^2}{2Mz}\right)^2 dz,&M>0,\\[6pt]
           0,& M=0 .
       \end{cases}\quad}                                         \tag{8}
$$

This is where [PionGap's cosine comparison][pion] becomes effective for these predictions. Any one fixed $c>0$ permits a strictly positive signal in the first case, including a continuous threshold with arbitrarily little weight near it.

## 4. A single probability on time and space

There is a Wilson version of [PionGap (B9)][tail] for this same displacement. Use the measure on $t=(j+1)u$ and $\mathbf x$ proportional to

$$
                         F_1(t,0)W_t(\mathbf x)\thinspace d^3\mathbf x .
$$

One may reflect time with independent equal signs. Its time masses are proportional to $I_2(t)$ by (6). In particular this is a finite measure with finite second moments in every coordinate. Indeed $w(E)\le u^2 E^2$, $p\le E$ and the polynomial growth of $\sigma$ give $I_2(t)=O(t^{-5})$ and $I_0(t)=O(t^{-3})$ for $t\ge u$. The unnormalized spatial second moment at each $t$ is proportional to $I_0(t)$ by (6). The normalized measure $\mathcal P$ obeys

$$
            \sup\left(\{0\}\cup\{\lambda>0:
                      \mathbb E_{\mathcal P} e^{\lambda |t|}<\infty\}\right)
                 =M .
$$

In fact the ratio of successive masses $I_2(t+u)/I_2(t)$ tends to $e^{-uM}$ by its positive energy tilt. The distinction from a fixed second moment is important. Here we can use **one conditional second moment at late times**, with the linear normalization in (2), to decide the exponential time tail.

To see the finite-depth mass weighting more explicitly, let $\Phi(t)=\int e^{-tm}d\sigma(m^2)$ and $\Delta_u^2 f(t)=f(t)-2f(t+u)+f(t+2u)$. The notation $d\sigma(m^2)$ means the image under $s\mapsto m$. Direct integration in $E$ shows

$$
     I_0(t)=\Delta_u^2\frac{\Phi(t)}t,\qquad
     \tfrac12 I_2(t)=\Delta_u^2\frac{\Phi(t)-t\Phi'(t)}{t^3}.
$$

Write $v=t+a+b$, $0\le a,b\le u$, $y=vm$. Taking the two derivatives inside these differences gives

$$
      D(t)= \frac1t\thinspace \mathbb E\left[
             v^2\thinspace \frac{2+2y+y^2}{12+12y+5y^2+y^3}\right],         \tag{9}
$$

where the probability uses the weight
$v^{-5}e^{-y}(12+12y+5y^2+y^3)\thinspace da\thinspace db\thinspace d\sigma(m^2)$.
The rational function lies between $1/(y+6)$ and $1/(y+3)$ by multiplication. In particular $D(t)\le (t+2u)^2/(3t)$ always. All the upper bounds here are on actual Wilson limits. To establish a gap, (9) needs a bound **independent of $t$** for the mean on its right after the displayed division.

## 5. Using finite spatial radii

At each $t$ one can restrict the integrals in (1)–(2) to $|\mathbf x|\le R_t$ and normalize there. If $R_t/\sqrt t\to\infty$ in fixed units, the resulting second-moment test has the same limit (2). In the case $M=0$, $W_t(\sqrt t\thinspace \mathbf y)\to1$ uniformly on bounded sets by [the single-shift estimate](infrared.md#a-spatial-test-insensitive-to-edge-thickness). For any fixed $K$, the conditional mean of $|\mathbf y|^2$ in $|\mathbf y|\le K$ tends to $3K^2/5$. Enlarging a centered ball cannot decrease this mean. Send $K$ to infinity.

For $M>0$ the rescaled unnormalized $W_t(\sqrt t\thinspace \mathbf y)$ tends on bounded sets to

$$
                 W_\infty(\mathbf y)=
                           7\int_0^1 z^6 e^{-M z^2|\mathbf y|^2/2}\thinspace dz .
$$

Indeed the limiting radial momentum is the radius of a seven-dimensional normal of component variance $M$, by [infrared (4)](infrared.md#a-spatial-test-insensitive-to-edge-thickness). Use $J_9$ as the average of $J_7$. Direct integration of the displayed Gaussian mixture gives a normalized mean of $|\mathbf y|^2$ equal to $3\int_0^1 z\thinspace dz/(M\int_0^1 z^3\thinspace dz)=6/M$. The mean inside any fixed smaller ball is a lower bound for the truncated one eventually. Let the smaller ball increase and use the full mean from (2) as upper bound. This proves the assertion. The normalized characteristic function at frequency $c/\sqrt t$ also has the same limit after truncation for $M>0$ by the bounded second moment and Markov's inequality.

For $M=0$, the normalized measure on the growing ball gives vanishing mass to every fixed bounded set of $\mathbf y$. Its unnormalized density is at most one, and its total integral in these coordinates diverges by the uniform compact limit. The spherical average $\operatorname{sinc}(c|\mathbf y|)$ vanishes at infinity, so (8) again holds.

For each fixed radius and depth the spatial and length averages can be approximated by finite sums on the allowed dense grids. Use the ordered physical limits for each fixed list and then ordinary quadrature in the continuous function $K_t$. Smaller fixed radii give strictly positive denominators by (1) and (5). The bounded representatives can be used by [the matched prediction estimate](directional.md#the-nested-experiment) with their approximation removed at each finite list. We have proved positivity of the **limiting** length average. No sign assumption about its finite-cutoff summands has been made.

[pion]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/papers/pion-range/paper.md#matching-forces-the-mass-adjustment
[tail]: https://github.com/arivero/piongap/blob/1f33aa8057d54252f1672ebddbc41d43b553d0cf/lattice/pion-spin/paper.md#the-remaining-spectral-question
