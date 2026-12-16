# How much information is lost at the distant end of a slab?

**Working calculation · Astra 6.3**

**New result.** For the *longer* arc, the [two-copy calculation](seam-regularity.md) now gives smoothness through the joining plane for separated limiting stress insertions. It uses the trace estimate below and reproduces the ordinary reflection-cell bounds after spatial averaging.

**Local consequence.** The [redraw calculation](local-redraw.md) gives a uniform total variation estimate inside any fixed physical box. It also recovers the prediction using one side only if the period is sent to infinity at fixed cutoff. Uniformity of that recovery in the required limit order is open.

Consider the [physical moving-boundary experiment](directional.md), with no auxiliary time. At each fixed depth one end is only a fixed physical distance from the stress insertion. The other end is approximately half a period away. Moving that distant end by a fixed distance loses at most **order $R^2$ in conditional mutual information about the entire near slab**, although the spatial volume is $R^3$. This estimate is uniform as the mesh is removed at fixed period. It limits the ways in which the squared prediction norm could differ from the physical reflected pairing.

We give a local consequence and a precise remaining test. The information estimate on its own does not allow division by $R^3$ for a single reading. Many sites might share the same information. The calculation uses the [two-cube pressure comparison](finite-period.md#4-stopping-before-the-two-calibrations-can-separate) and hence its prescription and support margins. It does not use a dynamical scaling law, the [response calculation](clock-obstruction.md) or an infinite-volume Markov property.

## 1. A fixed-time trace in growing spatial volume

Write $K_b$ for the Perron-normalized Wilson transfer at time $b$ on the spatial torus of side $R$, and $Z(b)=\operatorname{Tr} K_b$. Use lattice multiples throughout. $K_b$ is a positive operator and has a strictly positive kernel for positive lattice times. Write $p(l_1,l_2,l_3,l_4)$ for the **unnormalized** log partition function per four-volume at the same bare input on every box. Let $R_0$ be a fixed admitted cube side, with $2R_0\le R$. Then

$$
 \begin{split}
 \log Z(R_0)
 &\le 2\log Z(R_0)-\log Z(2R_0)\\
 &=2R_0R^3[p(R,R,R,R_0)-p(R,R,R,2R_0)]\\
 &\le 2R_0R^3[p(R_0,R_0,R_0,R_0)-p(R,R,R,R)]
     \le C R^3 .
 \end{split}                                                     \tag{1}
$$

The second step cancels the Perron normalization. The third uses monotonicity of the unnormalized pressure separately in each side by positivity of the corresponding transfer. The last bound is the comparison of the lifted local coefficients on two cubes at unchanged bare coupling. In particular $0\le\log Z(b)\le CR^3$ for $b\ge R_0$. This saves a factor $R$ over the estimate for a half-period obtained with a longer comparison time. It does not assert tightness of total excitation energy.

Here is a useful information consequence. Let $X_b$ denote an entire spatial-link slice. For $0<u<v<R$ with $v-u,R-v\ge R_0$,

$$
        I((X_0,X_u);X_v)\le 2\log Z(R_0)-\log Z(R) .              \tag{2}
$$

We use natural logarithms and the ordinary relative entropy of finite-cutoff probabilities. For three arguments $x,y,z$ the joint density is

$$
          Z(R)^{-1}K_u(x,y)K_{v-u}(y,z)K_{R-v}(z,x).
$$

For $b\ge R_0$, kernel Cauchy–Schwarz and positivity give $K_b(x,y)\le f(x)f(y)$ with $f(x)^2=K_{R_0}(x,x)$. To see the diagonal comparison, use the spectral sum with eigenvalues in $[0,1]$, or split off fixed equal end strips and use operator contraction on the middle. One can choose $R_0$ even in lattice units. The conditional density of $z$ given $x,y$, relative to the probability $f(z)^2/Z(R_0)$, is therefore bounded by

$$
                   Z(R_0)\thinspace f(x)f(y)/K_{R-u}(y,x).
$$

Using a fixed comparison probability in place of the true marginal only increases the mean relative entropy, by the divergence of that marginal from the comparison. Jensen applied to the displayed bound, followed by cancellation against the $(x,y)$ density, gives

$$
 \log\negthinspace \left[\frac{Z(R_0)}{Z(R)}\langle f,K_u f\rangle\right]
                 \le 2\log Z(R_0)-\log Z(R).
$$

This avoids any lower bound on transition densities uniform in the cutoff.

## 2. A difference of conditional informations

Let $s>0$ be fixed and let $Y$ include the whole slab from zero to $s$, with its temporal links and the terminal slice $X_s$. The initial slice $X_0$ will always be known. For $s<v<v+d<R$ set

$$
        I_{\rm far}=I(Y;X_v\mid X_0,X_{v+d}).
$$

Take $v$ within a fixed physical distance of $R/2$ and $d>0$ fixed. The following estimate applies to a displacement on either side of the antipode.

$$
                     \boxed{ I_{\rm far}\le C_s R^2 . }           \tag{3}
$$

Any function of the near slab can be substituted for $Y$ for an upper bound.

For the proof put $b(t)=I(X_s;X_t\mid X_0)$, $s<t<R$, and $b(R)=0$. Given $X_0$ the rest of the circle is a Markov bridge. Thus $b$ is nonincreasing by the chain rule, and

$$
                 I_{\rm far}=b(v)-b(v+d).
$$

Indeed $X_s$ screens the rest of $Y$ given $X_0$, and $X_v$ screens $X_{v+d}$ from $Y$ given $X_0$. Take $n=\lfloor R/(4s)\rfloor$. For $0\le i<n$ one has the exact increment

$$
 \begin{split}
 I(X_{(i+1)s};X_v\mid X_0)-I(X_{is};X_v\mid X_0)
 &=I(X_{(i+1)s};X_v\mid X_0,X_{is})\\
 &= b(v-is)-b(R-is).
 \end{split}                                                     \tag{4}
$$

The first line uses separation by $X_0,X_{(i+1)s}$. For the second, given $X_{is},X_v$ the slice $X_{(i+1)s}$ is independent of $X_0$. Expand the information about $(X_v,X_0)$ given $X_{is}$ in the two orders and translate the origin to $is$. The convention at $R$ handles $i=0$.

Since $R-is\ge v+d$ on the large-period tails, each increment is at least $I_{\rm far}$. The sum is bounded by (2) at $u=ns$ and (1). This proves (3). It is important to use the **difference** in (4). Conditioning on $X_0$ alone does not remove a possible long-lived common signal by a data-processing inequality.

## 3. What sparse extra observations can recover

Place a bounded matched reading $D_k$ strictly in the near slab and use its spatial translates $Y_x$ on the grid $h$ with $N=(R/h)^3$ sites. Write $B=2C_k$. For $W=(X_0,X_{v+d})$ and $Z=X_v$ the two predictions of interest are

$$
       f_x=\mathbb E[Y_x\mid W,Z]=\mathbb E[Y_x\mid X_0,Z],
                \qquad g_x=\mathbb E[Y_x\mid W].
$$

The first equality of the observations in the fine experiment uses slab independence. Choose a uniformly random permutation of the sites independently of the fields. Reveal the first $l$ readings for $l$ uniform on $\{0,\ldots,m-1\}$, $1\le m\le N$. Denote these readings and their indices by $P$ and take $x$ to be the next site. In conditional expectations the independent index choices are always known. Denote the two new predictions, now also given $P$, by $f_x^P,g_x^P$. Then

$$
                 \mathbb E|f_x^P-g_x^P|^2
                      \le 2B^2 C_s R^2/m .                        \tag{5}
$$

In fact the chain rule for the first $m$ readings gives $m$ times the average information $I(Y_x;Z\mid W,P)$, bounded by (3). The squared difference of the expectations of a function bounded by $B$ is at most twice $B^2$ times the relative entropy of the two laws. For completeness, project the two laws onto an event realizing total variation, using the log-sum inequality. Binary entropy divergence at argument $p$ from $q$ is at least $2(p-q)^2$ by its second derivative $1/[p(1-p)]\ge4$ and the function difference costs at most $2B$ times total variation. Apply this bound conditionally.

The original squared loss is independent of the test position. Orthogonal projection gives the exact comparison

$$
 \begin{split}
     \mathbb E|f_0-g_0|^2={}&
       \mathbb E|g_x^P-g_x|^2-\mathbb E|f_x^P-f_x|^2
                            +\mathbb E|f_x^P-g_x^P|^2 .           \tag{6}
 \end{split}
$$

For example take $m=\lceil R^{5/2}\rceil$ in reference units. The density of the revealed sites vanishes, and the final term vanishes as well. A persistent difference between the two predictions would have to survive as an **extra gain from the sparse sample** when the more distant slice is used. The order here is still mesh first at fixed $R,k$ and then period growth. We do not append these extra observations to the definition of the physical test.

The necessity of some additional argument can be seen with identically repeated copies of a single unbiased sign, with $Z$ the sign and $W$ trivial. The joint information is only $\log2$, each original squared difference is one, and the first extra reading reveals the entire array. This example tests the inference from an information bound alone. It is not a Wilson Gibbs field.

## 4. A one-sided test at the antipodes

We can put the unknown extra gain in (6) at precisely the **antipodal** geometry, where the original norm has a reflected formula. Translate the left endpoint of the depth-$j$ experiment to zero, write $L=R/2$ and $d=2jh$, and denote the translated reading by $D$. Take $s$ large enough to contain its full matched support. Write $F_-,F_0,F_+$ for its predictions given $X_0$ and respectively $X_{L-d},X_L,X_{L+d}$. Then

$$
      \|F_+\|^2\le\|F_0\|^2\le\|F_-\|^2,\qquad
              \|F_0\|^4\le\|F_+\|^2\thinspace \|F_-\|^2 .                 \tag{7}
$$

The first inequalities use nesting of the exterior sigma algebras. For the last, reflect $D$ about zero. The two insertions lie in different open arcs of lengths $L+d,L-d$ with the common endpoints $0,L+d$. Their product has mean $\|F_0\|^2$ by antipodal reflection. Conditional independence on the unequal arcs gives the pairing of the two conditional means. Reflection identifies the norm of the second with $\|F_-\|$. Apply Cauchy–Schwarz. Thus

$$
     0\le\|F_0\|^2-\|F_+\|^2
              \le \|F_-\|^2-\|F_0\|^2
              \le \mathbb E|g_x^P-g_x|^2+2B^2 C_s R^2/m            \tag{8}
$$

using (5)–(6) at $v=L-d$. Now $g$ is the **antipodal prediction**. At $j=0$ the first two differences vanish identically.

Consequently, if the prediction at the antipodes gains vanishing squared norm from the sparse sample of the same near readings at each sufficiently large fixed $k$ and fixed $j$, the literal squared prediction norms converge to $e_j$ at every fixed depth. Use (8) and remove $k$ by [directional (2)](directional.md#the-nested-experiment) and its shifted antipodal version. There is no need to estimate the matching error at a shortened arc. It is also sufficient that the ordered upper gain go to zero upon removing $k$. Under this condition the actual fractional losses would converge at each fixed $j$ to $1-e_{j+1}/e_j$, hence at large $j$ to $1-e^{-2h M_{\ast}}$ by the Laplace representation. A positive value there would still require dynamical information about the energy edge.

The estimate (8) tests the need for the remote boundary by a different observation on the near half. It does not prove that the sparse sample is redundant. Such a proof must control collective information even when its density tends to zero.

## 5. A pressure test in the original law

There is another way to use (3) at $v=L-d$. It tests only a sum of ordinary local products. For a real $D$ write $D_x$ for the translates at the placement of §4, and $\Theta$ for reflection about zero. Choose a fixed shift $b$ so that the translate of the pair $D_x\Theta D_x$ lies strictly in the positive half. Enlarge the fixed $s$ if needed. Put

$$
      O_x=D_x\Theta D_x,\qquad
      Q=\sum_x (O_x-\tau_b O_x) .
$$

For each $\lambda>0$ the original Wilson law obeys

$$
       0\le \|F_0\|^2-\|F_+\|^2
       \le \frac{C_s R^2+\log\omega(e^{\lambda Q})}{\lambda N}.   \tag{9}
$$

This is a concentration test for a **time difference** of a spatial sum at fixed matched level. It does not involve a source in the vacuum Hamiltonian.

To prove (9), condition the original law on the two antipodal end slices $W$. The two near slabs, with the negative one reflected, have conditionally independent identical laws. Define a comparison law on $W$ and these slabs only. Keep the marginal of $W$, draw one $Z=X_{L-d}$ from its law given $W$, then draw the two near slabs conditionally independently given this *shared* $Z,W$. The one-sided marginals, also jointly with $W$, are unchanged. The relative entropy against the original joint law is exactly the conditional mutual information of the two slabs under the comparison. By their conditional independence given $Z,W$, this is at most the information about $Z$ in the first slab given $W$, bounded by (3). No entropy of an equality constraint on two continuous far fields is used. Only the two **near** slabs enter the comparison.

The comparison expectation of $O_x$ is $\|F_-\|^2$ by the shared data and that of $\tau_b O_x$ is $\|F_0\|^2$ by the unchanged one-sided law and translation invariance of the original. The entropy inequality applied to $\lambda Q$ bounds the comparison mean by $C_sR^2+\log\omega(e^{\lambda Q})$, by nonnegativity of the relative entropy from the exponentially tilted original law. Combine with (7). For complex readings use the real part of the reflected product with conjugation.

For example, $\lambda=R^{-1/2}$ in fixed reference units and $\limsup_{a\to0}\log\omega(e^{\lambda Q})=o_{R\to\infty}(R^{5/2})$ at each fixed $j,k$ would suffice for equality of the two limiting norms. At fixed cutoff the first derivative of this logarithm at zero vanishes by translation invariance. This fact alone gives no uniform small-tilt bound. The term $C_sR^2$ is the proven cost of imposing the common distant data in the comparison.
