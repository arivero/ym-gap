# A positive rate for all the unresolved fine observations

**Working derivation · Astra 6.3**

Condition on **one fixed physical field** $X=U_m$. We prove an exponential bound on the remaining dependence of any bounded nonlinear observation in a region on *arbitrary data throughout the distant exterior*. It applies to the actual high fields of the prescribed history, uniformly in the cutoff and in the period. The size of the nearer test region enters explicitly. This is complementary to [the literal stress calculation](fixed-stress.md), which treats an unbounded insertion using its source representation.

## 1. Statement

Use the high-level hypotheses of [posterior screening](posterior-screening.md) and write

$$
      D_i=\lceil\widehat\beta_i^{32}\rceil,\qquad
      \lambda_i=a_{i-1}D_i,\qquad \lambda=\lambda_{m+1}.
$$

These are physical lengths, with $\lambda\to0$ as the fixed level $m$ is chosen increasingly fine. Take $m$ sufficiently high that $\lambda_{i+1}/\lambda_i\le1/2$ at all $i>m$. This follows from $L_i\ge3$ and the adjacent reference-coupling ratios. The observation kernels are the original, positive ones.

Suppose $F$ is a bounded gauge-invariant function of the fine links in a set $S$, and $G$ is any such function outside its radius $r$ neighborhood in physical distance. Let $N$ be the number of cubes of side $\lambda$ needed to cover $S$. Use the actual torus distances. Then

$$
 \boxed{\quad
     \mathbb E|\operatorname{Cov}(F,G\mid X)|
              \le C(1+N)^C e^{-c r/\lambda}\|F\|_\infty\|G\|_\infty .
       \quad}                                                     \tag{1}
$$

In addition, with $X_A$ the observed stop links in a region $A$ and $S_u$ the radius $u$ neighborhood,

$$
 \begin{split}
 \|\mathbb E[F\mid X]-\mathbb E[F\mid X_{S_{r/3}}]\|_2
                    &\le C(1+N)^C e^{-c r/\lambda}\|F\|_\infty,\\
 \|\mathbb E[G\mid X]-\mathbb E[G\mid X_{S_{2r/3}^c}]\|_2
                    &\le C(1+N)^C e^{-c r/\lambda}\|G\|_\infty .
 \end{split}                                                     \tag{2}
$$

Take the separation larger than $C_0\lambda$ and the period large enough to fit the tiles. Bounded distances are covered by increasing $C$. The additive and multiplicative constants are independent of $n,R$ on these tails. No cardinality of fine links and **no size of the exterior** occurs. An outer test may thus depend nonlinearly on a number of links diverging with the volume even at fixed cutoff.

## 2. Paying for the support just once at each step

Normalize both suprema to one. Write $f_i=\mathbb E[F\mid U_i]$, $g_i=\mathbb E[G\mid U_i]$, with $f_n=F,g_n=G$. They are gauge invariant by equivariance, taking versions averaged over the site gauges when necessary. Use the same physical set locations on every grid, rounding out for inclusions. For $i=m+1,\ldots,n$ assign a physical margin

$$
               v_i=\frac r{100}(3/4)^{i-m-1}.
$$

Then $\sum v_i\le r/25$ and

$$
         v_i/\lambda_i\ge(r/(100\lambda))(3/2)^{i-m-1}.           \tag{3}
$$

We take $r/\lambda$ large enough for the one-step margins. Projecting one edge or its endpoints to a coarser tile costs at most a fixed multiple of $a_{i-1}$, included in $v_i$.

Inductively use approximants $\tilde f_i,\tilde g_i$ with suprema at most one. Initially take the actual two functions. If the support of $\tilde f_i$ lies in $S_{\rho_i}$ and $\tilde g_i$ outside $S_{r-\rho_i}$, start with $\rho_n=0$ and take $\rho_{i-1}=\rho_i+4v_i$. The total increase stays below $r/3$. For the inner function use [posterior (2)](posterior-screening.md#1-statement) with observations on its projected support enlarged by $v_i$ in physical distance. For the other use [posterior (8)](posterior-screening.md#7-localizing-an-exterior-observation). Take its central set to be $S_{r-\rho_i-3v_i}$ rounded at the step and the hole margin $v_i$. The outer support has at least $2v_i$ clearance including the rounding. Use the two indicated local conditional means for the next approximants. In both operations the number of relevant tiles is at most

$$
                     C N(1+(r+\lambda)/\lambda_i)^4 .
$$

Indeed the whole inner support or hole lies in the union of the initial $N$ cubes enlarged by a fixed multiple of $r+\lambda$. The outside volume is not used. Transforms under the old gauge group descend to independent rotations at the new roots. Conditioning on any fixed set of output links therefore allows gauge-invariant versions of both approximants.

By contraction and the Markov property, the sum of the two approximation errors in norm increases by at most

$$
               e_i=C(1+N)^C(1+(r+\lambda)/\lambda_i)^C
                                          e^{-c v_i/\lambda_i}.
$$

This uses the incoming error with coefficient **one**. At the final level use optimality of the conditional expectations in (2). The bound on their errors follows from

$$
                   \sum_{i>m}(i-m)e_i
                                \le C'(1+N)^{C'}e^{-c' r/\lambda}. \tag{4}
$$

To verify this, let $q=i-m-1$. The ratio $(r+\lambda)/\lambda_i$ is at most $C(4/3)^q v_i/\lambda_i$. Absorb its fixed powers and $1+q$ with part of the exponential by (3), then sum its remaining geometric-scale tail. The constants stay uniform even if a single step has a very large blocking factor.

## 3. Conditional covariance

Conditioning one level farther down the chain gives the covariance of the two conditional means plus the conditional average of the earlier covariance. In particular

$$
   \mathbb E|\operatorname{Cov}(F,G\mid U_m)|
         \le\sum_{i=m+1}^n
                    \mathbb E|\operatorname{Cov}(f_i,g_i\mid U_{i-1})| .
$$

Here the initial conditional covariance at $n$ is zero. At level $i$ replace the means by the two approximants at cost at most $2\sum_{p>i}e_p$, by the unit supremum bounds and conditional contraction. The supports of the two approximants still have at least $r/3$ separation. [Posterior (1)](posterior-screening.md#1-statement) with all $U_{i-1}$ observed bounds their contribution by $C e_i$, increasing that envelope if necessary. Summing and applying (4) proves (1).

## 4. Bounded boundary predictors

One can take $F$ to be an actual matched conditional mean $G_{k,j}$ given two time slices, regardless of its dependence on the spatial links within those slices. Then $\|F\|_\infty\le2C_k$ and $N\le C(1+R/\lambda)^3$. At fixed $R,k$ the rate in (1) beats this power as $m$ grows. For a test with a fixed physical support the bound is already uniform as $R$ grows. The two uses distinguish a whole slice from a local reading.

There is an immediate physical consequence at the level of arbitrary local observables. At any one stop, replace the two expectations in the remaining covariance by the localized versions (2). The errors in this replacement and the discarded term in (1) both have a positive rate of order $1/\lambda$. Thus any exponential bound on the covariance of the localized means on $X$ with polynomial support prefactors transfers to these original nonlinear observations at a common positive rate. This uses the genuine marginal probability of $X$. It does not impose a local Wilson action on that marginal. The [fixed stress result](fixed-stress.md) gives the more specific one-observable target and a faster rate using the marked source.

## 5. Total variation for the two regions

We give the stronger distributional conclusion, so the estimate can be used after further nonlinear observations. Write $U,V$ for all original fine links in the two regions of §1, and use total variation in $[0,1]$. Then

$$
 \boxed{\quad
   \mathbb E\|\mathcal L(U,V\mid X)
               -\mathcal L(U\mid X)\otimes\mathcal L(V\mid X)\|_{\rm TV}
               \le C(1+N)^C e^{-c r/\lambda}.
       \quad}                                                     \tag{5}
$$

The two separate conditional laws can also be replaced to the same accuracy by conditioning on just the respective observed regions of (2). The bound is for arbitrary joint tests of the two regions, including the unconditioned link coordinates. It thus includes the gauge-invariant tests in §1.

Use [the distributional one-step bound](posterior-screening.md#8-uniformity-over-tests-of-the-joint-data). We spell out the passage through arbitrarily many levels. For a conditional pair of laws, the total variation in (5) equals the mean total variation of the conditional law of one variable with and without observation of the other. This follows by conditioning on that other variable. Pushing forward by a probability kernel contracts total variation. The distance between two products is at most the sum of the two distances.

At each $i$ let $P_i^U,P_i^V$ denote the laws of the original regional variables given the whole level $U_i$, with initial values point masses at level $n$. Build localized **probability kernels** just as for (2). At step $i$ average each incoming localized kernel over the current field given the chosen local portion of $U_{i-1}$, using exactly the two placements in §2. Relative to averaging it over the current field given all $U_{i-1}$, the mean total variation error is bounded by the corresponding (9) in posterior screening. Indeed the kernel only uses the current regional variables, and we are changing their conditioning by supplying the remaining observed links. The error already incurred is propagated by conditional contraction with factor one. Thus the sum of the two errors at level $i$ is at most $\sum_{p>i}e_p$ after a fixed adjustment of constants in (4). To use the actual conditional law on the full prescribed local region at the stop in place of the approximating kernel, take its conditional average there and use the triangle inequality. This costs at most a factor two.

For the joint law, replace the conditional joint distribution given $U_i$ by $P_i^U\otimes P_i^V$ before averaging to $U_{i-1}$. The cost is at most the previous joint error. Then the distance between averaging this product and taking the product of the averages is bounded by the sum of twice the two localization errors and the one-step conditional dependence of the two current support regions given $U_{i-1}$. This last assertion follows by making the local replacements on both sides and then applying the two localized probability kernels to the conditional joint law or the product of the two conditional laws. The one-step price is at most $C e_i$. Summation by (4) proves (5).

For example let $\beta_X(S_{r/3},S_{2r/3}^c)$ be the total variation distance of the two indicated **unconditioned stop regions** from independence. Then on the original fine probability

$$
       \|\mathcal L(U,V)-\mathcal L(U)\otimes\mathcal L(V)\|_{\rm TV}
          \le C(1+N)^C e^{-c r/\lambda}
                      +\beta_X(S_{r/3},S_{2r/3}^c).
$$

Use the actual regional conditionals just obtained and contraction on the product kernel. The coefficient on the remaining dependence is **one**. This is a uniform transfer of a spatial mixing estimate, in addition to the observable-specific comparison in [fixed stress](fixed-stress.md).
