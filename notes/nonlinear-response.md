# A positive response for arbitrary functions in separated cells

**Working derivation · Astra 6.3**

We extend the [positive response on the translated stress](stress-response.md) to nonlinear observations. We use **every square-integrable function on a fixed patch of the actual stopped field**. The spatial and time supports of a sum can be arbitrarily large. This estimate uses the original Wilson transfer and the independent final noises. No spectral assumption about the low end of the interacting law is made.

The price for permitting general inputs is a fixed finite-difference stencil and room between the cells. For the physical stress this stencil retains the same energy edge. Here we prove both facts and give the size of the local probability that enters the estimate.

## 1. The nonlinear space and the positive bound

Stop at $X=U_m$ with $n>m$ fixed through each finite calculation and use the original kernels. Let $S$ contain at most $N$ stopped links in a fixed box. Its complete dependence region and that of all the sampling variables above $m$ have uniformly bounded physical radius on the fine field by [the support calculation](matching.md#constructing-the-common-law). Choose $l$ a multiple of $a_m$ larger than four times this radius, including the spatial and temporal extents of the patch. Use a spacing $D=8l$ for cell centers, all in $D\mathbb Z^4$. Only a fixed finite array is used before the physical limits, so we can take the eventual periods large compared with the whole array. For each chosen center $z$ take a possibly different complex function $F_z$ of the corresponding translated patch. Subtract its own mean. Define

$$
     \mathcal D_l=\prod_{\mu=1}^4(I-\tau_{l e_\mu})^3,\qquad
                   V=\sum_z \mathcal D_l F_z .
$$

No degree bound, lower-dimensional projection within the patch or common spectral orientation is needed. The patch can include all link orientations. Gauge invariance is allowed and suffices in applications.

Write $\mu_m$ for the stopped law, $A,H$ for its link diffusion and rate-one exact draws, and $I$ for the union of the patches in the stencils, including their translates. Put $M=\sum_z\|F_z\|_ {L^2(\mu_m)}^2$. There are $c_{m,N}>0$ and $C\lt \infty$ independent of the functions and their number such that

$$
 \boxed{\quad
     c_{m,N} M
        \le \mathbb E\operatorname{Var}(V\mid X_{I^c})
        \le \|V\|^2
        \le C M .
       \quad}                                                     \tag{1}
$$

This holds on the finite tails. Also there is a number $\gamma_m>0$ depending only on the stop such that for every $s>0$,

$$
  \boxed{\quad
     \left\langle V,\frac{K_I}{K_I+s}V\right\rangle
                \ge\frac{\gamma_m}{\gamma_m+s}
                       \frac{c_{m,N}}{C}\|V\|^2,\qquad K=A,H.
       \quad}                                                     \tag{2}
$$

Here $K_I$ uses only links in $I$. Enlarging $I$ improves this lower bound by operator monotonicity. The estimates also hold for the same construction at any fixed translated origin, with fixed $N$ as the volume grows. They allow functions varying with the cutoff and period.

## 2. A local variance supplied by the last noise

Let $Y$ include the field and the sampled centers just before the last product noise producing $X$. Conditional on $Y$ the stopped links have independent translated densities

$$
         \mathcal K_{Q_e}(x_e)=Z_{\kappa\beta_{m+1}}^{-1}
                  \exp[-\kappa\beta_{m+1}
                    (1-\operatorname{Re}\operatorname{tr}(x_e Q_e^{-1})/3)].
$$

This step is exact even in the presence of all earlier exceptional choices. Let $z_{\ast}$ be a uniform upper bound for $\kappa\beta_{m+1}$ at this fixed level. The ratio of any two densities on a patch of at most $N$ links at the same parameters is bounded by $e^{2z_{\ast}N}$. Each conditional distribution on that patch therefore dominates its own unconditioned marginal by the factor $e^{-2z_{\ast}N}$. Comparing infima over constants gives the same variance lower bound. All the patches in $I$ are disjoint, so

$$
     \mathbb E\operatorname{Var}(V\mid Y,X_{I^c})
             \ge e^{-2z_{\ast} N}\left(\sum_{k=0}^3\binom3k^2\right)^4 M
             =20^4 e^{-2z_{\ast}N} M .
$$

This proves the lower estimate of (1). In particular $C$ in (1) is for the unnormalized stencil.

For any smooth scalar $v(X)$ the average conditional variance $\mathcal R(v)=\mathbb E\operatorname{Var}(v\mid Y,X_{I^c})$ is at most the sum of the corresponding single-link conditional variances by tensorization. That sum is at most the stopped draw form by dropping $Y$ from each conditioning. For diffusion use the positive Haar Poincaré constant on one compact connected group and comparison with the one-link conditional density. Its max-to-min ratio is at most $e^{2z_{\ast}}$. Thus $K_I$ dominates $\gamma_m\mathcal R$ in the form sense with

$$
           \gamma_m=\min(1,\lambda_{\rm Haar} e^{-2z_{\ast}}),
$$

where $\lambda_{\rm Haar}$ is the first nonzero scalar eigenvalue in the chosen metric. For a general test $V$, in the variational formula for (2) we may relax the competitor to depend also on $Y$. The relaxed cost is

$$
       \inf_u \left\{\|V-u\|_{\rm joint}^2
          +(\gamma_m/s)\|u-\mathbb E[u\mid Y,X_{I^c}]\|_{\rm joint}^2\right\}
                         =\frac{\gamma_m}{\gamma_m+s}\mathcal R(V).
$$

This proves (2) using the upper estimate of (1). The argument requires no derivative of a nonlinear reading or of the field-dependent center choices.

## 3. Summing arbitrary spatial and time coefficients

Here is the estimate on joint readings needed for the upper bound. Let $F,G$ be two local functions as in §1 at distant positions. On all these disjoint placements their expectation is the fine Wilson expectation of their separate pullbacks by conditional independence of the draw regions. The latter have ordinary norms at most $\|F\|,\|G\|$. If necessary average the pullbacks over the independent vertex gauges at their disjoint supports. This preserves the expectation of the product and decreases both norms. The resulting fine functions can be inserted in the positive Wilson transfer.

Choose as time an axis of maximal center separation $d$ between the two cells. Apply all the other three differences first, or expand them at an absolute cost at most $2^{18}$ for the two inputs. The remaining displacement in the selected axis still equals $d$. Insert the two fine cylinders in slabs with fixed margins and two empty gaps. Keep the two original slabs fixed around the unshifted insertions when writing the formula for the unshifted correlation. Translation of a whole slab changes the two gaps by opposite amounts. For $d\ge C_1 l$, on the period tails every indicated shift and also shifts of size up to $d/3$ leave positive gaps. Lattice rounding is harmless, for example use integer multiples of $l$ between $d/5$ and $d/3$ for the extra shifts.

Use the [Wilson transfer](transfer.md#the-finite-operator) in this axis with the actual same bare coupling. In a one-step eigenbasis each summand in the trace changes under a shift $t$ by the scalar $e^{t k_{ij}}$, where $k_{ij}$ is a signed log ratio of two positive eigenvalues divided by the mesh. The kernel-null terms vanish by the empty gaps. More explicitly write the original summands as

$$
        a_{ij}= Z^{-1} U_{ij} V_{ji}\lambda_j^{p}\lambda_i^{q},
$$

where $p,q$ count the empty steps and $U,V$ are the two inserted slab kernels, with all conjugations included in the labels. For each of the additional shifts $t$ in either direction one has

$$
                   \sum_{ij}|a_{ij}|\thinspace e^{t k_{ij}}\le \|F\|\|G\|.
                                                                    \tag{3}
$$

Indeed use Cauchy–Schwarz with the same **positive gap weights**. In the first square sum the two kernels are $U,U^{\ast}$, in the second $V,V^{\ast}$. Choose equal lengths of the occupied slabs so each resulting trace has the original total period. Each is the expectation of the label and its translated reflected conjugate in disjoint slabs, bounded by the ordinary squared norm by probability Cauchy–Schwarz. This is valid for unequal empty gaps. It does not evaluate the norm of either label at a different temperature. Approximate boundedly for any $L^2$ inputs. All statements before taking limits are on the finite torus.

Differencing both readings in the chosen direction multiplies each summand in absolute value by

$$
            |1-e^{l k_{ij}}|^3\thinspace |1-e^{-l k_{ij}}|^3
                       \le (l |k_{ij}|)^6 e^{3l|k_{ij}|}.
$$

With $t$ between $d/5$ and $d/3$ and $C_1$ sufficiently large, $|k|^6e^{3l|k|}\le C d^{-6}(e^{tk}+e^{-tk})$. Apply (3) at both signs. The full correlation is bounded by $C(l/d)^6\|F\|\|G\|$. At smaller distances use the triangle inequality for the stencil and ordinary Cauchy–Schwarz. Summing the resulting bounds on the four-dimensional cell grid, using $\sum_{j\ge1}j^3 j^{-6}<\infty$, proves the upper inequality of (1). In this argument reflection positivity is used only in the **original** Wilson law. It is not assumed for the effective measure on arbitrary stop-level sets.

## 4. How this keeps the physical channel

For a fixed physical aligned step $l$, apply $\mathcal D_l$ to the literal local stress and reflect the entire resulting pattern. Its positive energy and momentum measure has the additional factor

$$
             |1-e^{-lE}|^6
                     \prod_{i=1}^3 |1-e^{i l p_i}|^6 .
$$

Every open interval of positive energy carrying [stress shell weight](infrared.md#what-follows-from-the-stress-identities) retains positive weight. The spatial zeros occupy null sets on each shell and the temporal factor is positive for $E>0$. This also works starting with the original difference of two readings. Hence these differences can be used without changing the positive edge measured in the physical test.

The [literal posterior at a fixed stop](fixed-stress.md) is exponentially localized. At fixed $m$ approximate it by its conditional mean in a finite patch, using (1) on disjoint placements with sufficient room. The constants for arbitrary patches deteriorate with patch size. For the original unfiltered **translated stress differences**, which need a bound independent of the number and spacing of the translates on their fixed grid, [the separate local-variation proof](stress-response.md) already gives that bound without this additional stencil. Here the benefit is that even the nonlinear function inside a cell can be chosen freely. A sequence of expanding conditional predictions requires additional control of the participating patches or of the fraction of the signal captured by such sums.

## 5. Leaving an arbitrary nonlinear exterior in the test

There is a second family with no size limit at all on the other arguments. In this case isolate one fixed set $J$ of at most $N$ links. Suppose $V(X_J,X_{J^c})$ has zero mean under product Haar on $J$ for each fixed exterior. No restriction is needed on how the exterior enters. Then

$$
     \mathbb E\operatorname{Var}(V\mid Y,X_{J^c})
                                  \ge e^{-2 z_{\ast} N}\thinspace \|V\|^2 .
$$

Indeed at fixed $Y,X_{J^c}$ the ratio of the maximum to minimum of the density on $J$ is at most $e^{2z_{\ast}N}$. The conditional variance is bounded below by the minimum density times the Haar second moment. The conditional second moment is at most the maximum density times that same Haar second moment. This proves the assertion. Consequently (1)'s fractional lower bound and (2) hold with $I=J$ and $c_{m,N}/C$ replaced by $e^{-2z_{\ast}N}$.

For example take any two disjoint copies of a fixed patch and the difference of the same arbitrary function evaluated on these copies, with the **same additional exterior arguments** in both evaluations. The union is $J$. Haar integration over the two patches gives zero identically, even when the shared arguments occupy the entire rest of the torus. Products of such differences on disjoint groups still qualify via any one group on which the other factors do not depend. This tests a nonlinear part of a conditional prediction without requiring the whole prediction to be a sum of local functions.
