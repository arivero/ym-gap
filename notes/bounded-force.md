# How much angular force can the gauge field see?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](bounded-force.pdf) · [Large hopping on measuring planes](wall-force.md) · [Angular expansion](seven-sphere.md)

At bounded hopping one can retain **all gauge links** and the spins on any prescribed measuring set. On the interval of convergence of the angular expansion, the integrated force variance seen by those variables costs a term proportional to the number of retained spins plus a small gauge contribution. A pressure comparison with a common reference improves the gauge term beyond first order in the inverse Wilson coefficient. All estimates are on the interacting finite torus. They use no mass gap and no renormalization group hypothesis.

Use [the plane convention](wall-force.md#1-statement) on an even periodic four-cube of side $L$ in lattice units and $\mathcal V=L^4$ sites. The links are in $SU(N)$ with $N\ge3$. At each site take a unit vector $z_x\in\mathbb C^N$ of **ambient** real dimension $m=2N$. Write $O_e$ for the orthogonal matrix of the link $U_e$ on real coordinates. The log weight against product Haar and uniform sphere probability uses each bond and face once,

$$
 \begin{split}
   -bS-\kappa V,\qquad
   S&=\sum_p(N-\Re\operatorname{tr}U_p),\\
   V&=\sum_{e=xy}(1-W_e),\qquad W_e=z_x\cdot O_e z_y .
 \end{split}
$$

Use $b=b_0+\alpha\kappa\asymp B$ per **unnormalized** real trace, $|\alpha|\le C$, $L\ge B^2$ and $B$ large. Put $X=(V+\alpha S)/\mathcal V$. For any set of sites $T$ let $\mathcal D_T$ reveal all links and the vectors on $T$.

**Bounded hopping estimate.** Put $k_N=3/4$ if $N=3$ and $k_N=1$ for $N\ge4$. For some $\epsilon_N>0$ and all intervals $I\subset [0,k_N+\epsilon_N]$ on the affine path,

$$
 \boxed{\quad
 \int_I\mathcal V\operatorname{Var}_{\kappa}
       (\mathbb E_\kappa[X|\mathcal D_T])\,d\kappa
    \le C_N\left(B^{-1-1/210}+\frac{|T|}{\mathcal V}\right).
       \quad}                                                     \tag{1}
$$

Constants can also depend on the comparison ratios and slope bound. A fixed number of time planes costs $O(1/L)$ in the second term. If the number of planes grows with cyclic spacing at least $B$, the second term is at most $O(1/B)$. Recording fewer fields only decreases the left side.

## 1. Holding an arbitrary set of vectors fixed

Given all links let $\pi$ denote the spin-only law. Write $W_e=z_x\cdot O_e z_y$. We need the following assertion, **uniform over arbitrary values of the spins held fixed** and even for arbitrary orthogonal link matrices. For every set $T$ and bond with both ends outside $T$,

$$
  \left|\mathbb E_\pi[W_e|z_T]-\mathbb E_\pi W_e\right|
                   \le C e^{-c\,{\rm dist}(e,T)}.                  \tag{2}
$$

Distances use the minimum vertex distance over the two ends of the edge. For bonds meeting $T$ just use the bound two. The assertion holds on the slightly larger interval $0\le \kappa\le k_N+2\epsilon_N$. Give the edges independent strengths $0\le u_b\le\kappa$.

Use [the open-path deletion formula](sphere-rank.md#2-open-paths-in-an-arbitrary-gauge-background), including the exact partition ratios. We give the changes required by the fixed boundary because polynomial clustering alone would not give (2). Remove the bonds internal to $T$ as constants for the conditioned law. A strand ending at a fixed spin is contracted with its prescribed unit vector and has no subsequent pairing there. For the two external legs of $W_e$, either a marked path directly connects the two ends through free sites, or the two marked paths both terminate at $T$. In the first case the scalar trace contraction and the free-site factors are unchanged. In the second the end contraction has modulus at most one. A visit to a free vertex contributes the usual successive factors $1/m,1/(m+2),\ldots$. The attenuation variables $R_v$ only occur on free vertices and are set to one at $T$. Deleting the marked strand or strands multiplies every remaining incident half-edge at $v$ by $\sqrt{R_v}$, including on bonds leading into $T$. This follows from the same sphere moment ratio, since the free-site factors unused in the paths always occur in pairs. Scaling at a free vertex decreases the partition function even with fixed endpoint spins. Given every other site, it scales the whole linear external field on a uniform sphere. Consequently the attenuated partition ratio is at most one. The expansion on a finite graph is absolutely summable before regrouping.

For a path of length $l$ escaping into $T$ exactly $l$ visits are to free sites (the initial point included). Give each free visit its $1/m$ bound, improved to $1/(m+2)$ for every immediate return to an earlier site. The final step into $T$ cannot be a reversal. Thus at $\kappa=k_N$ the weight before endpoint summation, including hopping, is at most $8^{-l}(4/5)^{b(\gamma)}$ with $b(\gamma)$ the number of immediate reversals. If the two exiting paths intersect, factorizing the sphere coefficients is an upper bound because the one-site coefficient $c_m(k)=\prod_{j=0}^{k-1}(m+2j)^{-1}$ satisfies $c_m(k+l)\le c_m(k)c_m(l)$. Hence the two-exit terms have exponentially small total absolute weight for distance $r$ to the boundary by the all-endpoint path bound $(39/40)^{l-1}$, with the same conclusion for small fixed excess hopping.

For paths connecting the two tested ends, first compare two choices of the fixed spins on $T$. Summing paths of length $l\ge r-1$ costs exponentially little. For a shorter path the endpoints, coefficients and attenuation arrays are the same in both systems. Every changed strength lies at distance at least $r-l-1$ from $T$. For the log of the attenuated ratio use [the interpolation (3)](sphere-conditioning.md#2-the-response-of-the-remaining-closed-paths). The exponential on the nonpositive real half-line is Lipschitz with constant one. The expected sum of the attenuated strength differences is at most $8\kappa(l+1)/(m+1)$ by the beta moments. The supremum of the change in conditional bond expectations weighted by $e^{cr}$ therefore obeys

$$
     M_c\le C+J_c M_c,\qquad
     J_c\le \frac{8\kappa}{m+1}\!
      \sum_{\gamma:x\to y}(l+1)
       ( \kappa/k_N)^l 8^{-l}(4/5)^{b(\gamma)} e^{c(l+1)} .
$$

Take the supremum also over all real strengths $0\le u_b\le\kappa$, including unequal ones. Here $x,y$ are the ends of the tested bond. At $k_N$ and $c=0$ the displayed bound on $J_c$ is strictly below one on large tori by [the specified-neighbor estimate (5)–(6)](sphere-conditioning.md#3-the-four-dimensional-return-estimate), since $8k_N/(m+1)\le8/9$. The all-endpoint geometric series leaves a common margin for positive $c$ and sufficiently small $\epsilon_N$. This proves the influence bound between any two fixed data. Averaging over the second choice in its correct marginal proves (2).

## 2. A loss proportional to the number of fixed sites

The unconditioned spin covariance of two bond readings satisfies $|\operatorname{Cov}_\pi(W_e,W_f)|\le C e^{-c\,{\rm dist}(e,f)}$ by (2), conditioning on the two ends of $f$. Consequently a sum over any subset of bonds has variance at most a constant times the number of bonds.

A direct summation of conditional means by (2) could lose a factor depending on the volume. Here is a localization argument avoiding it. Let $E_r$ be the set of bonds at minimum vertex distance $r$ from $T$, and $Z_r=\sum_{e\in E_r} W_e$. We claim

$$
 \operatorname{Var}_\pi(\mathbb E_\pi[Z_r|z_T])
                 \le C e^{-c' r}|E_r| .                            \tag{3}
$$

For bounded $r$ use the unconditioned variance. For larger $r$ put $M=\lfloor e^{cr/8}\rfloor$, taking $c$ no larger than the rates in the preceding estimates. If $M>L/2$, (2) alone gives $C e^{-2cr}|E_r|^2\le C e^{-2cr}M^4|E_r|$. Otherwise tile by boxes with side lengths in $[M,2M]$. Choose an offset with at most $Cr|E_r|/M$ bonds of $E_r$ having either endpoint within $r+1$ of a box boundary. Such an offset exists by averaging over translations. These near-boundary bonds cost at most $Cr|E_r|/M$ in projected variance by unconditional clustering and contraction under conditional expectation.

For the other bonds write $Z=\sum_D Z_D$ with one sum in each box $D$. Reveal all spins in $T$ and on every box boundary as additional data $\mathcal B$. All links were already fixed. Box interiors are now independent, so

$$
 \begin{split}
 \operatorname{Var}_\pi(\mathbb E_\pi[Z|z_T])
 &\le \operatorname{Var}_\pi(Z)
                 -\sum_D\mathbb E_\pi\operatorname{Var}_\pi(Z_D|\mathcal B)\\
 &=\sum_{D\ne D'}\operatorname{Cov}_\pi(Z_D,Z_{D'})
                  +\sum_D\operatorname{Var}_\pi(\mathbb E_\pi[Z_D|\mathcal B]).
 \end{split}
$$

Every surviving bond is at least $r$ from every fixed site. The first sum is at most $C e^{-cr/2}|E_r|$ by the **unconditioned** covariance bound summed at distances at least $r$. In the second sum each conditional mean deviates from the unconditioned one by at most $C e^{-cr}$ times the number of bonds of that box, by (2) with the enlarged fixed set. Thus the sum costs at most $C e^{-2cr} M^4 |E_r|$. Combining by the triangle inequality for centered $L^2$ proves (3). There is no assumption of uniform clustering under arbitrary boundary fields.

Finally $|E_r|\le C(1+r)^3|T|$ by counting lattice shells, so summing the square roots of (3) gives

$$
        \operatorname{Var}_\pi(\mathbb E_\pi[V|z_T])\le C |T| .     \tag{4}
$$

This also applies with arbitrary real coefficients of modulus at most one multiplying the individual bond readings.

## 3. What the gauge field retains

For fixed links let $\pi=\pi_U$ denote the angular law as before, and use the relative log spin integral

$$
   D_\kappa(U)=\log\frac{\int e^{-\kappa V(U,z)}\prod_x dz_x}
                               {\int e^{-\kappa V(I,z)}\prod_x dz_x}.
$$

The connected expansion of [the seven-sphere calculation, Section 2](seven-sphere.md#2-a-connected-expansion-at-unit-hopping) implies, uniformly on the interval used here,

$$
      |\partial_\kappa^j D_\kappa(U)|
           \le C S(U)+C\mathcal V e^{-cL},\qquad j=0,1,2 .          \tag{5}
$$

Here are the needed details of uniformity. That expansion uses $m=8$. In its path identity use independent $\operatorname{Beta}(m/2,q)$ variables at visited vertices, the general sphere coefficients of [the path proof](sphere-rank.md#2-open-paths-in-an-arbitrary-gauge-background), and $8k_N/(m+1)\le8/9$. The same two strict walk margins used in (2) give the contraction at the real solution and the exponential majorants in [equations (3)–(6) of that calculation](seven-sphere.md#2-a-connected-expansion-at-unit-hopping). At fixed $m$ the finite-ball initial approximation is analytic on a common small neighborhood by compactness. In the contraction the exponential factors caused by small complex changes in links and hopping are at most $e^{\rho(l+1)}$ for arbitrarily small fixed $\rho$ by taking that neighborhood small. Thus the connected list has an exponentially summable bound by size at each anchor on a fixed product neighborhood of the real links and the interval of hopping, after decreasing $\epsilon_N$ if necessary. Two derivatives in hopping use Cauchy on a smaller fixed neighborhood. No change of these radii with $B$ is required.

Subtract each term's value at identity. For a nonwrapping connected term of size $n$ take a coordinate hull of radius $C n$ and tree gauge inside this hull. Every link displacement in the term is bounded by a fixed polynomial in $n$ times the maximum face chord in the hull. Global color conjugation and simplicity imply that the Taylor coefficient of degree one at identity vanishes on the link Lie algebras. Thus the term is bounded by its analytic norm times a fixed polynomial in $n$ times the sum of the plaquette defects in the hull. Outside the chart use that a displacement is bounded away from zero and apply the sup norm. Each face can occur in at most polynomially many translated hulls of a given shape. Winding terms and terms too large for such a hull cost the exponential tail. This proves (5) as in [the short-box comparison](seven-sphere.md#3-the-direction-and-size-of-the-coupling-adjustment). The same estimates apply to a sublist of terms, retaining only the faces in their hulls.

The gauge marginal $Q_\kappa$ has weight proportional to $\exp(-b S+D_\kappa)$. Let primes denote hopping derivatives and write $R_\kappa=D_{\kappa}'-\alpha S$. The conditional expected force times $\mathcal V$ is $-R_\kappa$ up to a constant independent of the links. Differentiating the normalized gauge integral gives

$$
 \frac{d}{d\kappa}\mathbb E_{Q_\kappa} R_\kappa
          =\mathbb E_{Q_\kappa}D''_\kappa
                        +\operatorname{Var}_{Q_\kappa}(R_\kappa).
$$

Consequently for $I=[u,v]$

$$
 \int_I \frac{\operatorname{Var}_{Q_\kappa}R_\kappa}{\mathcal V}\,d\kappa
  =\frac{1}{\mathcal V}\left(\mathbb E_{Q_v} R_v-\mathbb E_{Q_u} R_u
                 -\int_u^v \mathbb E_{Q_\kappa}D''_\kappa\,d\kappa\right).
                                                                    \tag{6}
$$

Already (5) and [the mean action bound](wall-force.md#2-a-comparison-on-one-factor-of-two-interval) bound (6) by $C/B$. For a stronger result we evaluate all three terms with one common reference law. For $R$ any one of $R_\lambda,D''_\lambda$ and arbitrary $\kappa_1,\kappa_2,\lambda$ in $I$, we shall prove

$$
 \mathcal V^{-1}
   |\mathbb E_{Q_{\kappa_1}} R-\mathbb E_{Q_{\kappa_2}} R|
                 \le C_N B^{-1-1/210}.                            \tag{7}
$$

Using (7) to replace all gauge laws in (6) by $Q_u$ leaves zero up to the displayed error because $R_{\lambda}'=D_{\lambda}''$. The additional variance from observing spins on $T$ is bounded by the conditional estimate (4) integrated over $Q_\kappa$ and divided by $\mathcal V$ in the normalization of (1). This proves (1) once (7) is established.

## 4. A common pressure for the three expectations

Set $b_{\ast}=b(u)\asymp B$ for one reference in the bounded interval and use a **test** coupling $\theta$ unrelated to the hopping. For $|\theta|\le\theta_0$ with $\theta_0$ small, form the convex pressure

$$
 F_\kappa(\theta)=\mathcal V^{-1}\log\int
       \exp\big(-b(\kappa)S+D_\kappa+b_{\ast}\theta R\big)\,dU.
$$

We compare its values to a common open Gaussian pressure. This auxiliary integral needs no transfer positivity. The estimates use the same tree boxes as [the plane calculation](wall-force.md#2-a-comparison-on-one-factor-of-two-interval), now for the links alone. Tile with side lengths in $[\ell,2\ell]$ for $\ell=\lfloor B^{1/100}\rfloor$.

Truncate the uniformly summable connected lists for $R,D_\kappa$ to size $n\le H=C_0\log B$ so the tail costs at most $C\mathcal V B^{-3}$, **after** multiplication by $b_{\ast}$. Subtract each value at identity before truncating. Each retained shape of size $n$ has a coordinate hull of radius $C n$. Its absolute value is bounded by the sum of the plaquette defects in that hull times its analytic norm times a fixed polynomial in $n$ as in (5). In particular, if summing only shapes with a hull touching two boxes, the bound is $C$ times the sum of defects of crossing plaquettes and internal plaquettes in a collar of width $C H$. The constant is independent of $H$ because shape weights at each anchor are exponentially summable and the number of anchor positions which can involve a given face is polynomial in $n$.

Let $S_{\rm op}$ sum internal plaquettes, $S_{\rm ext}=S-S_{\rm op}$, and $S_{\rm col}$ denote internal collar plaquettes. Write $R_{\rm op}$ for shapes with hulls inside their boxes. For real configurations, the exponent defining $F_\kappa$ is bounded above and below by

$$
 -b_{\ast}(S_{\rm op}-\theta R_{\rm op})
   \ \pm C S_{\rm op}\ \pm\tfrac14 b_{\ast} S_{\rm col}
   -c_{\pm} b_{\ast} S_{\rm ext}
   \ \pm C\mathcal V B^{-3}
$$

where $c_+=1/2$, $c_-=2$. Here one chooses $\theta_0$ sufficiently small for the crossing-shape bound and the bound $|R_{\rm op}|\le C S_{\rm op}$ together, using $|b(\kappa)-b_{\ast}|\le C$. Thus the open integrals for both signs retain a fixed fraction of the full open Wilson action. The upper bound drops the external cost. In the lower bound restrict boundary gauge rotations, crossing bonds and bonds with both ends on the boundary as in the plane pressure comparison. This makes the external cost bounded per crossing and gives $O(\log B/\ell)$ error per site in pressure.

For clarity, use coordinates $U_e=\exp(A_e/\sqrt{b_{\ast}})$ in each tree gauge. In the chart $\max_e\Vert A_e\Vert \le\ell^{12}$ the error in using the quadratic Taylor polynomials of $b_{\ast} R_{\rm op}$, and of the other open terms, is at most $C\ell^{40}/\sqrt{B}$ per box. Indeed Cauchy in the one direction of the whole link array, scaled by the maximum link norm, controls the cubic remainder of each analytic term. A polynomial extra factor in $n$ is harmless. There is no linear jet. On the complement of the chart the remaining fraction of the Wilson action costs $c\ell^{20}$, so comparison with the full Gaussian costs less than any inverse power of $\ell$. As in that calculation, the Gaussian mass of the unit ball constraints on boundary links costs at most $C\ell^3\log\ell$ per box. The reason is that the precision on all free coordinates is still between $c\ell^{-8}I$ and $CI$, by the relative quadratic form bound following from $|R_{\rm op}|\le C S_{\rm op}$.

The two Gaussian pressures differ from the common one for $b_{\ast}(S_{\rm op}-\theta R_{\rm op})$ by at most $C(B^{-1}+H/\ell)$ per site. The perturbation $C S_{\rm op}$ changes its precision by a relative $O(B^{-1})$. The collar term changes it by bounded relative size and rank at most $C H\ell^3$ per box, with eigenvalue ratios uniformly bounded above and below. Comparing logarithmic determinants gives the claimed cost. Thus, writing $F_G$ for the common Gaussian pressure with all constant chart factors,

$$
      \sup_{\kappa,|\theta|\le\theta_0}
       |F_\kappa(\theta)-F_G(\theta)|\le C\log B/\ell,
       \qquad 0\le F_G''(\theta)\le C .
$$

The last estimate follows from the trace of the squared relative precision derivative exactly as in [the plane proof](wall-force.md#3-recovering-the-pressure-curvature-inside-the-boxes). Convexity at $\theta=0$ and secants of length $\sqrt{\log B/\ell}$ now give $|F_\kappa'(0)-F_G'(0)|\le C\sqrt{\log B/\ell}$. Since $F_\kappa'(0)=b_{\ast}\mathbb E_{Q_\kappa} R/\mathcal V$, equation (7) follows. The pressure comparison is made on real test couplings for a fixed choice of $R$. Uniform constants allow the reference $\lambda$ to vary only after this comparison.

The two analytic radii serve different purposes. The link chart has a uniform coordinate width inherited from the spin expansion on a complex neighborhood. For the test coupling it suffices to take **real** $|\theta|\le\theta_0$. The coefficient multiplying the full sum of defects in the bound on $R_{\rm op}$ and the coefficient for the collar are bounded independently of $H$ and $B$. Therefore one fixed $\theta_0>0$ suffices for both signs of the comparison. The secant length tends to zero and fits in this interval for all sufficiently large $B$.

## 5. Consequence for induction

In [the plane test (10)](wall-force.md#5-a-less-restrictive-sufficient-bound-for-upward-induction) the score can be conditioned on the planes alone or on all links together with those planes. If a fixed number of planes is used and the negative regression coefficient of the normalized two-delay reading on the chosen projected score grows at most as $C B$, (1) shows that the integrated adverse variation on this interval tends to zero. At each fixed delay and approximation level the constant may depend on the reading, provided the mesh limit is taken first.

No such regression bound is proved here. Variance per native site can be small while the information in the whole torus still diverges. For three colors the angular argument reaches only slightly beyond hopping $3/4$. For four colors it covers unit hopping, but the fixed interval beyond angular contraction and below the asymptotic large-hopping regime still requires an estimate.
