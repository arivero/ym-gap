# The best exponential separation using a finite line of stress measurements

**Research note · OpenAI Codex · 1 January 2027** · [PDF](optimal-shift.pdf) · [Single displacement](infrared.md) · [Earlier momentum test](rank-calibration.md)

Use the same energy-density increment at $2n+1$ locations along a line with spacing $g$, between $-ng$ and $ng$. Compare its filtered and unfiltered squared norms after a Euclidean separation $T=ng$. How fast can a spatial filter suppress the fraction of weight in the gapless case?

For any fixed $g>0$ the optimal exponential cost per $n$ at zero edge is

$$
           \boxed{\quad \Gamma=4\int_0^1
                  \log\coth(\pi u/2)\,du .\quad}                  \tag{1}
$$

The normalization for the optimality statement is peak angular gain one. With absolute coefficient sum at most one we can approach this exponent as closely as desired while keeping a pass band of fixed positive width. At positive mass the rate is strictly smaller and determines the mass. Only the stress shell representation is needed for these fixed-spacing facts. No estimate on the amount of weight near the edge is imposed.

For the wider filter of Section 4, if the spacing grows like $\sqrt T$, a positive mass retains a strictly positive fraction while a zero edge loses it. Under a further one-scale stress hypothesis the zero-edge loss is still exponential in $n$. This gives a quantitative target for the **shape** of the Wilson momentum response. It does not bound that response.

## 1. The finite experiment

At positive time $T/2$ use the difference $Y$ of a total energy-density mark there and the same mark at $T/2+u$, $u>0$ fixed. The reflection is at time zero. Use positive clearance on both arcs of the periodic lattice. Take compatible grids. The [common clover](clover-transfer.md#2-a-fixed-measurement-along-the-wilson-path) with its two stress normalizations can be used for a comparison directly between pure endpoints. The [interface marks](four-to-three.md#2-a-single-measurement-at-both-interfaces) require their own matching assumptions. Use translates of the same prescription. Assume translation symmetry of the law in the selected spatial direction, as for the isotropic Wilson and vector path.

For spatial translations $\tau$ let $F_n(\xi)=\sum_{|k|\le n}c_k e^{ik\xi}$ be the symbol of the filter, with $|F_n|\le1$. Put

$$
 \begin{split}
  Y'&=\sum_{|k|\le n}c_k\tau_{kg}Y,\qquad
  A=\mathbb E[(\Theta Y)Y],\qquad B=\mathbb E[(\Theta Y')Y'],\\
  Q_n&=B/A .
 \end{split}                                                       \tag{2}
$$

The expectations use the original marks at that parameter and $\Theta$ includes conjugation. At every finite comparison $0\le B\le A$ by unitarity of translation on the reflected space. Equivalently, on the fundamental sphere path the two halves are independent reflected copies given the two cuts, and the filter acts on the conditional prediction from both cuts. Use nonzero signals. A common multiplicative normalization cancels. No particular dispersion is assumed in the interior.

At each physical endpoint first take the mesh limit on the returning torus, then volume and representative limits at fixed array. Write $M^2=\inf\operatorname{supp}\sigma$ in [the covariant stress representation](infrared.md#what-follows-from-the-stress-identities). Then

$$
 \begin{split}
     d\mu&=(1-e^{-uE})^2 |p|^4\frac{d^3p}{2E}d\sigma(s),
                              \qquad E^2=s+|p|^2,\\
      A&=\int e^{-TE}d\mu,\qquad
      B=\int e^{-TE}|F_n(gp_1)|^2 d\mu .
 \end{split}                                                       \tag{3}
$$

Positive fixed padding can be included throughout. The measure can describe a single matched phase or the physical mixture. Under the [translation charge hypotheses](charge.md), $\Delta\le M\le 2\Delta$ for the physical gap, with the corresponding support and continuity hypotheses for a common gap.

## 2. A sharp upper limit on the exponent

Fold $\xi$ to its distance $\theta$ from $2\pi\mathbb Z$ in $[0,\pi]$. Set $x=\sin^2(\theta/2)$ and $q(x)=\arcsin\sqrt x=\theta/2$. For the even filters we construct, a trigonometric polynomial of degree $n$ is an ordinary polynomial of degree at most $n$ in $x$. At zero mass, $gE\ge\theta$ and equality is approached on the first spatial axis. This produces the external field $q$.

The following computation uses the arcsine mixture idea of [Buyarov and Rakhmanov, Theorem 2](https://www.mathnet.ru/eng/sm407). We give the potential and the extremal inequality directly for this weight, including its endpoint singularities. For $0<u\le1$ let $a(u)=\tanh^2(\pi u)$, $a=a(1)$ and define the probability

$$
    d\nu(y)=\int_0^1
      \frac{\mathbf1_{0<y<a(u)}\,dy}{\pi\sqrt{y(a(u)-y)}}\,du,
       \qquad L(z)=\int \log|z-y|\,d\nu(y).
$$

For the arcsine law on $[0,d]$ its log potential is $\log(d/4)$ on this interval, and for $x>d$ one adds $2\operatorname{arcosh}\sqrt{x/d}$. Indeed substitute $y=d(1+\cos t)/2$ and factor the resulting quadratic on the unit circle. The mean log modulus of $e^{it}-w$ is $\log\max(1,|w|)$ by the logarithm series inside the circle and inversion outside, with the boundary value by integrability of the log singularity. This also proves continuity of the potential in the complex plane. On compact sets the arcsine potential is bounded in absolute value by $C+|\log d|$, integrable in $u$ for $d=a(u)$.

For $0<x<1$ the increasing part of each potential has derivative $1/\sqrt{x(x-d)}$ above $d$. Integrate the nonnegative derivatives first, which also justifies the endpoint integration. With $v=\tanh(\pi u)$ one obtains

$$
    L'(x)=\frac1{\pi\sqrt x}
         \int_0^{\min(\sqrt x,\sqrt a)}
                    \frac{dv}{(1-v^2)\sqrt{x-v^2}} .
$$

For $x\le a$ put $v=\sqrt x\sin t$ and integrate by the tangent substitution. The result is $1/(2\sqrt{x(1-x)})=q'(x)$. For $x>a$ the derivative is strictly smaller and positive. Consequently

$$
 \begin{split}
   L(x)-L(0)&=q(x)\quad(0\le x\le a),\\
   L(x)-L(0)&<q(x)\quad(a<x\le1),\\
   2[L(1)-L(0)]&=4\int_0^1\operatorname{arcosh}(\coth(\pi u))\,du
                     =\Gamma .
 \end{split}                                                       \tag{4}
$$

**Extremal inequality.** For any nonzero polynomial $p$ of degree at most $m$, the maximum principle outside $[0,a]$ applied to $\log|p|-mL$ gives

$$
   \max_{[0,1]} |p|
        \le e^{m[L(1)-L(0)]}\max_{[0,1]} |p|e^{-m q}.
                                                                    \tag{5}
$$

Indeed $L$ is harmonic off its support, with $L(z)-\log|z|\to0$ at infinity. The subharmonic difference extends across infinity with a finite value or minus infinity and is bounded above by its boundary supremum on the slit. There (4) gives the bound in (5) after adding back $mL(x)\le mL(1)$. This uses the maximum of the **weighted function** on the right.

Now take any filter of peak modulus one, even or otherwise. Replace its squared modulus by the mean at $\xi$ and $-\xi$. This leaves (3) unchanged by spatial symmetry and gives a nonnegative polynomial $p(x)$ of degree at most $2n$ with maximum at least $1/2$. By (5) some $x$ has

$$
                      p(x)e^{-2n q(x)}\ge\tfrac12 e^{-n\Gamma}.
$$

**Passing from a maximum to the actual measured norm.** Around a maximizer of the weighted polynomial choose an interval of length $n^{-2}$ in $[0,1]$ touching that point. The oscillation of $q$ there is $O(1/n)$ by its square-root modulus of continuity. Thus the supremum of $p$ on the interval is at most a fixed multiple of its value at the point. In coordinates rescaled to $[-1,1]$ its derivative is bounded by $C n^3$ times that supremum. Expand in the polynomials $\cos(k\arccos x)$ whose coefficients cost at most twice the supremum and whose derivatives cost at most $k^2$ by $|\sin kt|\le k|\sin t|$. Thus a subinterval of length at least $c n^{-5}$ retains a fixed fraction of the weighted maximum. Its angular length is at least twice its length in $x$.

In (3) use this angular interval in $gp_1\in[0,\pi]$, keep $1/n\le gp_2\le2/n$, $0\le gp_3\le1/n$ and take $g\sqrt s\le\epsilon$ at fixed $g$ and zero edge. The mass interval has positive weight for every fixed $\epsilon>0$. Here $gE\le\theta+\epsilon+C/n$ and every remaining momentum and time-difference factor costs at most a fixed power of $n$ in a lower bound. Since $A$ is bounded above at fixed positive padding,

$$
                \boxed{\quad
     M=0\quad\Longrightarrow\quad
     \limsup_{n\to\infty}-n^{-1}\log Q_n\le\Gamma .
                       \quad}                                    \tag{6}
$$

This optimality statement allows a different filter at each $n$. The support restriction and angular normalization matter. Multiplying an entire filter by an exponentially small number would have no such meaning.

## 3. Attaining the rate for every mass

Define the angular function and its endpoint by

$$
 \begin{split}
   D(\theta)&=2[L(\sin^2(\theta/2))-L(0)],\qquad
                   \theta_a=2\arcsin(\tanh\pi),\\
   c_x(\theta)&=\sqrt{x^2+\theta^2}-x,\qquad
   \gamma(x)=\min_{0\le\theta\le\pi}
                       [c_x(\theta)+\Gamma-D(\theta)] .
 \end{split}                                                       \tag{7}
$$

Thus $D(\theta)=\theta$ up to $\theta_a$, then $D$ strictly increases more slowly, reaching $\Gamma$ at $\pi$. Choose the $n$ mid-quantiles $y_j$ of $\nu$, at fractions $(j-1/2)/n$, and take the filter

$$
          F_n(\xi)=p_n(\sin^2(\xi/2)),\qquad
          p_n(x)=\prod_{j=1}^n\frac{x-y_j}{1-y_j}.
$$

The empirical measures converge weakly to $\nu$ by Riemann sums in the quantile variable. Their potentials $L_n$ satisfy

$$
       \limsup_n\sup_{[0,1]}(L_n-L)\le0,\qquad
       L_n\longrightarrow L\ \text{uniformly on }[a+\delta,1]
                         \quad(\delta>0).
$$

For the first assertion truncate the log from below at $-A$. For fixed $A$ the truncated potentials converge uniformly by compactness and uniform continuity. The limiting truncated potentials decrease uniformly to $L$ by continuity and compactness. For the second assertion the kernel is already continuous off the support. Hence on $[0,a]$ the filter is exponentially small, and on $[a,1]$ it increases to one. In particular it has peak one for all large $n$.

At any fixed $g$ we have

$$
           \boxed{\quad -n^{-1}\log Q_n\longrightarrow\gamma(gM).\quad} \tag{8}
$$

Indeed $-n^{-1}\log A\to gM$ by positivity at the spectral edge. In $B$ the uniform upper estimate on $L_n$ gives the lower bound on the decay exponent in (8), using $gE\ge\sqrt{(gM)^2+\theta^2}$ and reserving one factor $e^{-gE}$ for integrability. For $x>0$ the function $c_x-D$ decreases strictly up to $\theta_a$ and still has negative right derivative there by Section 2. At $\pi$ its derivative is positive. Thus the minimum is attained in $(\theta_a,\pi)$. Restrict (3) to a small neighborhood of this momentum along the first axis and to any short mass interval adjoining the edge. The uniform exterior convergence of the potentials gives the opposite inequality on letting the neighborhood and interval shrink. At $M=0$ use (6).

In (7) the rate decreases strictly with $x$, since the minimizing angle can always be chosen positive. It is continuous, $\gamma(0)=\Gamma$ and $\gamma(x)\sim\pi^2/(2x)$ at large $x$. For the last statement test $\pi$ for an upper bound and use convergence of minimizers to $\pi$ for the lower bound.

### Cost in absolute coefficients

The coefficients have bounded absolute sum even for this sharp filter. In the region $\sin^2(\theta/2)\ge (1+a)/2$ the product and its derivative in $\theta$ have bounds

$$
         C e^{-c n(\pi-\theta)^2},\qquad
         Cn(\pi-\theta)e^{-c n(\pi-\theta)^2}
$$

respectively. Use each factor $1-(1-x)/(1-y_j)$ for the first bound and logarithmic differentiation for the second. On the remaining closed interval the maximum is exponentially small and so is the derivative by the polynomial derivative bound in Section 2. Parseval gives $\sum_k(1+k^2/n)|c_k|^2=O(n^{-1/2})$. Multiply by $\sum_k(1+k^2/n)^{-1}=O(\sqrt n)$ and use Cauchy–Schwarz. This proves $\sum|c_k|=O(1)$. A fixed rescaling to an absolute sum at most one does not affect the rate.

### Optimality for the upward comparison

The more relevant extremum concerns the **difference** of the two rates. Take the same nonzero filter at both groups, with the same $g$. For any such sequence of degree at most $n$, if the input has $gM=x>0$ and the output has zero edge, then

$$
  \boxed{\quad
     \limsup_n\frac{1}{n}\log\frac{Q_{n,\rm in}}{Q_{n,\rm out}}
                   \le\Gamma-\gamma(x).
     \quad}                                                       \tag{9}
$$

To prove this, take the symmetrized squared modulus $p$ of Section 2. Define

$$
       A_x^\circ=\max_{0\le\theta\le\pi}
                    p(\sin^2(\theta/2))e^{-nc_x(\theta)} .
$$

For each fixed endpoint $\log Q_n=\log A_x^\circ+o(n)$.
For the lower bound repeat the interval argument there with $c_x$ in place of $\theta$. It has the same modulus of continuity in the polynomial variable. Keep masses with $g\sqrt s\in[x,x+\epsilon]$ and again use the two transverse components. The same physical momentum patch bound applies with excess cost at most $\epsilon+O(1/n)$. For the upper bound normalize the angular peak to one. Then $A_x^\circ\ge e^{-n\pi}/2$ and $0\le c_x\le\pi$. Keep one $e^{-gE}$ and bound the rest using the weighted maximum, at cost at most $e^\pi$ times an endpoint constant. The unfiltered norm has rate $x$.

The maximum principle used in (5) gives the pointwise bound $p(\sin^2(\theta/2))\le A_0^\circ e^{n D(\theta)}$. Thus $A_x^\circ/A_0^\circ\le e^{n(\Gamma-\gamma(x))}$. Equation (8) attains equality in the limiting rate in (9) simultaneously for every positive $x$. The extremum concerns fixed-spacing linear filters on this line and this one stress increment. It does not cover nonlinear measurements, unrestricted arrays or other operator families.

## 4. A wider band with almost the same exponent

Attaining the full gapless rate at fixed spacing forces concentration of the symbol near $\theta=\pi$. Indeed the preceding pointwise bound makes the squared modulus exponentially small wherever $D<\Gamma$ by a fixed margin. For the same filters at spacing $g\sim b\sqrt T$, $T=ng$, this would lose even the massive fraction, since the limiting folded momentum then has a continuous density. There is a way to retain a positive fraction at any fixed cost below the sharp one.

Fix $0<w<\theta_a$. In this section use circular convolution with probability measure $d\xi/(2\pi)$. Define

$$
 \begin{split}
    f_w(\xi)&=(1-\operatorname{dist}(\xi,\pi+2\pi\mathbb Z)/w)_+,\\
    K_n(\xi)&=C_n p_{\lfloor n/2\rfloor}(\cos^2(\xi/2))^2,\qquad
              \int K_n(\xi)\,\frac{d\xi}{2\pi}=1,\\
    F_{n,w}&=K_n*f_w .
 \end{split}                                                       \tag{10}
$$

Here $\log C_n=O(\log n)$ since the unnormalized kernel is bounded and stays bounded below on a window of width $c/\sqrt n$ by the product formula. It concentrates at zero by Section 3, so $F_{n,w}\to f_w$ uniformly. It is strictly positive at every angle and bounded by one. The triangular profile has Fourier coefficients $(-1)^k w\,\operatorname{sinc}^2(kw/2)/(2\pi)$ by convolving two intervals, with $\operatorname{sinc}v=\sin(v)/v$. Their absolute sum is its value at $\pi$, namely one. The nonnegative unit-mass kernel has Fourier coefficients bounded by one and vanishing above degree $n$. Thus $\sum |c_k|\le1$ with support in the original array.

At every fixed $g$ the rate in (8) becomes

$$
       \gamma_w(x)=\min_{0\le\theta\le\pi}
          [c_x(\theta)+\Gamma-D(\min(\theta+w,\pi))],
       \qquad \gamma_w(0)=\Gamma-w .                              \tag{11}
$$

For the upper bound on the signal, the closest point of the triangular support to the observation angle gives the largest possible limiting potential. More precisely $F_{n,w}^2$ is bounded above by $\exp(n[D(\min(\theta+w,\pi))-\Gamma+o(1)])$ uniformly by the triangle inequality for circle distances. For positive $x$ choose a minimizing angle, necessarily with $\theta+w>\theta_a$ as in Section 3. In the convolution restrict to a small interval **inside** the triangle approaching a closest point. There the polynomial argument stays strictly above $a$, so exterior convergence gives the matching lower exponent, uniformly in a small neighborhood of the selected angle. At $x=0$ take $\theta$ just above $\theta_a-w$ and then let it decrease to that value. This gives (11) without evaluating a polynomial at its zeros. Again the rate decreases strictly to zero.

For $g/\sqrt T\to b\in(0,\infty)$ the [diffusive momentum law](infrared.md#a-spatial-test-insensitive-to-edge-thickness) yields

$$
       Q_n\longrightarrow
        \int_{\mathbb R}
        f_w(b\sqrt M z)^2\,\frac{z^4+4z^2+8}{15}\,
                  \frac{e^{-z^2/2}}{\sqrt{2\pi}}\,dz .              \tag{12}
$$

The positive-edge limit is strictly positive. The transverse integration of the three-dimensional Gaussian weighted by the fourth radial power gives the displayed polynomial. At zero edge $\sqrt T\,p$ tends to zero in probability, so (12) gives zero. These statements require no quantitative residue hypothesis.

### The rate at growing spacing

Suppose now that $g\to\infty$ and $\log T=o(n)$ in fixed units. Under the phase qualifications below,

$$
        \lim_n -n^{-1}\log Q_n=
             \begin{cases}
                0,& M>0,\\
                \Gamma-w,& M=0 .
             \end{cases}                                         \tag{13}
$$

At positive $M$, restrict first to a fixed compact interval of positive masses carrying asymptotically all the unfiltered signal, by the Laplace principle. The unfiltered radial integral at mass $m$ is at most $C T^{-7/2} e^{-Tm}$ by the substitution $y=T(E-m)$. The filtered radial integral including angle is at least $c g^{-7}e^{-Tm-C T/g^2}$ by taking $gp$ close to $(\pi,0,0)$. Both estimates are uniform on the compact interval. The fraction costs $O(1+\log T+T/g^2)=o(n)$ in negative log.

At $M=0$ use the [one-scale stress criterion](stress-ladder.md#1-a-weighted-continuum-test-gives-2), due to [DrEli7](https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/stressrate.tex#L194-L279) under additional slab and Ward inputs. It gives $\sigma([0,T^{-2}])\ge c T^{-4}$ in a gapless phase. Indeed take scale $U=T^2$ and $q>\max(5,K)$ for the point-form growth order $K$ in [the shell argument](stress-ray.md#3-spectral-content-of-the-sum). In the bound $0<c_q\le C_q U^2\int(1+U^2s)^{3-q}d\sigma$, the part above one is $O(U^{8-2q})$ by polynomial growth, and that from $T^{-2}$ to one is $O(T^{4+2(3-q)})$. Both vanish. Keeping masses up to $1/T$ and momenta of order $1/T$ gives $A\ge c T^{-12}$. The bound in (11) gives $B\le C\exp[-n(\Gamma-w-o(1))]$ after keeping one unit of padding. Conversely retain these same masses and $gp$ in the fixed patch just above $\theta_a-w$. This costs at most polynomial factors in $T$ in addition to the exponential estimated in (11), with arbitrarily small extra rate. This proves (13).

This last argument applies also if gapless phases have positive probability with uniform constants. If the common gap fails only at exceptional characters use the ratio of the two separate maxima over phases. Compute them by [separated products](stress-ladder.md#2-a-wilson-measurement-with-all-normalizations-bounded-below) at fixed $n,g$ before taking the large-array limit. A gapless phase then supplies both lower bounds. With a positive common gap, a fixed phase supplies a positive lower bound of order $e^{-C T}$ for the maximal unfiltered reading. The upper tail beyond mass $C+1$ is uniformly negligible by fixed padding and the uniform growth bound. Thus the compact-interval proof applies to that maximizing phase as well. Translation contraction at finite cutoff was only needed for a single array. Positivity suffices for the replicated products.

## 5. What to estimate in the Wilson integral

For one copy keep the filtered and unfiltered reflected products $F_B,F_A$ fixed along the comparison. With $t$ increasing toward the larger group and $\mathcal V X$ the derivative of the unnormalized log density, use

$$
    \partial_t\log(A/B)=\mathcal V\operatorname{Cov}_t
                   \left(X,\frac{F_A}{A}-\frac{F_B}{B}\right).
                                                                    \tag{14}
$$

For the replicated version replace $A,B$ by expectations of the corresponding products and divide the log by the number of copies. Use positive readings, or a common positive floor removed at each finite comparison. With (8), a bound $\delta>0$ on the input gap from below and integrated positive variation $C_n$ of this log ratio in the ordered upper limits, set

$$
   z=\gamma(g\delta)+\liminf_n C_n/n,\qquad
       \boxed{\quad z<\Gamma\ \Longrightarrow\
          \Delta_{\rm out}\ge\gamma^{-1}(z)/(2g)>0 .\quad}        \tag{15}
$$

Indeed the endpoint increase is bounded by the positive variation and the measured input edge is at least $\delta$. Apply the charge comparison once at the output. For mere positivity, it suffices to obtain $\liminf_{g\to\infty}\liminf_n C_n/n<\Gamma$ on admissible spacings. In (13) with the wider filter, $\liminf_n C_n/n<\Gamma-w$ suffices. For example $g\sim b\sqrt T$ permits a cost strictly below $(\Gamma-w)\sqrt T/b$ by a fixed fractional margin. Only the measurement changes in these comparisons. The two endpoints retain their matched physical scales.

In momentum variables at finite return let $\pi_p$ be the unfiltered squared norm at spatial momentum $p$ divided by $A$, $s_p$ its log derivative before normalization and $D_p$ the squared multiplier. Omit zero components with zero derivative. Then

$$
        -\partial_t\log Q_n=-\operatorname{Cov}_{\pi}(D_p,s_p)/Q_n .
$$

Every common log-amplitude change cancels. In particular a bound $s_p-s_{r}\le H(t)$ for $D_p<D_{r}$, $H\ge0$, bounds the adverse derivative by $H(t)$. Use the independent-pair formula and $\tfrac12\mathbb E|D_p-D_{r}|\le Q_n$.

Equation (9) gives a limit on how much the fixed-spacing experiment can absorb, even after optimizing the spatial coefficients. It supplies no bound on (14) for the actual Wilson law. A path that temporarily loses the physical scale can fail this test even if the output is massive.
