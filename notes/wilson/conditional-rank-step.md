# Conditional transfer of a physical gap from pure SU(2)

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical derivation. An ordinary $SU(2)$ gap supplies a bound on separated correlations of physical lower-rank probes. The rank comparison still requires a bound on the interactions in the new color directions. Each implication below states its additional input. A physical $SU(N)$ gap has not been proved.

**Main rank step.** Sections 18–24 remove the local center choices with the bounded-diameter construction. Equations (69)–(71) move two projective separating layers by lower-rank physical comparisons. A uniformly positive displacement-weighted overlap of one scalar reading on one side would give (74). A uniformly finite entropy on that comparison gives (77). The four-draw test (78)–(81) needs only two repeated differences and the sign of their product. Each estimate still needs dynamical input on the continuous projective variables. In the neutral finite-box experiment (60) recovers the thermal probabilities from two projective collars, and (68) needs just the two respective spatial layers for $k\ge3$. The magnetic-sector test in §19 is separate.

Other routes are the independent-history box insertions of §§2–5, the spatial response comparison of §§6–8, and the one-color conditional contrasts of §§9–17. The last include an induction with a rank-dependent finite cost in (50)–(52), independent of the number of fine sites.

## 1. Which couplings and which gaps

Use the isotropic pure Wilson prescription at rank $k$,

$$
      w_k(U)=\exp[-b_k\sum_p S_{k,p}],\qquad
      S_{k,p}=k-\Re\operatorname{Tr}_k U_p,\qquad
      b_k=\beta_k/k ,
$$

with ordinary fundamental trace, Lie metric $-\operatorname{Tr}$ and product probability Haar. Fix physical units in each theory through its own reference scale. At common physical spacing $a$ use the actual returning coefficients $b_2(a,R)$ and $b_N(a,R)$. All rank-$N$ comparison boxes at that regulator retain this same $b_N$. On a trajectory with the conventional leading pure-gauge running $b_k=(11k/(12\pi^2)+o(1))\log(1/a)$, the ratio $b_N/b_2$ tends to $N/2$. Restricting every link to a fixed two-plane gives precisely $b_N S_{2,p}$ in the exponent. If that coefficient is interpreted as the ordinary $SU(2)$ running at a different spacing, it corresponds to $a_2=a^{N/2+o(1)}$ in the chosen units. Keeping the same number of steps would change a fixed physical time to a vanishing one for $N>2$. Nothing below replaces either actual coefficient by its leading expression.

Assume the rank-two vacuum has transfer Hamiltonian $H_2$, with

$$
       \|e^{-tH_2}(I-\Pi_{\rm vac})\|\le e^{-t\Delta_2},
                        \qquad t>0,\quad\Delta_2>0.               \tag{1}
$$

Use the usual separated Gram matching for the actual rank-two probes chosen below. If the limiting probability mixes vacua, remove the entire vacuum projection, for example by a time difference of the same label. The two-point estimate used here follows by Cauchy and (1) on opposite physical vectors. Neither a small thermal partition function on a finite $SU(2)$ torus nor a uniform gap after fixing an arbitrary color environment follows from (1).

For the first route assume at rank $N$ the unmarked pressure, posterior, and matching inputs of [stopped purity](../stopped-purity.md) and [box purity](../box-purity.md), with the corresponding group and the same numerical transfer criterion. The transfer argument in the latter uses only positivity, its time and spatial symmetries, the common coefficient and the specified physical identification. For another rank any required construction and matching inputs remain assumptions. In particular these inputs must not be inferred just from the lower-rank theory.

Box variant (former §§2–5, open): for the binary table of the two stopped bands with prefix log cross-ratios ω, and $SU(2)$ detectors of probabilities $(1\pm f)/2$, $|f|\le c$, with reference ω⁰: $d_N\le1-\exp\{-2(A_2e^{-\tau\Delta_2}+\eta_2+\mathcal B)^2\}+\varepsilon_{\rm stop}$, $A_2=c^2(\sum_lK_l^2)^{1/2}$, $\mathcal B^2=\sum_{ij}\mathbb E\min(1,|\omega_{ij}-\omega^0_{ij}|/4)^2$. No bound on $\mathcal B$ is known. Equations (2), (4), (8), (14), cited in what remains, are in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/conditional-rank-step.md?plain=1#L36-L189).

## 4. A sufficient interaction estimate on independent histories

Select a distinct positive link on each of the first $r$ large cubes per positive link of the rank-$N$ box, for example the one at the lifted initial vertex and with the same direction. At wrapped faces identify the output **indices** periodically. The input links on the large cubes are ordinary open links. Let $D_l$ be these links in copy $l$, $\mathcal P_l$ every rank-two plaquette incident to $D_l$, and $U^l$ the rank-two fields. Extra independent copies for the second probe scheme in §3 may be included from the start.

Transform Haar $SU(2)$ to its angle law in [the subgroup recursion (17)](subgroup-refills.md). For factor $j$ there, keep both phases and send the uniform Haar variable $u=|b_j|^2$ to $1-(1-u)^{1/(j-1)}$. Write $\Phi(U)$ for the ordered products, one per output link. Define

$$
    V(U)=\sum_{l\le r} b_2\sum_{p\in\mathcal P_l}S_{2,p}(U^l)
                - b_N\sum_{p\in{\rm box}}S_{N,p}(\Phi(U)).         \tag{9}
$$

Multiplication of the independent reference law by $e^V$ cancels every plaquette coupling any selected input link to the others. The unused fields integrate to constants. The product Haar transport and the remaining exponential give exactly the rank-$N$ Wilson law after normalization. The input term includes the incident plaquettes outside the chart, and the second includes every periodic output join.

## 6. A static physical comparison using one two-color coordinate at a time

There is another route which does not use a finite-torus comparison. The input about the rank-$N$ theory is the compact past representation with the two-coordinate cone of [the replica calculation §§7–9,14](slit-replicas.md), including the exterior and pressure hypotheses for that rank. Write $X$ for the closed span in ordinary probability of the compact observations in $t<0$, $\mathcal C$ for its sharp-section range and $\Pi$ for prediction on the full raw section at zero. Then $\Pi X=\mathcal C$, and at a fixed positive physical lag $\tau$

$$
          P_\tau=\Pi_X J_\tau|_X
                     =e^{-\tau H_N}\Pi\ \text{ on }X,            \tag{16}
$$

where $J_\tau$ denotes time reflection about $\tau/2$. The right side uses the inclusion of $\mathcal C$ in $X$. We do not assume any gap for $H_N$.

Choose a physical spatial step $d>0$. Let $S$ translate in $x_1$ by this step, $X_n\subset X$ be the past additionally restricted to $x_1<nd$, $E_n=\Pi_{X_n}$, and $D_n=E_n-E_{n-1}$. Work on the complement of the $S$-invariant vectors. By [NewtonLean §§1–2,10](spatial-reveal.md) the increments there resolve the identity. With the convention $U_\delta=\sum_n e^{in\delta}D_n$, $S U_\delta=e^{-i\delta}U_\delta S$. The cone gives

$$
             0\le P_\tau\le e^{-(\tau/d)|\theta|}                 \tag{17}
$$

at spatial angle $-\pi\le\theta\le\pi$, including the kernel of $\Pi$.

### A lower-rank comparison form with no copy-count multiplier

At each cutoff lift the actual rank-$N$ one-section marginal by (17) of [the subgroup calculation](subgroup-refills.md). The reference measures in the lift are the specified Haar-angle measures. Weight by the true full spatial marginal density at their product, including all its interacting correlations. In any fixed order sample the $r$ rotation layers from their exact successive conditional laws using independent uniforms $u_1,\ldots,u_r$, one block of uniforms per plane. A layer includes the rotations on all its spatial links. Disintegration on finite compact coordinate sets suffices, for example by inverse conditional distribution functions in charts. Denote the resulting map to the section by $\Psi$. This auxiliary draw generates the true section as a marginal. Changing one of the inputs may change every subsequent raw rotation. It is not a Wilson evolution with the earlier group frozen.

For $F\in X$ use the orthogonal differences

$$
    H_l F=
        \mathbb E[(\Pi F)(\Psi)\mid u_{\le l}]
          -\mathbb E[(\Pi F)(\Psi)\mid u_{<l}] .
$$

At finite regulator $\Pi$ is the original conditional expectation. Exact disintegration gives

$$
               \sum_l\|H_lF\|^2
                 =\|\Pi F-\mathbb E F\|^2\le\|F\|^2 .            \tag{18}
$$

The symbol $H_lF$ denotes a martingale difference here, distinct from a Hamiltonian. This identity allows all the earlier colors to modulate the next angular response. It avoids a lower bound on the angle between a large family of overlapping fixed-axis subspaces.

Spatial variant (27), open: under the cone (17) and the stress and charge hypotheses of [spatial reveal §1](spatial-reveal.md), $e^{-\tau\Delta_2}+e^{-\tau\delta/d}+D(\tau,d,\delta)\le q<1$ gives $\Delta_{N,\alpha}\ge-\log q/(2\tau)$. Here $0\le B_\tau\le e^{-\tau\Delta_2}$ is a reference form of independent $SU(2)$ tests on the differences in (18) and D sums norms of spatially separated blocks of $P_\tau-B_\tau$. Their decay (28) is not established. Equation (21), cited in what remains, is in the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/conditional-rank-step.md?plain=1#L231-L341).

## 9. A comparison on the conditional law of just one new color plane

A direct alternative to (21)–(28) uses a matrix of size $r=N(N-1)/2$, independent of the number of spatial links. It permits distinct comparisons after each pair of earlier color observations. The main open input becomes a bound on the mixed part of each new two-coordinate law. The proof uses the actual conditional pressure of the endpoints rather than treating a raw color fiber as a pure lower-rank trajectory.

Take the complete section pair $(X_0,X_\tau)$ at a finite regulator of the returning rank-$N$ torus. Its density relative to the product of its one-section marginals is

$$
     h(x,y)=\frac{Z_N(R)\,k_\tau(x,y)k_{R-\tau}(y,x)}
                        {k_R(x,x)k_R(y,y)} .                     \tag{29}
$$

Here $k$ is the original symmetric transfer kernel in product Haar coordinates, with the same arbitrary per-step scalar throughout and $Z_N(R)=\operatorname{Tr} k_R$. The formula follows by integrating the other links around the two arcs. Pull the two sections back by the same exact one-section QR sampler $x=\Psi(u)$, $y=\Psi(v)$ of §6. The joint density on the two product uniform arrays is $h(\Psi(u),\Psi(v))$, since the auxiliary disintegrations at the two ends are independent once $x,y$ are given. Each complete array has product uniform law separately.

Let $h_{ij}(p,x;q,y)$ be that density integrated over the unexposed suffixes. Here $p=u_{<i}$, $q=v_{<j}$, and $x=u_i,\ y=v_j$ now denote just the two new coordinates. Each coordinate may comprise the full rotation array for its plane. Write $d\nu_{ij}(p,q)=h_{i-1,j-1}(p,q)\,dp\,dq$ and

$$
         L_{ij}^{p,q}(x,y)=h_{ij}(p,x;q,y)/h_{i-1,j-1}(p,q).
$$

Remove its separate one-coordinate parts with respect to the reference probability coordinates:

$$
        \widetilde L=L-\int L(x,y')\,dy'
                       -\int L(x',y)\,dx'+1 .                    \tag{30}
$$

The reference here is uniform on each new coordinate **given its own earlier prefix**. Neither marginal of $L$ given both prefixes has to be uniform. The terms removed in (30) will pair to zero in the martingale experiment.

At each $i,j,p,q$ choose a reference of the following type on the two centered coordinate spaces:

$$
     T_{ij}^{p,q}=\sum_\lambda
        A_\lambda^* \exp(-\tau H^{(2)}_\lambda) B_\lambda ,
       \qquad
     a_{ij}^{p,q}=
        \left\|\sum_\lambda A_\lambda^* A_\lambda\right\|^{1/2}
        \left\|\sum_\lambda B_\lambda^* B_\lambda\right\|^{1/2}.
                                                                    \tag{31}
$$

The two maps into each physical rank-two space have image perpendicular to all its vacua. The spaces may also be products of independent ordinary copies with their sum Hamiltonian. By (1) and Cauchy over $\lambda$, $\|T_{ij}^{p,q}\|\le a_{ij}^{p,q}e^{-\tau\Delta_2}$. For example take orthonormal mean-zero angular contrasts $s_l(x),t_l(y)$ and a finite list of unit rank-two nonvacuum probes $v_l$. The kernel

$$
        \sum_l s_l(x)\overline{t_l(y)}
                         \langle v_l,e^{-\tau H_2}v_l\rangle
$$

has $a_{ij}^{p,q}=1$ by using separate copies in the direct sum. The two angular bases can depend on the previous measurements. This is a fixed list of genuine rank-two two-point tests multiplied by specified angular features. The comparison need not use the same features in every environment. The rank-two vacuum is never conditioned on those environments.

Use any certified upper bound $\varepsilon_{ij}^{p,q}$ on the operator of kernel $\widetilde L_{ij}^{p,q}-T_{ij}^{p,q}$ between the centered coordinate spaces. For finite-rank tests one sufficient bound is the square root of the integral of the squared kernel error in $dx\,dy$. Alternatively, the geometric mean of the largest integrated absolute row and column errors suffices by the Schur test. Both tests are ordinary, normalized new-coordinate integrals. Equation (29) can itself be evaluated by (9) on the returning cube with the same input links as the output indices, including all of its plaquettes. In this case only the endpoints and the prefix integrations must be left open.

For a nonnegative function $c(p,q)$ define $[c]_{ij}$ as any bound for the bilinear pairing $\int c\,f(p)g(q)\,d\nu_{ij}$ for nonnegative unit $L^2$ inputs on the two prefix spaces. Its uniform supremum suffices. Another bound is
$(\operatorname*{ess\,sup}_p\mathbb E[c^2\mid p])^{1/2}$, or the corresponding quantity with $q$ fixed, by Cauchy. These bounds use the true prefix joint law, whose one-sided marginals are product uniforms. Form the nonnegative $r$-by-$r$ matrices

$$
             A_{ij}=[a_{ij}^{p,q}]_{ij},\qquad
             E_{ij}=[\varepsilon_{ij}^{p,q}]_{ij}.
$$

For any centered section readings $f(X_0),g(X_\tau)$ at the regulator one has

$$
       |\mathbb E[\bar f(X_0)g(X_\tau)]|
              \le \|e^{-\tau\Delta_2}A+E\|_{\ell^2\to\ell^2}
                      \|f\|_2\|g\|_2 .                          \tag{32}
$$

Indeed expand both pulled-back functions into the differences of §6. The $i,j$ pairing at given $p,q$ is the integral of
$\overline{H_i f(p,x)}H_jg(q,y)L_{ij}^{p,q}(x,y)$. Each row is centered in its own new coordinate with the earlier prefix fixed. Both subtractions and the added constant in (30) therefore vanish. Apply (31) and the residual bound, then use the prefix comparison on the two conditional row norms. The final Cauchy inequality on the $r$-dimensional vectors of norms uses (18) on each side. This proves (32). If only a specified family of inputs is needed, the conditional residual bounds need only hold on the corresponding new-coordinate rows. For the all-input statement they must hold on the whole centered spaces.

In particular, use one rank-two comparison with $a_{ii}^{p,q}\le1$ on each diagonal and none off the diagonal. Then $A\le I$ in the entrywise sense. One sufficient interaction estimate on **one true temporal lag** is

$$
        \limsup_R\limsup_a\|E\|_{\ell^2\to\ell^2}
                       \le \epsilon <1-e^{-\tau\Delta_2}.          \tag{33}
$$

With $q=e^{-\tau\Delta_2}+\epsilon$, the rank-$N$ one-section squared physical loss at lag $\tau$ is at least $1-q^2$ in the ordered limits, and

$$
         \boxed{\quad \Delta_{N,\alpha}\ge-\log(q)/(2\tau).\quad} \tag{34}
$$

For the stress application use the bounded matched representatives and one-section composition on each fixed depth first, then take the depth limit. The section norm bounds the corresponding physical exponential $e^{-\tau M_*}$. The charge hypothesis transfers $M_*/2$ to each phase. If the bound holds on the complete compact physical representation with its phase identification, (32) gives the energy bound $-\log(q)/\tau$ there directly. A uniform estimate on every raw centered test may be much stronger than the stress application, in particular on mixtures with nontrivial phase labels.

## 10. Explicit rank-by-rank induction

For the step from $k-1$ to $k$ group the rotations inside the final $\operatorname{diag}(1,G_{k-1})$ of [the exact recursion (17)](subgroup-refills.md) into one coordinate. The others are the $k-1$ rotations $R_2,\ldots,R_k$ between the first and successive colors. The reference for the grouped coordinate in (31) may now be a physical pure $SU(k-1)$ system. The other coordinates use pure $SU(2)$. The determinant phases and couplings in the target remain those of $SU(k)$. In particular at the common spacing the leading $b_k/b_{k-1}$ is $k/(k-1)$, and a change of rank requires its own calibrated reference unit. The reference contractions use the physical units defined in §1.

Suppose that $\delta_2>0$ is a certified rank-two lower gap. At every higher rank assume the stated unmarked construction, matched section, stress and charge inputs. Use only independently tested nonvacuum vectors in the certified physical sectors of the lower ranks. At stage $k$, set

$$
    \delta=\min(\delta_2,\delta_{k-1}),\qquad
    \tau_k=\frac{\log2}{\delta}.
$$

One can round the lag upwards to a slightly larger fixed admissible length if necessary, with the corresponding change in the final denominator. Use the $k$-by-$k$ residual matrix (32) at that lag, with the two sets of diagonal references just described, each of embedding norm at most one. Assume
$\limsup_R\limsup_a\|E^{(k)}\|\le1/4$.
For example it suffices to bound both the maximum row sum and maximum column sum by $1/4$, which can be checked with the conditional errors after the one-end subtractions (30). Then the diagonal comparison costs at most $1/2$, and (32)–(34) imply

$$
        \delta_k=\frac{\log(4/3)}{2\log 2}\,\delta,\qquad
        \boxed{\quad\Delta_{N,\alpha}\ge
             \left(\frac{\log(4/3)}{2\log 2}\right)^{N-2}
                           \delta_2 .\quad}                       \tag{35}
$$

This is a conditional induction with one fixed-lag test at each rank. If one uses all $N(N-1)/2$ independent rank-two inputs in a single step and their error matrix has the same bound, only one factor $\log(4/3)/(2\log2)$ is needed. The grouped version trades the matrix size for the successive loss of constants. The phase and center sectors are retained unless a separate physical argument justifies dropping one.

The hypothesis demands estimates on one-plane responses in fluctuating backgrounds. It is not guaranteed by generation of the group by adjacent $SU(2)$'s or by an ordinary rank-two gap. In particular with zero reference maps (32) would merely test the entire dependence of the new angular coordinates directly. A useful induction must estimate the *remaining* interactions for nonzero matched probes. The alternative finite-box criterion (14) uses one-sided insertion effects and a finite number of angular measurements instead of the all-input hypothesis of (33).

## 11. Induction with a bounded comparison cost, without a small matrix hypothesis

The following alternative to §10 permits large comparison constants. It uses two successive conditional-variance decompositions. The expense is a product over a fixed number of color layers. The number of fine sites and the number of angular bins do not appear in that product.

Retain the actual aligned pair of sections and the ordered coordinates of §9. The next assertion concerns *ordinary* conditional probabilities of two coordinates at fixed earlier values, so it can also be used before any transport to uniforms. Let $\mu_{ij}^{p,q}$ be the true probability of the two new angular layers $u_i,v_j$ given $u_{<i}=p,v_{<j}=q$. In the uniform coordinates its density is $L_{ij}^{p,q}$ before the centering (30). Use its own two conditional marginals when taking conditional correlations.

Suppose that, for almost every such environment, functions of just those two new layers have maximal correlation at most $\rho_{ij}<1$, with the same bound on the physical tails. Maximal correlation is the supremum of the absolute centered pairing of two functions with unit variance on the respective sides. A sufficient condition for these constants in terms of pure lower-rank probes and the action weights is given below. Then for an arbitrary centered section reading $f$,

$$
     \mathbb E\operatorname{Var}(f(X_0)\mid X_\tau)
       \ge \prod_{i,j}(1-\rho_{ij}^2)\ \|f\|^2.                  \tag{36}
$$

To prove this fix $j$ and a prefix $q$ on the second side. For a test $g(v_j)$, successively reveal $u_i$ while keeping $q$ known. At step $i$, conditional on both prefixes, the variance of the new conditional mean is at most $\rho_{ij}^2$ times the current conditional variance of $g$. This is the projection formulation of maximal correlation. The mean remaining variance is therefore at least $1-\rho_{ij}^2$ times its previous value.

It follows that, at this fixed $q$, the squared maximal correlation between the **whole** first arm and $v_j$ is at most $1-\prod_i(1-\rho_{ij}^2)$. By adjointness this bound also holds when predicting functions of the first arm from $v_j$. Now reveal the second arm in order for the target $f$. The mean remaining variance at step $j$ is at least $\prod_i(1-\rho_{ij}^2)$ times its preceding value. This proves (36), since the auxiliary lift at the opposite end is independent of $f$ conditional on the actual section there. The proof does not commute two conditional projections through one another.

### A direct comparison with ordinary rank-two physics

At each pair of earlier values use any joint probability $R_{ij}^{p,q}$ obtained by **separate** endpoint channels from independent physical lower-rank vacuum systems at lag $\tau$. Use only detectors for which the centered Hilbert test spaces have the lower-rank gap. For instance, a finite binary detector of §3 with exact signed correlation $\alpha$ has centered singular value $|\alpha|$. Products of independent such pairs have centered norm at most their largest one by expansion in centered product functions. Adding fresh independent random numbers at the endpoints and applying separate probability kernels can only lower this norm. A whole ordinary rank-two compact physical section is also allowed when the hypothesis holds on that whole centered space. The endpoint channels may depend on $p,q$, which in this comparison are prescribed parameters. They do not reweight the lower-rank vacuum. Call the resulting reference bound $r_{ij}<1$, usually $e^{-\tau\delta}$ for the applicable lower gap $\delta$. At the cutoff stage one may use the limiting comparison probabilities themselves as references.

The reference may have the actual two one-end marginals by separate transports. For example send the sign outcome and independent uniforms at each end into the desired conditional angular law by partitioning it into cells of the prescribed sign probabilities, then sampling inside each cell. The corresponding relative density and its ratios are now specified. Which partitions give a useful comparison is a physical question about the angular responses.

One sufficient action comparison is

$$
 \operatorname{osc}\log \frac{d\mu_{ij}^{p,q}}{dR_{ij}^{p,q}}
       \le L_{ij}<\infty                                         \tag{37}
$$

uniformly over the indicated environments and cutoff tails. Here the two measures must be equivalent. This is a relative *oscillation*, so a common normalization cancels. In the coordinates of §9 one may use the ratio of $h_{ij}(p,x;q,y)$ to the reference density as a function of $x,y$, without the denominator $h_{i-1,j-1}$. The two one-end marginals need not coincide for this version. Let the density lie between $m$ and $M$, $m/M\ge e^{-L_{ij}}$. For arbitrary $\phi,\psi$ on the two coordinates,

$$
 \begin{split}
 \mathbb E_\mu|\phi-\psi|^2
   &\ge m\,\mathbb E_R|\phi-\psi|^2\\
   &\ge m(1-r_{ij})(\operatorname{Var}_R\phi+\operatorname{Var}_R\psi)\\
   &\ge e^{-L_{ij}}(1-r_{ij})
                     (\operatorname{Var}_\mu\phi+\operatorname{Var}_\mu\psi).
 \end{split}
$$

The middle line follows by expanding the centered pairing and retaining the nonnegative square of the mean difference. The last uses the infimum over constants. Thus one may take

$$
               \rho_{ij}=1-e^{-L_{ij}}(1-r_{ij}).                \tag{38}
$$

If the one-end marginals agree, it is enough to have $\mu_{ij}^{p,q}\ge c_{ij} R_{ij}^{p,q}$, with $c_{ij}>0$ in place of $e^{-L_{ij}}$. This only uses a lower bound and allows other singular contributions. The action comparison is an extra input. Even a single physical spatial layer has a diverging number of fine coordinates, so a separate positive bound at each regulator is insufficient.

### The resulting induction

For the $k$-coordinate ordering of §10 use independent physical $SU(k-1)$ tests for the grouped coordinate and $SU(2)$ tests for the other rotations. Cross-coordinate references may use independent endpoint draws, giving $r_{ij}=0$ when the two lower-rank copies are distinct. At $\tau_k=\log(2)/\delta$ all reference bounds may conservatively be taken as $1/2$. Suppose (37) holds with any finite common bound $L_k$ at this one lag. Put

$$
     \eta_k=\tfrac12 e^{-L_k},\qquad
     d_k=[\eta_k(2-\eta_k)]^{k^2}.
$$

Equation (36) gives an actual physical one-section squared loss of at least $d_k$. With the same compact prediction, matching and charge inputs as (34),

$$
       \boxed{\quad \delta_k=
           -\frac{\log(1-d_k)}{4\tau_k}>0,\qquad
                  \Delta_{k,\alpha}\ge\delta_k.\quad}              \tag{39}
$$

Indeed the one-section contraction is at most $\sqrt{1-d_k}$, since the lost variance is the difference of the squared norms. The stress edge is at least $-\log(1-d_k)/(2\tau_k)$ by its physical spectral representation. This explains the two factors of two in (39). Use any sufficiently large fixed admissible lag if exact matching to $\log(2)/\delta$ is unavailable. At the next step use the certified lower bound in the chosen physical units. Alternatively use the direct all-$SU(2)$ ordering with exponent $r^2$ in place of $k^2$.

The product in (36) may be very small at high rank. Its purpose is to require no perturbatively small error and no assumption on a continuous path of intermediate gaps. A finite, rank-dependent but mesh- and volume-uniform comparison at each step suffices. The construction alone gives no such uniformity.

## 12. A comparison requiring only two binary observables in each conditional pair

There is a version of (39) that allows arbitrarily large density ratios inside angular cells. Use reference pairs with exactly the same one-end marginals as the conditioned angular coordinates. For any two events $A,B$ on the new coordinates, write $\mu_{11}=\mu(A,B)$, $\mu_{10}=\mu(A,B^c)$, and so forth, and likewise for the reference. Put $c_\mu=\mu_{01}+\mu_{10}$, $c_R=R_{01}+R_{10}$. Suppose only when $c_\mu<c_R$ that

$$
    \log\frac{\mu_{11}\mu_{00}}{\mu_{10}\mu_{01}}
          -\log\frac{R_{11}R_{00}}{R_{10}R_{01}}
                       \le 2L_{ij}.                              \tag{40}
$$

Use the cross-multiplied inequality at zero masses. It is enough to check events with $0<(\mu(A)+\mu(B))/2\le1/2$ by simultaneous complementation. This test is one-sided and concerns integrated probabilities. It needs all event pairs, including rare choices, for the all-input conclusion. It is separate from the finite stopped table of §5.

At fixed marginals a smaller crossing probability increases both diagonal entries. Equation (40) therefore gives
$\mu_{10}\mu_{01}\ge e^{-2L_{ij}}R_{10}R_{01}$.
The difference $\mu_{10}-\mu_{01}$ is fixed by the marginals, so $c_\mu\ge e^{-L_{ij}}c_R$. For the reference alternating Markov walk between the two spaces, the set $A\sqcup B$ has stationary mass $p=(\mu(A)+\mu(B))/2$. Its outward flow is $c_R/2$, at least $(1-r_{ij})p(1-p)$ by the reference correlation bound. Indeed on the two centered spaces the alternating walk has the conditional operator and its adjoint in the off-diagonal positions, while the difference of the two constant functions has eigenvalue $-1$.

It follows that the conductance of the actual alternating walk is at least $\Phi=e^{-L_{ij}}(1-r_{ij})/2$. For completeness take a nonnegative function $g$ supported on a set of stationary mass at most $1/2$. Integrate the conductance inequality over the levels of $g^2$ and apply Cauchy with the symmetric stationary edge law $dJ$. This gives

$$
     \Phi\|g\|^2
       \le \tfrac12\int |g(x)^2-g(y)^2|\,dJ
       \le \big(2\,\mathcal E(g)\big)^{1/2}\|g\|,\qquad
     \mathcal E(g)=\tfrac12\int|g(x)-g(y)|^2\,dJ .
$$

Apply this to the two parts about a median of an arbitrary real function. Their energies sum to at most the original energy and their squared norms sum to at least the variance. Thus the gap is at least $\Phi^2/2$. Applying the block form of the alternating walk again,

$$
           \rho_{ij}\le 1-\tfrac18 e^{-2L_{ij}}(1-r_{ij})^2 .     \tag{41}
$$

Use the corresponding $1-\rho_{ij}$ in (36)–(39). The binary tests in (40) can be computed as ratios of four constrained integrals by (9) with the earlier coordinate pins integrated according to the true joint law. A fixed-angle or fixed-loop bound alone would not be sufficient. One must still estimate the response on the two arbitrary angular events at those pins.

## 13. A one-layer test with clipped likelihoods on the measured stress

This version allows the two rank laws to differ arbitrarily on some events. It only needs the measured directions of one starting target and gives an explicit cost for the lost part of the lower-rank comparison.

Use the actual prefix laws of §11 at one physical lag. For a centered normalized target $f=f(X_0)$, write

$$
 \begin{split}
      g_j&=\mathbb E[f\mid v_{\le j}]
                      -\mathbb E[f\mid v_{<j}],\\
      a_{ij}&=g_j-\mathbb E[g_j\mid p,q],\qquad
      b_{ij}=\mathbb E[a_{ij}\mid p,q,u_i],\\
      d_{ij}&=\mathbb E|a_{ij}|^2,\qquad
      d_{i+1,j}=\mathbb E|a_{ij}-b_{ij}|^2 .
 \end{split}                                                     \tag{42}
$$

The last equality follows by nesting, defining $d_{r+1,j}$ in the same way after the final layer. In particular $d_{1j}=\|g_j\|^2$. At each prefix $a_{ij}$ is a centered function of the new second-side coordinate and $b_{ij}$ a centered function of the new first-side coordinate. They need no a priori pointwise bounds.

Choose a lower-rank comparison $R_{ij}^{p,q}$ with the actual two separate conditional marginals as in §11. Let $0<\lambda_{ij}\le1$ and define the bad set as the part where the density of the absolutely continuous component of $\mu_{ij}^{p,q}$ relative to $R_{ij}^{p,q}$ is less than $\lambda_{ij}$. Write $W_{ij}=|a_{ij}|^2+|b_{ij}|^2$. Set

$$
        \beta_{ij}=
       \frac{\int d\nu_{ij}\int W_{ij}\mathbf1_{\rm bad}\,
                                      dR_{ij}^{p,q}}
            {\int d\nu_{ij}\int W_{ij}\,dR_{ij}^{p,q}} .          \tag{43}
$$

Use zero when the denominator vanishes. The weight of each endpoint is multiplied only by the conditional reference probability of a bad partner, before integration over the physical prefix. For instance, an all-input sufficient bound on $\beta_{ij}$ is the larger of the two essential suprema of these conditional probabilities over the endpoints and prefixes. In (43) the average is allowed instead. A bound on the unweighted probability of some rare bad prefixes would not justify dropping them for an unbounded normalized probe.

Let $r_{ij}<1$ bound the reference correlation and assume $\beta_{ij}\le\bar\beta_{ij}<(1-r_{ij})/2$. Put $c_{ij}=\lambda_{ij}(1-r_{ij}-2\bar\beta_{ij})$. Comparison of the two squared differences gives

$$
  d_{i+1,j}\ge c_{ij}(2d_{ij}-d_{i+1,j}),\qquad
  d_{r+1,j}\ge d_{1j}\prod_i \frac{2c_{ij}}{1+c_{ij}} .          \tag{44}
$$

Indeed under $R$ the mean square of $a-b$ is at least $(1-r_{ij})$ times the mean of $W_{ij}$, by the common conditional marginals and the reference gap. On bad partners charge at most $2W_{ij}$. On the good set the actual law dominates the reference with coefficient $\lambda_{ij}$. Finally the common-marginal weight has mean $2d_{ij}-d_{i+1,j}$ by projection. These steps prove the first inequality and iteration proves the second.

For the second pass put $D_j=\mathbb E\operatorname{Var}(f\mid v_{<j})$. By projection,

$$
 \|g_j\|^2
   =\left\langle \mathbb E[g_j\mid u,v_{<j}],
                     f-\mathbb E[f\mid v_{<j}]\right\rangle
   \le \sqrt{\|g_j\|^2-d_{r+1,j}}\sqrt{D_j}.
$$

Apply (44), divide when $\|g_j\|>0$, and use $D_{j+1}=D_j-\|g_j\|^2$. This proves the fixed-target lower bound

$$
 \boxed{\quad
     \mathbb E\operatorname{Var}(f(X_0)\mid X_\tau)
              \ge \prod_{i,j}\frac{2c_{ij}}{1+c_{ij}} .
       \quad}                                                     \tag{45}
$$

The result needs no assertion about a maximally correlated mode other than the two measured rows of (42). For example take $\tau_k$ as in §11, and common $\lambda_k>0$ and $\bar\beta_{ij}\le1/8$ in all nonzero directions on the relevant stress sequence. Then $r_{ij}\le1/2$, and (45) yields the induction (39) with

$$
                    d_k=\left(\frac{2\lambda_k}{4+\lambda_k}
                            \right)^{k^2}>0 .                     \tag{46}
$$

On this route the measured-target hypothesis must hold at each rank along an unbounded sequence of preparation depths, with the same constants on the ordered physical limits. Norm limits of bounded preparations are sufficient if the inequality is first obtained on the approximants with uniform slack. The target may be a stress difference. The rank-two inputs remain ordinary physical vacuum tests. In all versions $\tau_k$ is fixed at the rank step before testing the large-depth sequence. No uniformity as the rank itself goes to infinity is used.

## 14. A finite reverse entropy suffices on two measured scalar readings

There is a useful sufficient condition with no uniform bound on the density ratios and no prescribed small interaction constant. Use the same $a_{ij}, b_{ij}, W_{ij}$ as in §13. At every earlier prefix map the pair of new coordinates to the two scalar values $(a_{ij},b_{ij})$. Take the pushforwards of the actual pair law and the transported lower-rank pair law. Equivalently transport just the two measured scalar marginals using the separate reference channels. The latter experiment need not include the microscopic variables orthogonal to the measured values. In either version keep the joint prefix law $d\nu_{ij}$ unchanged. Denote the two resulting probabilities including the prefix by $\mu,R$. Their separate one-end laws including the prefix agree.

For nonzero denominator let $Z=\mathbb E_R W_{ij}=\mathbb E_\mu W_{ij}=2d_{ij}-d_{i+1,j}$. Define

$$
    d\widehat R= W_{ij}\,dR/Z,\qquad
    d\widehat\mu= W_{ij}\,d\mu/Z,\qquad
    C_{ij}=D_{\rm KL}(\widehat R\Vert\widehat\mu).                \tag{47}
$$

The direction of the entropy is important. By the chain rule, writing $a,b$ for the two scalar values and suppressing the prefix in the conditional probabilities, it is enough to bound

$$
 \frac{1}{Z}\left[
   \mathbb E_{p,q,a}|a|^2
          D_{\rm KL}\big(R(db\mid a)\Vert\mu(db\mid a)\big)
   +\mathbb E_{p,q,b}|b|^2
          D_{\rm KL}\big(R(da\mid b)\Vert\mu(da\mid b)\big)
                    \right].                                   \tag{48}
$$

In fact this equals (47) for the scalar laws by cancellation of the common weight and the two common marginals. A bound for the full coordinate conditionals also suffices by data processing.

Apply the same randomized binary test to both weighted laws, with probability of a positive reading $|a-b|^2/(2W_{ij})$, set to zero at zero weight. This number is between zero and one. Under $\widehat R$ its mean $u$ is at least $(1-r_{ij})/2$ by the reference bound. Under $\widehat\mu$ the mean is $v=d_{i+1,j}/(2Z)$. The log-sum inequality gives

$$
       C_{ij}\ge u\log(1/v)-\log2 ,
$$

using the upper bound $\log2$ for the entropy of one bit. Thus

$$
  d_{i+1,j}\ge c_{ij}(2d_{ij}-d_{i+1,j}),\qquad
  c_{ij}=2\exp[-2(C_{ij}+\log2)/(1-r_{ij})].                     \tag{49}
$$

When $d_{ij}=0$ the inequality already holds. Repeat the two passes in §13. At the rank step of §11, with reference bound $1/2$, the sole extra quantitative hypothesis can therefore be

$$
       C_{ij}\le C_k<\infty
$$

on the nonzero measured rows, uniformly on the same ordered extraction and unbounded sequence of preparation depths. No cutoff or volume dependence is allowed in $C_k$. This gives

$$
  \boxed{\quad
     \delta_k=
       -\frac{1}{4\tau_k}
        \log\!\left[1-\left(\frac{2}{8 e^{4C_k}+1}\right)^{k^2}\right]
        >0 .\quad}                                              \tag{50}
$$

The condition only concerns a finite number of two-color comparisons per preparation. It does not impose a lower spectrum bound on any conditioned history. The reference law, the earlier pin distribution and the measured row weights are all needed. Forward area information for a compact detector is not the reverse entropy in (47).

## 15. Removing the normalization by small angular row masses

In (48) one may instead bound the **numerator** by a constant $C$ uniform over the chosen normalized stress sequence and the finite list of angular indices. This is weaker than bounding (47) when an intermediate row has small mass. Assume the lag is chosen so that $r_{ij}\le1/2$. Since $Z\ge d_{ij}$, the binary test of §14 gives

$$
       d_{i+1,j}\ge \theta(d_{ij}),\qquad
       \theta(x)=\tfrac18 x\,e^{-4C/x}\quad(x>0),\qquad
       \theta(0)=0 .                                             \tag{51}
$$

Indeed $v\ge\exp[-4(C/Z+\log2)]$ there and $d_{i+1,j}=2Zv$. The function $\theta$ is increasing. For the second pass put $b_j=\|g_j\|^2=d_{1j}$. If $b_j<D_j/2$, then $D_{j+1}\ge D_j/2$. Otherwise the last Cauchy estimate of §13 gives $D_{j+1}\ge d_{r+1,j}D_j/b_j\ge d_{r+1,j}$. Therefore

$$
          D_{j+1}\ge \Theta(D_j),\qquad
          \Theta(x)=\theta^{\circ r}(x/2),\qquad
          D_{r+1}\ge\Theta^{\circ r}(1)>0 .                       \tag{52}
$$

Here a superscript $\circ r$ means $r$ successive applications. With $r=k$ in the grouped rank step, use $d_k=\Theta^{\circ k}(1)$ in (39). This number may be extremely small, but is independent of the preparation depth, number of spatial sites and cutoff. The same calculation works with row-dependent upper bounds by taking a maximum over the finite rank list.

### An alternative with ordinary relative entropy

Suppose instead the family of squared normalized starting readings is uniformly integrable along the chosen late sequence on the physical tails. Assume a uniformly finite ordinary reverse entropy $D_{\rm KL}(R\Vert\mu)$ for the unweighted scalar pair laws **including their earlier prefixes**. These two hypotheses also suffice. Neither is asserted by the rank-two gap.

To see this, conditional expectations of the starting readings have uniformly integrable squares. Indeed first clip the original reading at a common height with arbitrarily small second-norm cost, then use contraction and the same bound on the clipped conditional mean. The finite sums and subtractions in (42) preserve this property, and the two separate marginals under $R$ agree with those under $\mu$. Thus the family $W_{ij}$ is uniformly integrable under $R$. For $0<\lambda<1$, the actual mass of the bad set in §13 is at most $\lambda$ times its reference mass. Applying data processing to the indicator gives

$$
      R({\rm bad})\le
          \frac{D_{\rm KL}(R\Vert\mu)+\log 2}{\log(1/\lambda)} .   \tag{53}
$$

Hence $\int W_{ij}\mathbf1_{\rm bad}\,dR$ goes uniformly to zero as $\lambda\downarrow0$.

On any putative sequence with total prediction loss going to zero, pass to limits of the finitely many $b_j,D_j,d_{ij}$. Choose the last second-side index $j$ with positive limiting $b_j$. Then $D_{j+1}\to0$, while $D_j$ has a positive limit. By the Cauchy inequality of §13, $d_{r+1,j}\to0$. Since $d_{1j}=b_j$, some $i$ has $d_{ij}$ tending to a positive number and $d_{i+1,j}\to0$.

For this particular pair $Z\ge d_{ij}$ stays bounded below. Equation (53) gives $\bar\beta_{ij}<1/8$ at some fixed $\lambda>0$. Equation (44) contradicts $d_{i+1,j}\to0$. Thus the liminf loss on that sequence is positive. No entropy estimate on the whole pair of raw spatial sections entered.

The same argument identifies a necessary obstruction even without uniform integrability. A zero-edge branch requires **one** conditional pair with nonvanishing ordinary squared norm such that almost all of the lower-rank contrast energy $|a-b|^2\,dR$ is carried on pairs suppressed by the $SU(k)$ likelihood. Indeed the total of this energy is at least $Z/2$, but its mass where $d\mu/dR\ge\lambda$ is at most $d_{i+1,j}/\lambda$, for each fixed $\lambda>0$. Thus the weighted reverse entropy obstruction must occur on a row of positive mass. It cannot be attributed solely to dividing by an arbitrarily small intermediate row variance.

Force variant (57), open: with Haar $SU(2)$ seeds the centered residual of §9 is at most $\tfrac23$ of the operator norm Λ of its mixed endpoint derivative, so row and column sums of $[\Lambda_{ij}^{p,q}]$ at most $3/8$ imply (35). On each Wilson arc $D_AD_B\log k_s=\operatorname{Cov}_{\rm arc}(J_A,J_B)$. For the marked force see [rank spectrum §5](../rank-spectrum.md).

## 17. Check of the entropy direction and the row transport


A small total variation error alone cannot transfer the logarithmic test. For a finite example let $R$ be independent fair signs $a$ and $b/c$, and let $\mu$ have the same marginals with probability $1-\epsilon$ of equal signs, $c=1-2\epsilon>0$. Under $\mu$, $b=\mathbb E[a\mid b]$, so this is a genuine pair of the form used above. Removing the disagreeing signs costs only $\epsilon$ in variation, yet makes the reverse comparison to a reference charging both possibilities singular. Even before deletion the reverse entropy diverges as $\epsilon\downarrow0$. Here the weight $W=1+c^2$ is constant. Thus a replacement of an ensemble by a nearby one should be made in a bounded loss estimate, or by proving domination in the needed direction. One cannot subtract two approximate logarithms on an arbitrarily unlikely row.

## 18. What bounded center components remove in the rank comparison

Use the lead Codex analysis’s [bounded-diameter construction §§11.1–11.3](../center-reconstruction.md) on an even periodic four-box at rank $k$. Write $A_e$ for the projective links and $v$ for the corrected center plaquette labels relative to fixed lifts of $A$. First use the ordinary untwisted probability, with all six periods fixed to zero. Write $G$ for retention of the marked assignment in the subsum defining the local weight $W(A)$ of that note. Thus

$$
       \Pr(G^c)\le\epsilon=C_k V(1+b)^C e^{-12c_k b},\qquad
                c_k=k\sin^2(\pi/k).                              \tag{58}
$$

Conditional on $G,A$, the nonforced labels are drawn independently on components of diameter at most 20 in face adjacency. All admissible choices have common periods. The whole law here includes the sector selector; the product of the local weights alone would sum over sectors.

Take two full spatial sections a fixed positive time apart, with the other arc also having positive clearance. A bounded reading on one section is called neutral here if it is invariant under spatial vertex gauges and all three flat center shifts on that section. Its value is determined by the projective spatial links and the labels $v$ on the spatial faces there. Indeed the ratio of any two lifts with these same data is a closed center one-cochain on the three-torus. It is the product of a vertex coboundary and three period shifts. This remains true for a collection of readings which together use the **entire** section.

Use the projective collars $\mathcal A,\mathcal B$ of the two sections, each with a fixed sufficiently large native half-width, for example 200 lattice spacings for the radius-100 convention of that construction. At fine mesh, all center components meeting one section are disjoint from those meeting the other. The conditional kernels assigning the labels at one section use only its own collar, since the incident cubes, component membership tests, and all their weights fit inside it.

Consequently, on the retained law the two neutral measurement arrays are obtained by **separate probability kernels** from the two collars. The corresponding whole-section approximation is recorded in [center reconstruction §12.5](../center-reconstruction.md#125-whole-sections-at-positive-separation) and applied to scalar tests in [scalar comparison §12](scalar-comparison.md). Here the exact §11 subsum permits the loss inequality (59) directly. The same holds for any fixed number of mutually separated sections. The number of faces on a section produces no further union bound because (58) already controls the full assignment. This argument works at rank two even though exact simultaneous recovery of the individual lift choices there can fail.

In (36) or (42)–(45) use a Haar angular lift of each projective collar, followed last by one independent private seed per endpoint to generate its center observations. Such a lift is obtained by projecting the ordered product of (17) of [the exact subgroup calculation](subgroup-refills.md) to $PSU(k)$ and disintegrating with respect to the actual retained marginal. There is no need to divide by a density on rejected fields. Use the same grouping of color planes, with the time links of the collar included. The two private seeds are independent of all the projective coordinates and of one another. Every conditional pair in which at least one new variable is a seed has maximal correlation zero at each actual earlier prefix. One may use the product reference there, making the corresponding scalar reverse entropy **exactly zero**. Equivalently, for such an index $b_{ij}=0$ in (42), and the ratio of successive row energies is one whenever it is defined. The multiplicative cost for these indices in the true loss bound is one, even if a generic lower estimate such as (49) would give less.

This proves a precise part of the mixed comparison. Only the projective angular pairs need a nontrivial estimate. For these pairs the support, the interacting marginal and its periods still matter. The construction is at a fixed native collar, not a proof of a Markov property for a continuum section. Nor is the lift replaced by a deterministic label at ranks where that would be unjustified.

### Passing the loss back to the original Wilson experiment

Let $f$ be a bounded neutral first-section reading and let $Y$ denote the whole second raw section. Its actual conditional mean given $Y$ is neutral there by equivariance under spatial gauge changes and **common** flat spatial shifts applied at every time. Thus the original least-squares infimum can be taken over just neutral estimates $g(Y)$. With $\widehat\mu=\mu(\,\cdot\mid G)$ for this paragraph and $\xi,\eta$ the two private seeds,

$$
 \begin{split}
   \mathbb E_\mu\operatorname{Var}_\mu(f\mid Y)
     &= \inf_{g\ {\rm neutral}}\mathbb E_\mu |f-g|^2\\
     &\ge (1-\epsilon)
               \inf_{g\ {\rm neutral}}\mathbb E_{\widehat\mu}|f-g|^2\\
     &\ge (1-\epsilon)
             \mathbb E_{\widehat\mu}
                   \operatorname{Var}_{\widehat\mu}
                  \big(f(\mathcal A,\xi)\mid \mathcal B,\eta\big).
 \end{split}                                                     \tag{59}
$$

The last line uses the joint coupling of all neutral observations. The infimum is over a larger observation when the full second collar and its seed are supplied. The reduction can therefore be used **before** computing the angular row projections and entropy costs. If the reduced comparison yields a positive fractional loss, its denominator is the retained variance of the first measurement. At fixed bounded $f$ this variance differs from its original value by $O(\epsilon\|f\|_\infty^2)$, as is seen by taking the infimum over bounded constants. Bounded norm approximation after the physical limits at each fixed preparation suffices for the matched stress. In particular no passage of a reverse entropy through a total variation estimate has been used.

## 19. The whole neutral spectrum from two projective collars

There is a stronger two-sided statement on the fixed physical box $T,2T,2T,2T$. Work at magnetic period zero. Let $K$ be the original one-step spatial transfer, $P_0$ the orthogonal average of its three commuting spatial center shifts, and $\bar K=KP_0$. This notation includes the full finite shift group of order $k^3$. Use [neutral bridge §1](../neutral-bridge.md) for the temporal sheet convention. The positive Perron vector is invariant, $\bar K$ has a pointwise positive kernel, and its nonzero spectrum is the neutral spectrum. In particular this is a genuine normalized transfer experiment in one time orientation.

An equivalent path realization chooses a uniform spatial flat center shift on the positive kinetic step into each layer, then integrates all raw variables with these modified plaquette weights. The shifts are independent under the reference sum, before reweighting. Multiplying tangential spatial links on successive layers by flat cocycles moves all the twists to a single join, with net temporal twist the sum of the step labels. It preserves all projective links. Thus the projective marginal is that of the positive mixture with all temporal twists and magnetic periods zero. In [center reconstruction (30),(32)](../center-reconstruction.md) the retained law of this projective field is the normalized $W(A)\mathbf1_{m(A)=0}$, with $m(A)$ the three magnetic periods. There is no additional factor $k^{-3}$ in its purity. The omission probability is at most $\epsilon_0=O_k(\epsilon)$ by the absolute error for each temporal twist, since the mixture keeps at least $k^{-3}$ times the untwisted partition integral.

The new ingredient is that **all** the raw links on two selected spatial layers can be drawn by separate kernels in this experiment, up to that error. Given the full projective field and the corrected face data, a flat spatial cut on just one layer can be changed arbitrarily by compensating in the two incident step twists.

Vertex center gauges on that layer act on the adjacent time links as well and also preserve these data. These transformations preserve the augmented measure and act transitively and independently on the two fibers of the spatial link lifts with the prescribed spatial face labels. The resulting conditional law of the two section lifts is the product of the uniform laws on those two fibers. Draw the spatial face labels from their independent components as in §18, then draw the two separate uniform lifts. This argument uses the actual projected step kernel. In the unmodified action with no sum over step twists, the two relative spatial flat labels could be correlated.

Let $P$ denote the joint law of the full spatial sections at zero and $\ell=T/2$ in the projected-step experiment. Let $Q$ be the joint law of their two projective collars of native half-width 200 under the retained positive projective measure just specified. Write $H_j$ for the cyclic affinity in [stopped purity (1)](../stopped-purity.md), $j\ge2$. Use $r=O(a)$ covering those collars in physical time with a few extra native steps to include endpoints. Then

$$
  H_j(P)-16j(r/\ell)\log \bar Z(\ell/2)-2\sqrt{2j\epsilon_0}
       \ \le\ H_j(Q)\
       \le\ H_j(P)+2\sqrt{2j\epsilon_0},                          \tag{60}
$$

where $\bar Z$ is the Perron-normalized trace of $\bar K$. The upper bound follows from the just-proved independent lift kernels and data processing. For the lower bound observe the two entire augmented bands first. Their cyclic affinity has the bound in [stopped purity (4)](../stopped-purity.md), since the open arm proof there uses positivity, the Perron normalization and the normalized conditional law of the extra step variables given consecutive spatial slices. In this application those variables include the sheet choice. The same conditional factors occur in each pairing, so the proof applies verbatim.

Dropping all but the projective links in the collars is a separate channel on each band. In both comparisons the total variation error changes the affinity by at most $2\sqrt{2j\epsilon_0}$ by coupling the $j$ copies, then comparing square roots in $L^2$. The trace $\bar Z(\ell/2)$ is at most the ordinary one by projection, uniformly bounded at fixed size by [stopped purity (6)](../stopped-purity.md) under its pressure hypothesis. Thus the errors in (60) vanish in the ordered limits.

In particular $H_j(P)=\bar Z(jT)/\bar Z(T)^j$. The decreasing squared singular values of the entrywise square root of the collar density recover the full neutral thermal probabilities in $\ell^1$. Indeed the latter have uniformly bounded sum of square roots, at most $\bar Z(T/2)$, so their tails are uniformly small. Take a simultaneous subsequence of coordinate limits. By (60) the two lists have equal power sums for every $j\ge2$, as both lists have entries bounded by $1/i$ at index $i$. These determine all positive entries with multiplicity by successively taking high roots and removing the leading mass. The full list has limiting sum one, so equality of coordinate limits upgrades to $\ell^1$ convergence. This result uses no independent positivity assumption about a transfer constructed directly from the truncated projective action.

At $SU(3)$ an implication for the physical gap requires the **additional** matched-sector comparison of [neutral bridge §4 (6)](../neutral-bridge.md). For example $1-H_2(Q)\le1/100$ in the limit and matched-flux excess at most $1/50$ on the same box suffice. In terms of the single positive projective measure of [the companion calculation (30)](projective-collars.md), it suffices to bound the one-axis matched ratio by $1/(50\cdot26)$, since the excess is at most 26 times that ratio.

The neutral transfer alone is not symmetric under permutations of the time and space axes. Thus the additional term cannot be dropped from the enlargement test. Nor does (60) assert a small numerical value for the neutral deficit. It permits (4)–(8) on the projective collar measurement, with quantization if needed. The number of microscopic collar links diverges, unlike the finite stopped measurement of §2.

## 20. A separator comparison on the remaining projective degrees of freedom

Use the positive retained ordinary law with all six periods fixed, or the positive neutral transfer law with the three magnetic periods fixed. The following construction uses the finite interaction range in a second way. In the two complementary time intervals separating $\mathcal A,\mathcal B$ choose two intervening projective layers thickened by more than twice that range. Take their union as a separating array. At a fixed positive time gap both insertions fit on the fine tails. Each factor of $W(A)$, including the local acceptance tests, involves at most one of the two remaining open arcs once that array is given.

The period restriction needs separate attention. A local representative $v^*(A)$ of the corrected face data is obtained by a deterministic choice in each ambiguity component. All choices have the same periods by [center reconstruction §11.2](../center-reconstruction.md). Read the magnetic periods on one spatial surface inside a separating layer. For each required temporal period, choose a fixed two-torus representative with one temporal direction. Split its sum of $v^*$ into the part associated with one open arc and the rest. The buffer in the separating array permits assigning each summand to just one arc or the separating array, according to its support. Record the three partial sums on the first arc when the temporal periods are fixed. The required sums on the second arc are then fixed separately, so the resulting constraints preserve conditional independence. No partial temporal sums are needed in the neutral projected experiment.

Fix both earlier angular prefixes at their actual values. Each fixes observations only on one side, with the local auxiliary disintegration understood. Thus the remaining sides are still independent given the separating array and the indicated partial sums. Call the latter data $s$ and their law $\pi$, suppressing the prefix in the notation. Denote the two conditional distributions of the measured scalars $a=a_{ij}, b=b_{ij}$ by $\mu_s^a,\mu_s^b$. The actual joint law has the representation

$$
       \mu(da,db)=\int\mu_s^a(da)\mu_s^b(db)\,d\pi(s).           \tag{61}
$$

Transport a pure lower-rank pair at the chosen gap to a pair $s,s'$ with both marginals $\pi$, using separate probability kernels as in §11. Denote the resulting coupling by $\Pi$, with centered correlation at most $r<1$. This can be done at each prefix. Use the same one-side conditional laws to form

$$
       R(da,db)=\int \mu_s^a(da)\mu_{s'}^b(db)\,d\Pi(s,s').      \tag{62}
$$

This law has the correct separate marginals and centered correlation at most $r$ by contraction. Thus (62) is a valid physical lower-rank comparison for §§13–15. Its reverse entropy numerator in (48) is bounded by the prefix average of

$$
      \int d\Pi(s,s')\left[
            m_a(s)\,D_{\rm KL}(\mu_{s'}^b\Vert\mu_s^b)
           +m_b(s')\,D_{\rm KL}(\mu_s^a\Vert\mu_{s'}^a)
                        \right],\qquad
      m_z(s)=\int|z|^2\,d\mu_s^z.                                \tag{63}
$$

Indeed for the part of (48) weighted by $|a|^2$, compare the enlarged law in (62) to $\Pi(ds,ds')\mu_s^a(da)\mu_s^b(db)$. The latter projects to (61), and the two laws, including their common weight, agree on $s,s',a$. Dropping $s,s'$ gives the first term of (63) by data processing. Do the same at $s'$ for the other weight. No bound on a likelihood ratio of the two entire histories is required.

### A one-arm comparison allowing support holes

Only one of the two measured laws is needed for the following variant. At each prefix define

$$
      x(s)=\int a\,d\mu_s^a,\qquad
      v(s)=\operatorname{Var}_{\mu_s^a}a,\qquad
      h(s,s')=1-\|\mu_s^a-\mu_{s'}^a\|_{\rm TV}.
$$

The total variation convention is in $[0,1]$, so $h$ is the common mass of the two scalar distributions. With the true prefix average understood, define the test

$$
      \int h(s,s')\,|x(s)-x(s')|^2\,d\Pi
                    \ge c\,\int |x(s)-x(s')|^2\,d\Pi,\qquad c>0. \tag{64}
$$

The lower coefficient is required only in this weighted mean. There can be pairs with no overlap at all. The condition cannot be deduced from a positive unweighted mean on typical separator pairs. For two laws of a scalar, integrating $|x(s)-x(s')|^2\le2|a-x(s)|^2+2|a-x(s')|^2$ over their common part gives

$$
             h(s,s')|x(s)-x(s')|^2\le 2(v(s)+v(s')) .           \tag{65}
$$

At each prefix $x(s)$ is centered under $\pi$. Thus $\int |x(s)-x(s')|^2\,d\Pi\ge 2(1-r)\int |x(s)|^2\,d\pi$. Conditional independence in (61) bounds the actual prediction error $d'=\mathbb E_\mu|a-b|^2$ below by the variance remaining with the full separator known. More explicitly

$$
    d'\ge\mathbb E_\pi v(s),\qquad
    d=\mathbb E_\mu|a|^2=\mathbb E_\pi v(s)+\mathbb E_\pi|x(s)|^2 .
$$

Combine these with (64),(65), averaging the actual prefixes. The two-stage bound is

$$
     \boxed{\quad
       \frac{d_{i+1,j}}{d_{ij}}\ge
             \frac{c(1-r)}{2+c(1-r)},\qquad
       \mathbb E\operatorname{Var}(f\mid\text{opposite collar and seed})
            \ge \left(\frac{c}{4+c}\right)^{k^2}\operatorname{Var} f
            \quad(r\le1/2).\quad}                               \tag{66}
$$

The first inequality is needed only for a nonzero row. The second uses the second-pass argument of §13 with the grouped $k$ projective coordinates on each side. The extra lift seeds have factor one by §18. The first-arm target is the neutral measurement generated from its own collar and seed. Equation (59) passes the bound to the original experiment. If the constant is uniform on the measured rank step of §11, the same charge argument gives (39) with $d_k=(c/(4+c))^{k^2}$.

## 21. One projective spatial layer at every rank above two

For $k\ge3$ the collars in the *neutral spectral* conclusion of (60) can be replaced by just the two respective spatial projective layers. The following uniform rank argument uses [center reconstruction (22)](../center-reconstruction.md) and the two temporal caps in [its §7](../center-reconstruction.md). It does not need the sharper rank-specific star estimates.

Allow magnetic period zero and the temporal twists of §19. In making a probability estimate move the temporal sheet away from both measured layers and their immediate temporal neighbors by a change of section. Spatial plaquettes have no magnetic correction. On each spatial layer use the spatial closed-label minimizer in a fixed radius-five ball. If it fails at a root, reverting the corresponding component shows that the true spatial action there costs at least $c_k=k\sin^2(\pi/k)$ per discrepant face. A component of five or more therefore costs $5c_k$. A smaller component is closed in its stencil; in the spatial dual it is a nonempty graph of minimum degree two. It must consist of four edges making a square, dual to a single spatial-bond star. These conclusions hold also for composite $k$, since a single nonzero edge coefficient cannot cancel at a degree-one vertex.

For the four-face star let $S$ be its true action. On either temporal side of the layer, the four incident cubes have one common extra temporal face of action $S_*$ and four other distinct faces per cube of actions $S_{ij}$, disjoint across the four cubes and distinct from the original star. The unitary triangle inequality around the cube and weighted Cauchy give

$$
    S_i\le\left(\sqrt{S_*}+\sum_{j=1}^4\sqrt{S_{ij}}\right)^2
                    \le 8\left(S_*/4+\sum_{j=1}^4 S_{ij}\right).
$$

Thus the two caps cost at least $S/4$ in addition, giving $5c_k$ again. The temporal links enter the probability bound only.

Apply the local deletion argument for the twist sum [center reconstruction (30)](../center-reconstruction.md) on the finitely many possible supports at each root. The denominator of the normalized neutral mixture is bounded below by $k^{-3}$ times the untwisted partition function. On the fixed physical box, the probability of any wrong plaquette on either layer is bounded by

$$
       \epsilon_{\rm sp}\le C_{k,T}\,a^{-3}(1+b)^C e^{-5bc_k},
       \qquad
       5c_k\,\frac{11k}{12\pi^2}
          =\frac{55k^2\sin^2(\pi/k)}{12\pi^2}
          \ \ge\ \frac{495}{16\pi^2}>3 .                         \tag{67}
$$

The last minimum is at $k=3$ since $k\sin(\pi/k)$ increases there and thereafter. This also handles $k=4$, where $4c_k$ alone falls below the required power. The estimate uses the original law or the positive neutral mixture and makes no assertion at a prescribed exceptionally unlikely exterior.

On success choose compatible spatial lifts and independently randomize by all spatial closed center one-cochains as in §19. The reconstructed pair has variation distance at most $\epsilon_{\rm sp}$ from $P$, since a uniform randomization can equally be applied to the true assignments. Conversely the two projective spatial layers are deterministic separate images of $P$. Thus for their actual neutral mixture law $Q_{\rm sp}$,

$$
       H_j(P)\le H_j(Q_{\rm sp})
                  \le H_j(P)+2\sqrt{2j\epsilon_{\rm sp}} .         \tag{68}
$$

One can further replace $Q_{\rm sp}$ by its retained projective approximation at the cost of the same variation continuity estimate. In particular (68) needs no entropy price for temporal thickening. At rank two the exponent in (67) is $55/(3\pi^2)<3$; we use (60) there.

## 22. Moving only the separator in a rank step

There is a shorter induction if one can control one-arm overlap under motions of the separator itself. It uses no earlier angular prefixes and no product of $k^2$ costs. The bounded-diameter reduction establishes the geometry and all center-lift comparisons. The remaining estimate concerns the **continuous projective** variables.

Use the actual ordinary untwisted probability, the retained law and the two projective collars of §§18,20. Let $f$ be a bounded neutral first-section reading. Use $s$ for the two separating layers and the three partial temporal periods as in §20, now with no earlier pins, and $\pi$ for its probability. Let $\mu_s$ denote the conditional law of $f$, $x(s)$ its mean and $v(s)$ its variance. Both the projective field of the first arm and its private center seed are integrated in this law. The local center kernels at the endpoint are identical for all separator data once the first collar is fixed. Conditional independence gives

$$
    \mathbb E_\mu\operatorname{Var}(f\mid Y)
       \ge (1-\epsilon)\int v(s)\,d\pi(s),\qquad
    \operatorname{Var}_{\widehat\mu} f
       =\int v(s)\,d\pi(s)+\operatorname{Var}_\pi x .             \tag{69}
$$

The first follows from (59) and conditioning the remaining prediction also on $s$; the actual exterior is not replaced by a product wall measure. The chosen lag $\tau$ separates the first and second sections. For instance place a separator at the midpoint of each of the two arcs, maintaining fixed positive clearance from the two collars.

### A lower-rank motion on the true separator

Choose two independent draws of $s$ for the following disintegration. Lift each projective link of the separating layers by a fixed measurable convention. As in [the eigenline comparison (3)](subgroup-refills.md), for the relative matrix of each pair of lifts choose a uniform eigenline and retain the common left coset of its stabilizer $S(U(1)\times U(k-1))$. If an eigenspace is multiple, choose it with probability proportional to dimension and then choose a uniform line within it. Inversion preserves that choice. Denote the collection of line and coset labels by $B$. Do **not** condition the two partial temporal period records to coincide. They remain part of the variable $s$, and their conditional dependence on the other coordinates is retained.

By swap symmetry the two conditional marginals agree given $B$. The squared difference of the two centered outputs under this coupling is at most four times the conditional variance. Averaging the independent draws thus proves

$$
       \mathbb E_B\operatorname{Var}_{\pi(\cdot\mid B)}x
                         \ge \tfrac12\operatorname{Var}_\pi x .  \tag{70}
$$

This argument works for an arbitrary $\pi$, including constrained and irregular supports. It uses no differentiation of the projector or pointwise lower bound for the retained measure.

Now sample **one** label $B$ from this disintegration. In that fiber choose separate endpoint transports of two independent physical lower-rank systems at lag $\tau$, one of rank $k-1$ and one of rank two. Their product has centered correlation bounded by $r=\max(e^{-\tau\delta_{k-1}},e^{-\tau\delta_2})$ on the comparison probes of §11. The two transports must each give the exact conditional law $\pi(\cdot\mid B)$, including its period probabilities.

For example use the rank-two seed and independent local randomness to sample the determinant phases and period records first, then the rank-$(k-1)$ seed to sample the entire conditional complementary frame array. The splitting of the determinant uses the two planes in [the subgroup calculation §3](subgroup-refills.md). The conditional inverse distribution functions can incorporate all the interactions, including the bias of the label. These maps may be chosen at each fixed regulator and label, but must act separately at the two ends. This prescribes comparisons even when only finite rank-two and lower-rank detector laws are available. Taking fresh independent draws would give $r=0$ instead and a **different** overlap test. A choice of lower-rank dynamics is useful to the extent that it helps prove the actual one-arm overlap below.

Denote the unconditional coupled pair by $\Pi(ds,ds')$. It has both marginals $\pi$. Its motion satisfies

$$
       \int |x(s)-x(s')|^2\,d\Pi
          \ge 2(1-r)\,\mathbb E_B
                         \operatorname{Var}_{\pi(\cdot\mid B)}x
          \ge (1-r)\operatorname{Var}_\pi x .                  \tag{71}
$$

Only the measured scalar is needed. The coefficient uses the ordinary physical lower-rank transfers on their own matched trajectories. They do not give a new lower-rank Gibbs law for the fields at an imposed separator.

### The remaining physical comparison

Require

$$
  \int h(s,s')|x(s)-x(s')|^2\,d\Pi
        \ge c\,\int |x(s)-x(s')|^2\,d\Pi,\qquad
   h(s,s')=\int\min(d\mu_s,d\mu_{s'}),                           \tag{72}
$$

at some $c>0$. For identical conditional means the inequality holds without further work. Otherwise this is the mean overlap on pairs weighted by the squared displacement of the mean. It is not the probability of agreement of two independent continuous samples.

By (65), (69), and (71),

$$
    \mathbb E_\mu\operatorname{Var}(f\mid Y)
       \ \ge\ (1-\epsilon)\,
      \frac{c(1-r)}{4+c(1-r)}
                           \operatorname{Var}_{\widehat\mu} f .   \tag{73}
$$

Thus a sufficient induction on one measurement per depth is as follows. Keep the matching, pressure, charge, and center hypotheses above at rank $k$. Choose $\tau_k$ so $r\le1/2$ as in §11. Assume (72) with $c=c_k^{\rm ov}>0$ on the normalized neutral stress sequence at an unbounded set of preparation depths. It suffices to prove (73) by bounded neutral approximation at each fixed depth, with the same $c$ and vanishing norm error on the ordered limits. Then the preceding charge argument gives

$$
       \boxed{\quad
       \delta_k=\frac{\log(1+c_k^{\rm ov}/8)}{4\tau_k}>0,
          \qquad\Delta_{k,\alpha}\ge\delta_k.\quad}              \tag{74}
$$

For $\tau_k=\log(2)/\min(\delta_2,\delta_{k-1})$ the rank cost is the single factor $\log(1+c_k^{\rm ov}/8)/(4\log2)$. Equations (70)–(71) are uniform consequences of the subgroup geometry and the lower-rank input. Equation (72) is an additional physical hypothesis. In particular it would be enough to prove the same weighted overlap on the whole first projective collar, since the identical endpoint channel to the scalar can only increase overlap. But a large microscopic array can make that stronger test fail even if the scalar comparison holds.

## 23. One-arm entropy with no smallness threshold

A sharper version of (65) gives a reverse-entropy condition on the **single measured distribution** at the separating layers. For two laws $P=\mu_s,\ Q=\mu_{s'}$ put $M=(P+Q)/2$, $z=d(P-Q)/d(P+Q)$ and

$$
       H=1-\mathbb E_M z^2=\int\frac{2\,dP\,dQ}{dP+dQ}.
$$

Here $H$ denotes a scalar overlap, with zero integrand off the common support. Centering the reading at its mean under $M$, Cauchy gives

$$
   \frac{|x(s)-x(s')|^2}{4}
     \le\left[\frac{v(s)+v(s')}{2}
                       +\frac{|x(s)-x(s')|^2}{4}\right](1-H).
$$

Hence

$$
        \frac{H}{1-H}|x(s)-x(s')|^2\le2(v(s)+v(s')).               \tag{75}
$$

Identical laws have zero displacement and need no term. The harmonic overlap $H$ dominates the common mass $h$ in (72). It also dominates the squared affinity by Cauchy under $M$, since that affinity is $\mathbb E_M\sqrt{1-z^2}$. Jensen therefore gives $H\ge\exp[-D_{\rm KL}(P\Vert Q)]$, valid with either orientation of the relative entropy.

Use the probability $d\Pi_*$ proportional to $|x(s)-x(s')|^2\,d\Pi$, unless the mean displacement vanishes, in which case (71) already gives $\operatorname{Var}_\pi x=0$. Under (72) Jensen applied to $H/(1-H)$ replaces $c$ in (73) by $c/(1-c)$. If instead

$$
       \int D_{\rm KL}(\mu_s\Vert\mu_{s'})\,d\Pi_*\le C<\infty,  \tag{76}
$$

the same argument replaces $c$ by $1/(e^C-1)$. This yields the rank step

$$
       \boxed{\quad
       \delta_k=\frac{1}{4\tau_k}
                    \log\!\left(1+\frac{1}{8(e^C-1)}\right)
                \qquad (r\le1/2,\ C>0).\quad}                  \tag{77}
$$

The hypothesis is a uniform finite bound for the motion in §22 on the positive-mass normalized stress sequence. Either direction may be chosen at each pair in (76). No ratio of a new row squared norm is involved.

An unnormalized sufficient variant uses the original law of the moved separators. Normalize the centered $f$ to variance one under the retained law. Write $m(s)=\int|f|^2\,d\mu_s$. Suppose

$$
         \int (m(s)+m(s'))D_{\rm KL}(\mu_s\Vert\mu_{s'})\,
                                                   d\Pi\le C_0 .
$$

If $\int v\,d\pi\ge1/2$, (69) already pays that fraction. Otherwise $\operatorname{Var}_\pi x\ge1/2$, and (71) together with $|x(s)-x(s')|^2\le2(m(s)+m(s'))$ gives $C\le 4 C_0/(1-r)$ in (76). Take the smaller of the two lower fractions. The reference motion can be implemented with the two lower-rank copies in §22. The sole remaining measure comparison in this version is between outputs on **one side** after moving the projective separator. Bounded diameter of the center sums proves (61), and allows such a test. It gives no uniform one-arm entropy bound on the moving projective links.

## 24. A four-draw sign test without conditional mean estimates

The separator reduction also supplies a direct observable version of the remaining hypothesis. Keep the rank-dependent motion of §22. At $s,s'$ take two independent draws $F,G$ from $\mu_s$ and two independent draws $F',G'$ from $\mu_{s'}$, with all four conditionally independent given the separator pair. These are one-side refills in the **retained projective** probability, with their own endpoint lift seeds. Use

$$
       D=F-F',\qquad D'=G-G',\qquad
       Z_-=\mathbb E\big[|D|^2
                         \mathbf1_{\{\Re(\bar D D')\le0\}}\big] .
$$

For real readings this counts an order reversal or tie, weighted by the first squared difference. By exchangeability the same expectation uses $|D'|^2$ as weight. The following comparison has no log densities or unobserved scalar means in its **test**:

$$
        Z_-\ge c\,\mathbb E|D|^2,\qquad 0<c\le1 .                \tag{78}
$$

Indeed

$$
 \begin{split}
     2\mathbb E_\pi v
       &=\tfrac12\mathbb E|D-D'|^2\ge Z_- ,\\
     \mathbb E|D|^2
       &=2\mathbb E_\pi v+\mathbb E_\Pi |x(s)-x(s')|^2
         \ge 2\mathbb E_\pi v+(1-r)\operatorname{Var}_\pi x .
 \end{split}                                                     \tag{79}
$$

The first identity is the conditional-variance formula for the two paired differences. On the named event their squared separation dominates the sum of their squared norms. The second line uses (71).

Combining (69),(78),(79) gives, for $r\le1/2$,

$$
      \mathbb E_\mu\operatorname{Var}(f\mid Y)
          \ge (1-\epsilon)\frac{c}{4-3c}
                                 \operatorname{Var}_{\widehat\mu} f .
                                                                    \tag{80}
$$

It suffices to have the same $0<c<1$ along the measured sequence of §22. The resulting lower bound at the rank step is

$$
       \boxed{\qquad
          \delta_k=\frac{1}{4\tau_k}
                   \log\frac{4-3c}{4(1-c)}>0 .\qquad}             \tag{81}
$$

One can test an already binned scalar, evaluating the bin on each single sample. The binning need not approximate a pointwise test of a continuous density. For a normalized target $f_0$ approximated by a bounded neutral binned reading $f$ to ordinary norm error $\eta$, the lower norm of the target residual on the physical limits is at least $\sqrt{c/(4-3c)}(1-\eta)-\eta$, by (80) and projection contraction. There is no need to take a logarithm of a tiny bin probability.

For a zero-edge sequence the ratio in (78) must go to zero at every such comparison with $r\le1/2$, once bounded approximations are taken sufficiently accurately. Indeed the first line of (79) tends to zero by (69), whereas the second stays bounded below on normalized readings. The bounded center components prove the required independence of the conditional draws and remove a possible ambiguity at distant times. Whether the repeated response in the continuous projective experiment reverses with a nonzero squared weight remains open.
