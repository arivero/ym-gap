# Propagating the squared response through a Wilson box

**Working derivation · Astra 6.3**

The [direct coupling](box-transmission.md) counts failures to copy a whole cell. Here is a different way to obtain a positive late loss from a fixed physical box. It uses the **squared** maximal correlation between the center and the outside. Only 324 next positions enter. A center already visited is kept in every subsequent conditioning. The cost of this extra information is computed explicitly.

There are three tests. The first uses two ordinary positive central probability densities and integrates their overlap before optimization. A sufficient uniform version asks for a mixed variation of the log of a box partition function below $4\operatorname{arsinh}(1/18)=0.222108\ldots$. The third version averages over the first exterior shell as well. All use the actual Wilson measure and allow partial observations in the box.

## 1. Conditional variance with an extra pin

Fix the fine Wilson measure at $a,R$. Group positive links by the cell of their initial site as in [box transmission §1](box-transmission.md#1-what-to-compute). Use side $b_a\to b>0$ in physical units. Let $i$ be a center cell, $B_i$ the cube of 81 cells at index distance at most one, and $S_i$ the exterior cells sharing at least one plaquette with $B_i$. Let $P$ denote any set of already observed cells, excluding $i$. Use $S=S_i\setminus P$. If $Y$ is a real bounded observable outside $B_i$, set

$$
     V(U\mid P)=
          \operatorname{Var}\big(\mathbb E[Y\mid X_P,X_U]\mid X_P\big),
          \qquad V(i\mid P)=V(\{i\}\mid P).
$$

These are functions of the observed values. All inequalities in this section are conditional on $X_P$.

Let $\rho$ be the maximal correlation of $X_i$ and $X_S$ in this conditional law, namely the norm of conditional expectation between their centered $L^2$ spaces. It is zero at empty $S$. The two interiors of the conditional expectation diagram satisfy

$$
   \mathbb E[Y\mid X_P,X_S,X_i]=\mathbb E[Y\mid X_P,X_S],
       \qquad V(i\mid P)\le\rho^2 V(S\mid P).
$$

Indeed $X_S$ and the earlier observations screen $B_i$ from the remaining exterior by the plaquette factorization. The variance of the projection onto $X_i$ is at most the squared operator norm times the variance before projection. Now reveal $i$ **before** the shell. The same screening and orthogonality give

$$
      V(S\mid P)=V(i\mid P)+
                        \mathbb E[V(S\mid P\cup\{i\})\mid X_P].
$$

Order $S$ deterministically and write $S_{<j}$ for the sites before $j$ in this order. Orthogonal increments on revealing that list give

$$
    \boxed{\quad
       V(i\mid P)\le \frac{\rho^2}{1-\rho^2}
         \sum_{j\in S}\mathbb E
           [ V(j\mid P\cup\{i\}\cup S_{<j})\mid X_P].
           \quad}                                               \tag{1}
$$

Positive continuous densities on the compact finite system imply $\rho<1$, also by the overlap estimate below. The denominator in (1) is the cost of retaining the center. There is no Cauchy–Schwarz factor for the number of shell sites in this step.

## 2. A two-boundary integral

Write $M=P\cap(B_i\setminus\{i\})$ for the pinned neighbors with values $z$. Use $k_w(u)=k_M(u\mid z,w)$ of [box transmission (1)](box-transmission.md#1-what-to-compute). These are the normalized probability densities of the central links $u$ after integrating every free neighbor. Only the plaquette collar of the outside values $w$ is required. Set

$$
 \begin{split}
       \kappa_M(z)&=
          \inf_{w,w',\thinspace 0\le t\le1}
          \int\frac{k_w(u)k_{w'}(u)}{t k_w(u)+(1-t) k_{w'}(u)}\thinspace du,\\
       c_M(z)&=\kappa_M(z)^{-1}-1 .
 \end{split}                                                     \tag{2}
$$

These are ordinary Haar integrals on one finite box. The coefficient $c_M(z)$ bounds $\rho^2/(1-\rho^2)$ for **every** law of the unobserved shell. In fact it is the optimal upper bound over arbitrary priors on the exterior arguments used in (2). The true prior may do better.

To prove this fix a real test $f$ of the center and write $m_w,V_w$ for its mean and variance under $k_w$. By the law of total variance the response ratio at any prior $\pi$ on $w$ is

$$
          \frac{\operatorname{Var}_\pi m_w}{\int V_w\thinspace d\pi(w)}.
$$

Its supremum over nonconstant $f$ is $\rho^2/(1-\rho^2)$, with the corresponding prior used for $\rho$. For this fixed $f$, a bound by $c$ for all priors is equivalent to

$$
             |m_w-m_{w'}|\le\sqrt c(\sqrt{V_w}+\sqrt{V_{w'}})
                                                \quad\text{for all }w,w'.
$$

Indeed the intervals $[m_w-\sqrt{cV_w},m_w+\sqrt{cV_w}]$ then intersect pairwise and hence have a common point, which may be used instead of the mean to upper bound the variance. In the converse direction optimize a binary prior, with weights proportional to $\sqrt{V_{w'}},\sqrt{V_w}$ respectively. A zero variance for a nonconstant test is excluded by strict positivity. This proves that binary priors suffice.

With a binary prior of probabilities $t,1-t$, the centered shell space has dimension one. Its variance fraction remaining **after observing the center** is the mean conditional Bernoulli variance divided by $t(1-t)$. Bayes' formula gives exactly the integral in (2). Therefore its maximal squared correlation is one minus that integral, proving the claim by optimizing. Include the endpoints by limits. A finite common density floor makes $\kappa_M(z)>0$ for every finite calculation. No lower bound uniform in cutoff is used in this argument.

### A sufficient bound from an unnormalized integral

Let $D_M$ be the integral over the free neighbors from the box calculation and put

$$
         D=\sup_{u,v,w,w'}\left|\log
              \frac{D_M(u,z,w)D_M(v,z,w')}
                   {D_M(u,z,w')D_M(v,z,w)}\right|.
$$

Then $c_M(z)\le\sinh^2(D/4)$. Here is a proof. Two probability distributions supported on the same set, with density ratio in $[a,A]$ and $A/a\le e^D$, have total variation at most $\tanh(D/4)$. Indeed interpolate $(x-1)_+$ by the chord on $[a,A]$ and take the mean at one. This gives $(A-1)(1-a)/(A-a)$, maximized at $a=e^{-D/2}$ and $A=e^{D/2}$ under this constraint. Constant ratios cause no problem.

The log-diameter $D$ controls the normalized rows $k_w,k_{w'}$ since their scalar factors cancel. It also controls the two posterior distributions on the binary variable at any two central values, since the prior odds cancel. Thus each conditional expectation contracts the oscillation of bounded functions by at most $\tanh(D/4)$. On the centered binary space the composition has eigenvalue $\rho^2$, bounded by $\tanh^2(D/4)$. Apply binary optimality to get the claimed bound. Only changes reading **both boundaries** can contribute to $D$.

## 3. Averaging the pinned data

For every neighbor mask $M$ use the same local box average as in (1) of the coupling calculation, with no neighbors fixed during that average. Define

$$
       c_{a,R}(b)=\max_M\sup_{w_0}
           \left(\mathbb E_{B_i}^{w_0} c_M(X_M)^{81}\right)^{1/81}.
                                                                    \tag{3}
$$

The masks are enumerated **outside** the expectation. They need no simultaneous probability penalty. One can instead use a bound on the corresponding stationary joint products as explained below. A sufficient estimate is

$$
              \boxed{\quad \mathcal U c_{a,R}(b)<1/324
                                   \quad\text{at one }b>0 .\quad} \tag{4}
$$

In particular a uniform upper bound strictly below $4\operatorname{arsinh}(1/18)$ on the mixed log change suffices. The exact test (2) permits larger changes if concentrated on unlikely center values. We have not proved (4) at the physical couplings.

Here is the iteration. For a fixed number $n$ of steps take $Y$ outside all inner boxes met during those steps, starting at $i_0$ with $P=\emptyset$. It suffices that its support have index distance greater than $2(n-1)+1$ from $i_0$. Apply (1), bounding the response coefficient at each vertex by $c_M(X_M)$. The set of pins increases along every branch. Thus each earlier coefficient is measurable in the next conditioning, and the tower property leaves the **ordinary stationary expectation** of their product. The sets $P,M$ on a prescribed path are deterministic because the shell order is fixed by positions. Each visited center is pinned before the next step, so the centers are all distinct. Bound the final variance by $\|Y\|_\infty^2$.

For a prescribed path of $n$ centers where a coefficient is paid, color the centers by the four residues modulo three. Within a color the boxes $B_i$ are disjoint. Use Hölder with the 81 colors, then condition outside one box at a time in each color as in [the coupling proof](box-transmission.md#2-coupling-with-a-single-stationary-sample). This bounds the product expectation by $c_{a,R}(b)^n$. Empty colors use one. The argument works in a grid patch fitting strictly in the torus. All counts are at fixed $n$ as the period grows, and the definition of (3) is independent of that length.

The possible displacements from one link origin in a plaquette to another are $0,\pm e_i,e_i-e_j$ for distinct axes in the last case. The same options cover the shifts in cell indices. Hence a shell cell lies in $[-2,2]^4\setminus[-1,1]^4$ with at most one coordinate $+2$ and at most one $-2$. There are at most

$$
                       8\cdot3^3+12\cdot3^2=324
$$

choices. In particular

$$
       V(i_0\mid\emptyset)
               \le (324 c_{a,R}(b))^n \|Y\|_\infty^2 .            \tag{5}
$$

This bound uses all masks created by (1). If a branch has no unpinned shell while still far from $Y$, its contribution is zero.

By Cauchy–Schwarz the covariance with any bounded test of the center cell costs the square root of (5) times its standard deviation. For $p$ strictly between the left side of (4) and $1/324$, the physical rate is therefore

$$
                       \gamma=\frac{\log(1/(324p))}{4b}.
$$

The factor four is two from the spatial step and two from the square root. The [passage to the physical readings](box-transmission.md#4-the-physical-prediction-and-spectrum) gives $M_{\ast}\ge\gamma$, $\Delta_\alpha\ge\gamma/2$ and ordinary limiting loss at least $1-e^{-2h\gamma}$. Neither the derivative cost of the matched preparation nor its ordinary cutoff variance enters (5).

## 4. Integrating the neighboring exterior instead of maximizing over it

Here is a version that charges rare values of $w$ by their conditional probability. Choose a fixed number $l\ge2$ of cell layers and let $B_i^l$ be the box of index radius $l$. Fix any $M'=P\cap B_i^l$ and values $z'$ there. These include $M,z$ as well as any already pinned arguments in $S_i$. For a completion $v$ just outside the enlarged box, let $\pi_v$ be the distribution of $w$ on $S_i$ under the actual conditional Wilson integral inside $B_i^l$ with $z'$ pinned. Integrate the center too for this distribution. By the plaquette range the true law of $w$ at this step of (1) is a mixture of the $\pi_v$.

For positive probability densities put

$$
      D_2(k\mid k')=\int (k/k'-1)^2 k'\thinspace du,\qquad
      A(w,w')=D_2(k_w\mid k_{w'})D_2(k_{w'}\mid k_w).
$$

A second available upper bound on the response coefficient in (1) is

$$
       d_{M'}(z')=\tfrac12
        \left(\sup_{v,v'}\int A(w,w')\thinspace d\pi_v(w)d\pi_{v'}(w')\right)^{1/2}.
                                                                    \tag{6}
$$

In fact Cauchy–Schwarz after subtracting the mean under $k_{w'}$ gives

$$
        |m_w-m_{w'}|^2\le D_2(k_w\mid k_{w'})V_{w'} .
$$

Use also the inequality with the arguments reversed and take the geometric mean. Average over two independent draws of $w,w'$ from the actual conditional law $\pi$. Another Cauchy–Schwarz gives

$$
        \operatorname{Var}_\pi m_w
               \le \tfrac12(\mathbb E_{\pi\otimes\pi} A)^{1/2}
                                      \mathbb E_\pi V_w .
$$

The mixture bound proves (6), without any comparison of the unknown prior density with a reference prior. One can take the smaller of $d_{M'}(z')$ and $c_M(z)$.

Use (3) on the enlarged box with this chosen coefficient, mask $M'$, and exponent $(2l+1)^4$ in place of 81. Use those same colors in the product proof. The step still uses the **original** shell $S_i$, so the threshold $1/324$ and rate in §3 remain unchanged. The enlargement affects the conditional average, not how far a signal moves at a step. Thus one may estimate the response on the first boundary by integrating a pair of boundary samples. Arbitrary completions then enter only farther out, with the original field measure still used for the pinned data.

The [exact finite control](../controls/box_transmission.py) checks (1) by conditional projection and (2) and (6) on a binary boundary with several central values. This tests the variance and normalization identities. The open physical input is an overlap or moment estimate surviving increasing resolution at one fixed length.
