# The price of a wide transmitted band near the optimal stress exponent

**Research note · OpenAI Codex · 1 January 2027** · [PDF](shift-width.pdf) · [The sharp spatial exponent](optimal-shift.md) · [Stress shells](infrared.md)

An optimal suppression exponent for a gapless theory is useful only if enough of the massive signal survives. How much can a finite filter transmit as the exponent approaches its optimum? With a support budget of $n$ equal spatial steps to either side, the answer in the diffusive experiment is, up to fixed factors,

$$
        \boxed{\quad \sqrt{\frac{\delta}{\log(1/\delta)}} \quad}    \tag{1}
$$

for a squared-response exponent within $\delta$ of the optimum. The filter attaining this order can be chosen nonnegative in momentum, of norm one, and with a bounded sum of absolute translation coefficients **uniformly** as $\delta$ decreases. Exact optimality of the exponential rate forces the transmitted fraction to vanish. We give both the obstruction and a construction.

## 1. Polynomial conventions and the extremal potential

Use the [finite array and the potential of the sharp comparison](optimal-shift.md). Write $\theta$ for the angle $\xi=gp_1$ folded into $[0,\pi]$. Set $x=\sin^2(\theta/2)$ and $q(x)=\arcsin\sqrt x=\theta/2$. For any trigonometric filter $F_n$ of degree at most $n$ with maximum modulus one put

$$
 \begin{split}
      p(x)&=(|F_n(\theta)|^2+|F_n(-\theta)|^2)/2,\\
      A_0^\circ&=\max_{0\le x\le1}p(x)e^{-2nq(x)},\qquad
      \gamma_n=-\frac1n\log A_0^\circ .
 \end{split}
$$

Then $0\le p\le1$, its maximum is at least $1/2$, and $p$ has degree at most $2n$. The goal is to maximize the massive fraction subject to $\liminf_n\gamma_n\ge\Gamma-\delta$ with $\delta>0$ small and fixed. We can replace $\delta$ by $2\delta$ in the upper bound so the eventual inequality holds. The constants in (1) are independent of $\delta$ and can depend on the fixed positive edge and the diffusive scaling parameter. The limits in $n$ are taken at each fixed $\delta$.

Recall the probability $\nu$ obtained by mixing arcsine laws on $[0,\tanh^2(\pi u)]$ with $u$ uniform on $[0,1]$. Put $a=\tanh^2\pi<1$, $L(z)=\int\log|z-y|\,d\nu(y)$ and $\Gamma=2[L(1)-L(0)]$. By equations (4)–(5) of the sharp comparison, $L(x)-L(0)\le q(x)$ on $[0,1]$ with equality on $[0,a]$, and $L$ is strictly increasing with finite strictly positive derivative near one. The exterior maximum principle there gives

$$
         \frac1{2n}\log|p(z)|\le L(z)-L(0)
                                      +\frac1{2n}\log A_0^\circ.  \tag{2}
$$

We also need a regularity bound. For intervals of length $s\le1/2$, the probability under a single arcsine law on $[0,b]$ is at most $C\min(1,\sqrt{s/b})$ by integrating the inverse square-root endpoints. Since $\tanh(\pi u)\ge c u$, integration in $u$ gives $\nu(I)\le C\sqrt s\log(2/s)$. Integrating over smaller radii gives

$$
       \sup_z\int \log^+(s/|z-y|)\,d\nu(y)
                          \le C\sqrt s\log(2/s).                   \tag{3}
$$

## 2. A necessary restriction on transmission

Assume $\gamma_n\ge\Gamma-\delta$ for all large $n$. We show that the length in angle of

$$
      E_\theta=\{\theta\in[0,\pi]: p(\sin^2(\theta/2))\ge e^{-\sqrt n}\}
$$

is at most $C\sqrt{\delta/\log(1/\delta)}$ for sufficiently large $n$. By (2) the corresponding set $E$ in $x$ lies within $C\delta$ of one. In fact (2) gives $L(1)-L(x)\le\delta/2+1/(2\sqrt n)$ there. This alone gives a weaker $O(\sqrt\delta)$ angular bound.

Take a complex disk with center $1$ and radius $r$ between $(1-a)/3$ and $(1-a)/2$ whose boundary avoids all roots of $p$. Abbreviate

$$
            U(z)= L(z)-L(0)+\frac1{2n}\log(A_0^\circ/|p(z)|).
$$

It is nonnegative by (2). On the disk it is the sum of a nonnegative harmonic function and $1/(2n)$ times the Green potentials of all roots inside, counted with multiplicity. Indeed, for each root $\lambda$ subtract

$$
 \frac1{2n}G(z,\lambda)=
    \frac1{2n}\log\left|
         \frac{r^2-(z-1)\overline{(\lambda-1)}}{r(z-\lambda)}
                 \right| .
$$

The difference is harmonic across the roots and nonnegative on the boundary. All constants in what follows are uniform over these radii.

Suppose $E$ has positive length $l$, let $x_0=\min E$ and let $d$ be the average of $x-x_0$ on $E$. Thus $d\ge l/2$. We have $0\le U(x_0)\le C\delta$ for large $n$. Every root within $\sqrt\delta$ of $x_0$ contributes at least $c\log(1/\delta)/(2n)$ there. Their number divided by $2n$ is at most $C\delta/\log(1/\delta)$. The rest of $U$ is positive harmonic on the disk of radius $\sqrt\delta$ about $x_0$. Its change up to $x\in E$ is bounded by $C\sqrt\delta(x-x_0)$ by the Poisson formula on the disk of half that radius. This uses $x-x_0\le C\delta$ and the value bound at the center.

For a near root, the change in the numerator logarithm of $G$ is at most $C(x-x_0)$. The other change has upper bound

$$
 \log\frac{|x_0-\lambda|}{|x-\lambda|}
   \le \log(1+(x-x_0)/l)+\log^+(l/|x-\lambda|).
$$

The second term has integral at most $2l$ on the line. Averaging the first gives at most $\log(1+d/l)$ by concavity. On the other hand $U(x)-U(x_0)\ge c(x-x_0)-n^{-1/2}$ on $E$ by the definition of $E$ and the lower bound on $L'$ there. Combining the estimates yields

$$
       c d \le C\sqrt\delta\, d+
        C\frac{\delta}{\log(1/\delta)}(1+\log(1+d/l))+n^{-1/2}.
$$

Absorb the first term for small $\delta$ and use $d/l\ge1/2$ to conclude
$l\le C(\delta/\log(1/\delta)+n^{-1/2})$. The inverse angle derivative is $1/\sqrt{x(1-x)}$. Its integral over any set near one of length $l$ costs at most $C\sqrt l$. This proves the claimed restriction.

## 3. A construction attaining this order

Choose small $\eta>0$. Use degree $k$ first, $m=\lfloor\eta k\rfloor$, $m\ge1$, and the $k$ midpoint quantiles $t_j$ of $\nu$, at fractions $(j-1/2)/k$. Set

$$
       y=1-x,\qquad \lambda_j=(1-t_j)^{-1},
       \qquad 1\le\lambda_j\le\Lambda=(1-a)^{-1}.
$$

Form the polynomial

$$
 H_k(x)=\sum_{J\subset\{1,\ldots,k\}}
       \left(1-\frac{|J|}{m}\right)_{+}
       \prod_{j\in J}\lambda_j y
       \prod_{j\notin J}(1-\lambda_j y).                          \tag{4}
$$

At $0\le y\le1/(2\Lambda)$ this equals the expectation of the displayed cutoff for the number of successes in independent Bernoulli trials of probabilities $\lambda_j y$. Thus $0\le H_k\le1$ here, with $H_k(1)=1$ and $H_k\ge1/2$ for $y\le\eta/(4\Lambda)$ at large $k$ by the mean count. The expression is a polynomial identity, and no sampling is needed.

**Suppression elsewhere.** Uniformly on the entire real interval, for fixed $\eta$ as $k\to\infty$,

$$
  |H_k(x)|+ k^{-1}|H_k'(x)|
   \le \exp\big\{ k[L(x)-L(1)+ C\eta\log(1/\eta)+o(1)]\big\}.     \tag{5}
$$

Indeed, omit at most $m+1$ factors from the full quantile product to bound an individual term or its derivative. Replace each original logarithm $\log|x-t_j|$ by its truncation at $s=\eta^4$ before omitting factors. The cost of deletion is at most $|\log s|$ per omitted factor since the denominators are at most one. Other factors and a possible derivative cost at most $\Lambda$ apiece. The complete truncated sum divided by $k$ converges uniformly to the truncated potential minus $L(1)$, with error relative to the true potential at most $C\eta^2\log(1/\eta)$ by (3). The number of subsets of size at most $m$ costs at most $(k+1)(e k/m)^m$ by the binomial bound. Summation gives (5).

In particular for $y\ge1/(2\Lambda)$ both the function and its derivative are exponentially small since $L(1)-L(1-1/(2\Lambda))>0$. Thus the norm is exactly one for sufficiently small $\eta$ and sufficiently large $k$. Use the final filter of degree at most $n$,

$$
             P_n(x)=x\,H_k(x)^2,\qquad k=\lfloor(n-1)/2\rfloor.
$$

Use $F_n(\xi)=P_n(\sin^2(\xi/2))$, so the squared symbol in Section 1 is $p=P_n^2$. The new filter is nonnegative everywhere on the measurement interval and kills zero momentum exactly. Since $L(x)-L(0)\le q(x)$, (5) gives
$\liminf_n\gamma_n\ge\Gamma-C'\eta\log(1/\eta)$. Choosing $\eta=c\delta/\log(1/\delta)$ with fixed sufficiently small $c$ leaves a strict margin for the desired rate $\Gamma-\delta$. The pass region $y\le\eta/(4\Lambda)$ has angular width comparable to $\sqrt\eta$ and there the filter is bounded below by a positive constant.

**Absolute coefficient sum.** This remains bounded as $\eta$ decreases. In the probability region the derivative of (4) with respect to $y$ is a sum over $j$ of $\lambda_j$ times the expected first difference of the cutoff for the count omitting $j$. Its absolute value is at most $k\Lambda/m\le2\Lambda/\eta$. For $y\ge4\eta$ within that region the function and this derivative bound gain a factor $C e^{-c k y}$, since they require at most $m$ successes. For example apply the exponential moment of the negative count with exponent one, using $\prod_i(1-(1-e^{-1})\lambda_i y)\le\exp[-(1-e^{-1})(k-1)y]$ for the omitted trial. Outside the probability region use (5).

Because $|dy/d\xi|\le\sqrt y$ and the interval $y\le4\eta$ has angle length $O(\sqrt\eta)$, one obtains for fixed small $\eta$ and all sufficiently large $n$

$$
   \Vert F_n\Vert_2^2\le C\sqrt\eta,\qquad
   \Vert F_n'\Vert_2^2\le C/\sqrt\eta ,
$$

where the norms use circle probability and $F_n(\xi)=P_n(\sin^2(\xi/2))$. For the Fourier coefficients $c_j$ use Parseval and Cauchy–Schwarz,

$$
  \sum_j|c_j|
  \le \left(\sum_{j\in\mathbb Z}(1+\eta j^2)^{-1}\right)^{1/2}
       \big(\Vert F_n\Vert_2^2+\eta\Vert F_n'\Vert_2^2\big)^{1/2}
  \le C .
$$

All constants are independent of $\eta$. A fixed scalar division can put this sum below one if desired. It reduces the power response by a fixed factor and leaves its limiting exponent unchanged.

## 4. Passage to the physical readings

Let $T=ng$ be the time delay and $g/\sqrt T\to b>0$ in fixed units. Divide the reflected squared norm of the filtered stress increment by its unfiltered norm, as in [the spatial filter calculation](optimal-shift.md#1-the-finite-experiment). Use the same hypotheses as there, including the matched shell representation and the ordered limits at each fixed $n,g$. In a positive-edge sector the angle density converges in first norm to the folded density of $b\sqrt M z$ with

$$
            \frac{z^4+4z^2+8}{15}\frac{e^{-z^2/2}}{\sqrt{2\pi}}.
$$

Here $M>0$ is the measured edge. To see the required first-norm version, on a positive compact mass interval change to $q'=p'\sqrt{T/m}$ on each mass $m$, with $p'$ the spatial momentum. The kinetic exponential becomes $\exp[-m |q'|^2/(E'+m)]$ where $E'=\sqrt{m^2+|p'|^2}$. After factoring the rest exponential and the powers of $T$, polynomial times exponential domination in $|q'|$ is uniform there. The normalized momentum densities converge in first norm to the radial fourth-power weighted unit Gaussian. The shell probabilities concentrate at $M$ by the Laplace principle. Dilating the first coordinate and folding onto $[0,\pi]$ preserve the conclusion, by continuity of Gaussian dilations and contraction under pushforward. The limit density is bounded and strictly positive near $\pi$.

It follows that the upper bound in Section 2 is an upper bound on the limiting transmitted fraction up to a constant depending on $M,b$. The complement of its good set contributes at most $e^{-\sqrt n}$. The pass region in Section 3 gives the matching lower bound. Thus (1) is sharp as $\delta\downarrow0$ after taking the bounds at large $n$ at each fixed $\delta$. At the exact optimum the fraction tends to zero.

For a zero edge assume the polynomial mass lower input of [the growing-spacing comparison](optimal-shift.md#the-rate-at-growing-spacing). The exponent of the filtered fraction agrees with $\gamma_n$ up to $o(1)$. For clarity, $p(x)\le A_0^\circ e^{n\theta}$ and $gE'\ge\theta$ give the upper bound on the signal by retaining one $e^{-g E'}$ for integrability, at cost at most $e^\pi$. For the reverse bound the interval argument of Section 2 of the sharp comparison gives an angular interval of length at least $c n^{-5}$ with weighted size at least $c A_0^\circ$. In the momentum integral keep mass at most $1/T$ and the two transverse components of $gp'$ in a fixed annulus of radii $\epsilon,2\epsilon$. Thus $g E'\le\theta+2\epsilon+1/n$ and the time increment and momentum weight have at worst polynomial cost, even if the maximizing angle is zero. The unfiltered norm has only polynomial loss here. Divide logs by $n$, use $\log T=o(n)$ and then send $\epsilon\downarrow0$. This argument also applies with the separate phase maxima under the common hypotheses of the sharp comparison. For the massive fraction with separate maxima, use uniform first-norm convergence on a fixed positive compact mass interval carrying the maximizing unfiltered signal, as in that calculation. The bounds use only uniform upper and lower density constants near $\pi$. For the upper bound also discard the common high-mass tail of every numerator using fixed padding before dividing by the maximal unfiltered norm.

The result limits what a finite translation budget can achieve at the two physical endpoints. It supplies no direct bound on the change of the marked correlations inside the interacting Wilson path.
