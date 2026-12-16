# Recovering the moving mean without the exceptional record

**Working calculation · Astra 6.3**

**Extension.** The [signed-gas estimate](patch-repair.md) and [iteration on the actual marginals](iterated-seams.md) allow restarting this calculation at successive levels, reaching a fixed physical observation.

The [conditional bound on a growing prefix](joint-blocks.md) retains the noisy field **and** a record of failed patches. For the actual moving predictors one can discard that record altogether. In fact only two narrow bands of the noisy field are needed. This is a result about the signal on which to test the dynamics. [Updating only a vanishingly thin band](finite-period.md#6-consequences-for-the-actual-resolvent-test) would lose its certificate.

Use the [actual joint law](matching.md), the [fixed-period assumptions](finite-period.md#2-scope-of-the-blocking-argument) for the application to the predictors and the notation

$$
      W=U_m,\quad a=a_n,\quad \beta=\beta_n,\qquad
      D=\prod_{i=m+1}^n C_0(1+J_i)(1+L_i)
$$

of [joint blocks](joint-blocks.md). Take a nonempty prefix with $D\le\beta^{1/250}$, or any of the earlier growing prefixes $D=\beta^{o(1)}$. In particular $\beta_i/\beta\to1$ uniformly on the prefix, its physical size vanishes and it fits on each fixed period tail. For instance take the longest prefix with the displayed power bound. Then $a_m/a_n=\beta^{1/250+o(1)}$, since $\log L_i\ge J_i^2$ eventually and each next factor is $\beta^{o(1)}$. These lengths are about the regime where the proof works. They impose no proposed physical length on the theory.

Put $b=\lceil\beta^7\rceil$ in **bottom lattice units**. Let $\mathcal W_j$ retain just the $W$ links within $2b$ of either of the original seams at $-jh,R/2+jh$, using the initial positions in bottom units. Include all directions there. Then for fixed matching level $k$ sufficiently large and fixed $j,R$ with the usual room,

$$
  \boxed{\quad
   \mathbb E\big|G_{k,j}-\mathbb E[G_{k,j}\mid\mathcal W_j]\big|^2
       \le C_{R,j,k} b a_m + C_k' e^{-\beta^2}.
   \quad}                                                       \tag{1}
$$

In particular for $g=\widehat G_j$, the normalized literal predictor, the squared error has zero ordered upper limit. The observation can be enlarged to all of $W$ with the same conclusion. The statement concerns one measured family and does not require the entire low spectral space to be visible without exceptions.

## 1. A conditional separation estimate

We prove the following bound at fixed physical $R$ on sufficiently fine tails. In the two bands take an inner region at distance at most $b/4$ from the seams, and an outer region at distance at least $3b$ from both. Let $F,G$ be bounded gauge-invariant observations in the inner and outer regions respectively, with positions from the finer levels projected to the bottom. Include all read links. For gauge-invariant functions of the original slices this support condition simply tests the slice times, up to bounded root-rounding errors. Then

$$
 \boxed{\quad
     \mathbb E|\operatorname{Cov}(F,G\mid\mathcal W_j)|
                  \le C e^{-\beta^2}\|F\|_\infty\|G\|_\infty .
 \quad}                                                         \tag{2}
$$

This part requires the joint estimates on the prefix. It makes no use of temporal continuity or of the field labels. Observations may occupy **all** spatial positions.

Take two conditionally independent copies given the stated bands of $W$. Their separate unconditional laws are exactly the original joint law. By [the simultaneous tree choice](joint-blocks.md#1-independent-integration-coordinates-on-the-joint-law) work in the independent Haar coordinates $W,Z$ before applying the density. The transformations fix every bottom variable, so also fix the conditioned data. The joint density on the two copies with the bands identified is the product of their two densities divided by one power of the common band marginal, which stays fixed in the swap. In each copy keep the discrete predictor choices instead of summing them out. Declare all choice positions with product reference measures in advance, using the local likelihoods. Every bare or noise factor, its branch decisions and its likelihood have a bottom stencil of radius at most $C D$ after choosing the constant in $D$ sufficiently large. A gauge-invariant fine reading uses its original links in tree gauge, with the lift of $W$ on crossings. This does not spread it along the gauge-fixing tree.

Use the small-chart tests of [joint blocks §2](joint-blocks.md#2-local-tests-and-the-small-chart) with $\delta=D^{-80}$. At a projected position flag a relative coordinate outside the log ball of radius $\delta$ or a bottom plaquette of chord above $\delta$, in **either** copy. For bookkeeping keep the union of failed tests indexed by the coordinate or plaquette, without specifying the failing copy. Include the following variables in the frozen set.

* Freeze all unconditioned $W$ and all relative coordinates near them, including a $20D$ collar at the outer edges of the bands.
* Freeze the inner region, with a $20D$ collar, and every relative coordinate within $20D$ of the paired flags in or near the intervening region.
* Keep and swap by site all the choice data needed by the frozen, possibly irregular factors and by the observations. Away from the flagged collars, rows involving active logs are on deterministic branches on the whole active product domain, by the joint chart proof. No free choice at such a row is needed. Integrate the unused independent tags first.

Enlarge the fixed numerical collars if needed for the stencil bound. The remaining, active, variables in each copy have the **same product of log balls** as domain. The conditional union restrictions on failed coordinates involve frozen variables only. On the active ones a pass in the union test just requires a pass in each copy. There is no conditioning of one active variable by a nonlinear plaquette sublevel. Plaquette tests at this stage use $W$ alone.

## 2. Failure clusters do not cross the intervening bands

For any prescribed $s$ bottom sites separated pairwise by at least $C D^2$, the probability they are all flagged in the pair is bounded by

$$
                 \exp[-c s\beta D^{-200}] .                      \tag{3}
$$

Indeed in one copy the [small-choice implication](joint-blocks.md#4-how-often-the-buffer-is-needed) says that a failed position has a witness in its enlarged fine ancestry. Either a bare plaquette or one of the realized independent bond noises has chord above $D^{-100}$. There are at most $C D^C$ possibilities per position by the same stencil counts. Separated positions have disjoint possible witness lists. The realized noise variables can be drawn independently of one another and of the bare field, using the normalized translated product densities. Each noise costs $\exp[-c\beta D^{-200}+C(1+\log\beta)]$. For the chosen bare plaquettes, keep the most frequent of the sixteen base-site parities. The corresponding plaquettes in distinct cells of a common side-two tiling obey the product of the [chessboard bounds](good-cells.md#1-the-exceptional-set). This keeps at least one sixteenth of the bare count. Sum over witness lists and allocate each flag to a copy. Use Cauchy–Schwarz for the intersection of the two copy events, without assuming unconditional independence. All counting losses fit in (3) since $\beta D^{-200}\ge\beta^{1/5}$ on the specified tail.

Join frozen sites at distance at most $L=\lceil\beta^4\rceil$. Use all the inner sites as one terminal and the unconditioned outer regions as the other terminal, allowing the two parts of each terminal to be joined for this test. With probability at least $1-e^{-2\beta^2}$ no connected path of frozen sites joins the terminals. Indeed a crossing would give a chain of flagged sites with steps at most $2L$ across bottom distance at least $b$ up to collar errors. In the graph on flagged sites with edges at distance at most $2L$, choose a shortest chain between the terminal neighborhoods. Nonconsecutive members have distance greater than $2L$. There are at least $c b/L$ members, and at most

$$
                C(R/a_m)^4(C L^4)^s
$$

candidate chains of length $s$. Apply (3) to alternate members and sum. The starting logarithmic cost is $O_R(\beta)$ while the suppression for a crossing is at least of order $\beta^{3+1/5}$ in the exponent. The argument also covers bands crossing the periodic origin, using periodic distances.

## 3. Integrating out the active variables

On the noncrossing event put the inner frozen component on side one and all remaining frozen data on side two. They are at mutual distance greater than $L$. This partition depends only on the **paired** flag pattern and the fixed geometry. For one copy let $u,v$ be the two sets of frozen data. The conditional active partition integral is

$$
              Z(u,v)=\int_{\text{active balls}} e^{-\mathcal V(x;u,v)}\thinspace dx ,
$$

where the potential includes only the factors involving active coordinates and their negative log Haar densities. It has a Hessian in $x$ bounded below by
$\lambda=c\beta D^{-30}$ by [joint (5)](joint-blocks.md#3-coercivity-from-the-fine-curls-and-the-measured-discrepancies), since freezing additional sites restricts the quadratic form. The Hessian couples only bottom distances $O(D)$ and has absolute block row and column sums at most $C\beta D^{20}$ by the same derivative and overlap counts. The active variables are small in both copies. Every frozen log appearing in this integral also lies in its small ball in both copies, since it is next to an active coordinate and well away from every failed test. Any $W$ it uses is conditioned and common. Interpolating these frozen log values between the two choices stays in the chart. The constraints for frozen-only factors do not enter these interpolations.

For the two frozen choices $u,u'$ and $v,v'$ we claim

$$
 \left|\log\frac{Z(u,v)Z(u',v')}{Z(u',v)Z(u,v')}\right|
                         \le e^{-2\beta^2}.                       \tag{4}
$$

Use linear paths in the two groups of small frozen arguments that enter the integral. The mixed derivative of $\log Z$ is the covariance of the two corresponding first derivatives of $\mathcal V$. There is no direct mixed term by separation. The two functions have active gradients separated by at least $L-O(D)$, of norms bounded even in supremum by a polynomial in $\beta,D$ times the total number of variables. This last number is at most $\exp(C_R\beta)$.

Here are details of the covariance bound on the product domain. Write $T$ for the scalar Neumann generator of the active potential. For a test $f$, solve $Tq=f-\mathbb E f$, and put a weight $W_e$ on each coordinate of $dq$, the exponential of $\alpha$ times capped bottom distance from the support of $df$. The notation $W_e$ here denotes a real weight, distinct from the bottom field. Use $\alpha=c_0 D^{-60}$ with $c_0$ small. Differentiating the equation, multiplying each component by $W_e^2\partial_e q$ and integrating gives

$$
                 \|\mathbf W dq\|\le (2/\lambda)\|df\| .
$$

Indeed the differentiated drift has Hessian $\mathcal V''$. The change in its symmetric part under the weights costs at most $C\beta D^{20}(\cosh(CD\alpha)-1)<\lambda/2$. The derivative-square term is positive. Each boundary face is from just one ball. The Neumann condition makes its tangential derivative contribution the nonnegative second fundamental form of that ball, multiplied by the common weight square on its components. Other factors have zero normal derivative there. One can justify the calculation by the graph core of products of Neumann eigenfunctions on the individual balls. Their span is a core for the sum Laplacian by product expansion. The smooth bounded drift on this fixed compact domain is relatively bounded with bound zero by the gradient interpolation inequality. On the core the differentiated identity uses only $\langle dq,\mathbf W^2dTq\rangle$, which can be integrated back against $Tq$ with zero boundary term. The ordinary unweighted Bochner estimate also controls the Hessian norm of core differences by their graph norm. Thus the integrated formula passes to the solution, without regularity assumptions at corners.

Testing the Poisson equation against a second function $g$ proves

$$
       |\operatorname{Cov}(f,g)|\le(2/\lambda)
                   e^{-\alpha\thinspace \operatorname{dist}(df,dg)}\|df\|\thinspace \|dg\|.
$$

Apply this uniformly along the interpolation square and integrate. The exponent is at least $c\beta^{4-60/250}$, enough to absorb both extensive factors and prove (4).

## 4. Exchanging the interior and applying the result

Integrate out the active fields of the two copies. Interchange all the frozen variables and relevant tags of side one between copies, keeping side two fixed. This is a measure-preserving permutation of the underlying integration coordinates. All paired flag restrictions are unchanged. Frozen-only factors in the product of the two densities are preserved, since none spans both sides. A zero likelihood stays a zero of the product. The common $W$ in the bands is unchanged. The only possible change to the marginal weight comes from the two active integrals, whose ratio differs from one by $O(e^{-2\beta^2})$ by (4).

Conditional covariance equals half the conditional mean of $(F_1-F_2)(G_1-G_2)$ for real data. The product changes sign under the swap. One can multiply it by any unit-bounded function of the common observations, in particular the sign of the conditional covariance. Average the two versions on the noncrossing event and bound its complement by §2. This proves (2). The active density need not be log concave on the unconditioned law, and no global lower bound on a forced coefficient has been used.

Finally take $F=G_{k,j}$ and $G$ its predictor with both ends another $4b a_m$ out. They use the inner and outer slices. The paid distance tends to zero and is a fine lattice multiple. By [the finite-period continuity estimate](finite-period.md#5-moving-either-endpoint-by-a-small-distance), $\|F-G\|^2\le C_{R,j,k}b a_m$. Conditional variance decomposition gives

$$
       \mathbb E\operatorname{Var}(F\mid\mathcal W_j)
       \le\|F-G\|^2+
                2\thinspace \mathbb E|\operatorname{Cov}(F,G\mid\mathcal W_j)|.
$$

This proves (1). The [bounded prediction error and fixed-depth lower bound](directional.md#exact-rate-in-both-ordered-limits) pass the result to the normalized literal means, first removing the cutoff at fixed period, then taking the period subsequence and finally removing the matching error at each fixed list.

## Consequence for the loss itself

Let $\iota$ include fine functions in the joint space and $P$ condition on $\mathcal W_j$. For either of the normalized link resolvents $R=s(A+s)^{-1}$ and $g=\widehat G_j$, put $v=P\iota g$. Then

$$
       \left|\langle g,Rg\rangle-
          \langle v,P\iota R\iota^{\ast}Pv\rangle\right|
                     \le 2\|(1-P)\iota g\| .
$$

This follows by contraction and has zero ordered upper limit. Thus for **the single resolvent at each depth** the exceptional record in [the PionGap compression](pion-frame.md) can be removed from the observation. The compressed operator still evolves the original law. Substituting a Wilson action for the bottom marginal is unwarranted. The proof does not give a frame bound without exceptions for arbitrary low vectors, nor does it reach a fixed physical bottom spacing.
