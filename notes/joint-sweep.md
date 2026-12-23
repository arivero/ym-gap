# A finite-speed update with a positive loss on the whole stress span

**Working derivation · Astra 6.3**

We want one update rule on which the positive response and the propagation estimate both hold. We use the [one fixed stopped observable](fixed-stress.md) but include the original finer fields in the update. That gives **exact** locality of the conditional redraws. We prove a strictly positive initial loss on the full spacetime span of the stress differences. To reach the physical gap with this rule one must keep positive loss along the iterates of just one initial reading.

Take the same grid $h$, $u=2h$, and sufficiently high fixed $m$ as in [stress response](stress-response.md). The state consists of the Wilson links at $n$, every sampled link through $m$ and the shared discrete choices in the original positive kernels. Use the actual joint law at finite period first. Let $f_z(X)=\mathbb E[O_n(z)\mid X]$, $X=U_m$. Set

$$
      d=f_{(\mathbf0,h)}-f_{(\mathbf0,3h)} .
$$

Here and below $d$ is an ordinary function of the stopped field on the joint probability. Its norm is uniformly bounded in both physical limits by [stopped literal (1)](stopped-literal.md#1-statement). The moment and derivative estimates in this note are on those tails.

## 1. Two conditional projections

Give each variable its physical time, using link midpoints, site locations and the corresponding locations of site or bond choices. The joint density factors over the original action and individual conditional steps, with reference measures given by the link Haar products and the finite reference tables of the choices. Every factor has time diameter at most

$$
                  r_m=C\sup_{i>m}(1+J_i)a_{i-1}+C a_m .
$$

Here $J_i$ is the smoothing index. This follows from the actual [kernel stencils and sharing](matching.md#constructing-the-common-law), retaining every branch, and the original fine plaquettes. Each likelihood for a shared site choice is counted at that site and each bond reads the actual endpoint choices. Neither the absolute support of a **marginalized** effective interaction nor the cutoff depth enters the displayed range. Fix $m$ with $r_m<h/12$, including room for rounding and the test boxes of [stress response §1](stress-response.md#1-two-local-fields-with-different-readings).

Use $P$ for conditioning outside the open intervals of time radius $h/3$ centered at all integer multiples of $h$. Use $Q$ for the same operation centered at the half-integer multiples. Each redraws all the variables of the indicated intervals with their exact conditional law. The definitions include endpoints of temporal bonds according to their assigned locations. Fixed tie choices at grid boundaries suffice. The circumference is an integer multiple of $h$. Put

$$
                          S=(P+Q)/2 .
$$

This is a positive self-adjoint contraction. It preserves the joint law, commutes with the time shifts through $h$ and with the chosen reflection, and preserves constants. One application selects one of the two kinds of intervals uniformly, then redraws all its intervals. Indeed the complement separates the active intervals since their gaps are $h/3>r_m$. Conditional independence follows directly from factorization. It is valid also for the tables with some zero choice likelihoods on individual branches.

For a function $F$ of a time support $A$, $S F$ has a version supported within $h$ of $A$. One only needs to integrate the active intervals meeting $A$ and to keep the exterior data in their crossing factors, within $r_m$ of their closures. Unused integrals cancel from the conditional normalization. If the time support of $G$ is more than $h$ away, then

$$
                        \langle G,SF\rangle=\langle G,F\rangle .   \tag{1}
$$

This holds for each projection separately since $F,G$ do not use variables from the same active interval. It holds for arbitrary nonlinear functions, with no bound on their spatial extent. It follows by induction that $\langle G,p(S)F\rangle=\langle G,F\rangle$ for any polynomial of degree at most $j$ with $p(1)=1$ if the original distance is greater than $jh$.

## 2. Positive initial loss, with arbitrary translates

For any finite spacetime combination $F=\sum c_z f_z(X)$ on the $h$ grid with $\sum c_z=0$, let $M_c=\sum |c_z|^2$. There is $\epsilon_{m,h}>0$ such that

$$
        \boxed{\quad
     \mathcal L\langle F,(I-S)F\rangle\ge \epsilon_{m,h} M_c,
     \qquad
     \mathcal L\frac{\langle F,(I-S)F\rangle}{\|F\|^2}
                      \ge\epsilon_{m,h}/C_{m,h}
                      \quad(M_c>0).
                \quad}                                            \tag{2}
$$

The constants do not depend on the coefficients, their pattern or the number of placements. The lower estimate is on the actual joint conditional law. In particular there is no fine-link time factor $a_n^2$ in $I-S$.

To prove this choose the disjoint test boxes $I_z$ on level $m$ used in [stress response §2](stress-response.md#2-simultaneous-control-of-all-translated-coefficients) at the finitely many occupied sites. Their union $I$ is inside the $P$ intervals. Condition in addition on all the variables $Y$ before the last product noise, including the sampled centers, and on $X_{I^c}$. Thus

$$
           \langle F,(I-P)F\rangle
                     \ge\mathbb E\operatorname{Var}(F\mid Y,X_{I^c}).
$$

The right hand side uses **independent** last noises. We give the lower estimate carefully since $F$ itself is a posterior on $X$, with small tails outside its boxes, and need not be additive in disjoint sets of links.

At fixed $Y,X_{I^c}$ write $L_I$ for the diffusion on this product of translated one-link laws with the same link metric. Its divergence is taken with the full last-noise density. The trial $L_I F$ has mean zero on each fibre and

$$
                  \langle F,L_I F\rangle
                        =\mathbb E\sum_{e\in I}|d_e F|^2 .
$$

The equality here uses the integrated joint law. By [the local variation lower bound](stress-response.md#4-a-direct-loss-in-conditional-prediction) this is at least $a_{\ast} M_c$ on the tails. For the other side the product Bochner identity gives

$$
        \mathbb E|L_I F|^2
             \le \mathbb E\sum_{e,l\in I}|\nabla_e d_l F|^2
                              +C_m\mathbb E\sum_{e\in I}|d_e F|^2
             \le C_{m,h}' M_c .
$$

Indeed the Ricci curvature is fixed and the Hessian of a translated chord potential is bounded by the fixed last noise parameter times a group constant. The derivative estimates [fixed stress (3)–(4)](fixed-stress.md#1-local-norms-of-the-conditional-stress) give the final bound by absolute row and column sums. For the two slots use the kernel $C_{m,h}\exp[-c\max(d(e,z),d(l,z))/b_m]$ in native units. Both its $(e,l)$ sum at fixed $z$ and its $z$ sum at fixed $(e,l)$ are finite uniformly in the torus. This accounts also for equal-link connection terms. No derivative with respect to the sampled centers is taken.

Cauchy–Schwarz against $L_I F$ gives the lower bound $a_{\ast}^2 M_c/C_{m,h}'$ on the mean conditional variance. Use $I-S\ge(I-P)/2$ and the ordinary upper estimate of [stress response (1)](stress-response.md#1-two-local-fields-with-different-readings). This proves (2). The same proof with [the independent-noise variance estimate](nonlinear-response.md#2-a-local-variance-supplied-by-the-last-noise) works for patch sums there when the varied patches fit one union of active intervals.

## 3. Propagating the actual physical correlation

We give a quantitative target for the iterates with no new observation choices. For all sufficiently high fixed $m$ and all $j\ge1$ put

$$
      v_i=S^i d,\qquad
      r_i=\frac{\langle v_i,(I-S)v_i\rangle}{\|v_i\|^2}.
$$

Set $r_i=1$ for a zero vector. These are **joint-sweep losses**, distinct from both the link resolvent losses and the actual moving fractions. On each finite history $r_i$ is nonincreasing until a possible zero, since

$$
       1-r_i=\frac{\int_0^1 x^{2i+1}\thinspace d\nu_d(x)}
                       {\int_0^1 x^{2i}\thinspace d\nu_d(x)}
$$

and tilting by $x^2$ increases the mean of $x$. If a power vanishes after a nonzero input, the measure was supported at zero and the preceding losses were already one. Also $\|v_{i+1}\|^2\le(1-r_i)\|v_i\|^2$.

Let $B_j$ denote the actual reflected covariance $\langle\Theta\tau_{ju}d,d\rangle$ on the finite history. By [fixed stress (1)](fixed-stress.md) it recovers $e_j$ in the ordered limits with an absolute error $C e^{-\nu_m j u}$. For any polynomial as in §1 of degree at most $j$ and of modulus at most one on $[0,1]$,

$$
             |B_j-\langle\Theta\tau_{ju}d,p(S)d\rangle|
                                      \le C_{m,h}e^{-c' jh/(a_m b_m)} .
                                                                    \tag{3}
$$

To see this first localize each of the four single-posteriors to boxes of physical radius $jh/4$ at its own center by [stopped literal (2)](stopped-literal.md#1-statement). The two unions have distance greater than $jh$ since $u=2h$ and the original positive padding remains. On the period tails use the shorter torus distance. The localized identity is exact by (1). Return by $L^2$ approximation and operator contraction. The coefficients of the polynomial do not multiply this error. In particular with $p(x)=x^j$ we obtain

$$
                 e_j\le C_{m,h}\left(
                                (\mathcal U\|v_j\|^2)^{1/2}
                                  +e^{-c' jh/(a_m b_m)}\right).
$$

Consequently a uniform lower bound on $r_i$ **along the single forced orbit**, with the physical limits at each fixed $i$, already gives a common gap. More precisely, if $\rho=\lim_{i\to\infty}\mathcal L r_i>0$, then

$$
         \Delta_\alpha\ \ge\
            \min\left(\frac{-\log(1-\rho)}{8h},
                               \frac{c'}{4a_m b_m}\right).
$$

The first constant uses $\|v_j\|\le\|d\|(1-\rho+o(1))^{j/2}$ at each fixed list after the two physical limits. No common lower bound on all joint states is needed.

## 4. A sharper rate for the same target

Under that same hypothesis every ordered subsequential limiting spectral measure on $d$ is supported on $[0,1-\rho]$. Indeed take any converging measure subsequence on the compact interval. Its masses are bounded, and for nonzero norms the finite moment ratios pass to the limit. The limit of these ratios is the top of its support by concentration of the tilted measures. The case supported at zero is immediate. The integral of every fixed continuous test supported above $1-\rho$ therefore vanishes in the physical limits.

For $0<q<1$ with $q>1-\rho$, take the Chebyshev polynomial

$$
            p_j(x)=\frac{T_j(2x/q-1)}{T_j(2/q-1)} .
$$

It is bounded by one on $[0,1]$, equals one at the end and has supremum at most $\operatorname{sech}(j\operatorname{arcosh}(2/q-1))$ on $[0,q]$. Apply (3) and take the physical limits for each fixed $j$ first, then the depth limit, then $q\downarrow1-\rho$. This gives

$$
           \boxed{\qquad
                \Delta_\alpha\ge
             \min\left(\frac{\operatorname{arcosh}((1+\rho)/(1-\rho))}
                                  {4h},
                         \frac{c'}{4a_m b_m}\right) .
           \qquad}                                                \tag{4}
$$

Use the infinite first entry at $\rho=1$. A [later note](redraw-angle.md) improves the first entry by a factor four, relates $\rho$ to an angle and solves the free field. The last step is [the energy-density charge estimate](charge.md). The construction therefore has exact propagation on nonlinear iterates, a positive uniform response on all the initial translations, and one specific estimate still to prove. It is the persistence of the loss on $S^i d$ as $i$ grows. The lower bound (2) alone asserts it at $i=0$.

## 5. A positive contribution that survives every finite sweep depth

There is a choice of one **fixed** slab spacing for which we can follow an explicit nonzero contribution through all the nonlinear sweeps. Keep the same initial physical reading $d$ at $h,3h$ and the same stopped lattice. Use a spacing $l$ for the slab centers, a sufficiently large integer multiple of $2h$, with active radii $l/3$. Thus the projection $P$ redraws a neighborhood of time zero and $Q$ keeps the band about zero of half-width $l/6$. On a torus, to avoid assuming $R/l$ integral one can make the following end adjustment. Place the intervals as on the line on the middle half of the circle in coordinates $(-R/2,R/2]$. Subdivide the remaining length between the last and first centers into equal lengths between $0.95l$ and $1.05l$. Use the midpoints of the resulting arcs for the second family. Any margin change for lattice ties is at most a fine step. The gaps and the propagation bound of less than $l$ in §1 persist, as does full coverage. The central placement and every fixed finite list are unaltered on the tails. The identity (1) uses no symmetry of the end adjustment. Use delays $2jl$ in (3), a subsequence of the original delays, so its physical rate and the criterion (4) now use $l$ in place of $h$. The $e$ readings in this comparison are $e_{jl/h}$ with the original preparation.

Let $I$ be the two small test boxes for $d$ at the chosen stop. For a finite native radius $R_{\ast}$ let $d_{R_{\ast}}$ be the difference of the two box conditional means from [fixed stress §1](fixed-stress.md#1-local-norms-of-the-conditional-stress), using the radius $R_{\ast}$ about each center. Take $R_{\ast}$ sufficiently large at **fixed $m,h$**. With $L_I$ the conditional noise diffusion from §2 set

$$
                               Z=L_I d_{R_{\ast}}.
$$

By the localized derivative convergence in that proof we may arrange

$$
            \operatorname{Re}\langle d,Z\rangle\ge a>0,\qquad
                                  \|Z\|^2\le C .
$$

Indeed the pairing is the joint gradient pairing on $I$, which tends uniformly to the strictly positive lower test for $d$. Cauchy–Schwarz bounds the error by the product of the gradient norm and the error on $I$. The second assertion follows by the same conditional Bochner estimate or directly by the uniform coordinate derivative bounds on the fixed box. Fix $l$ after $R_{\ast}$ so that the whole observation and the final noise scores at $I$, including sampled predictor stencils, lie strictly within the central $Q$ wall and the $P$ interval. In particular no result on an expanding family of slabs is needed.

Now

$$
                          P Z=0,\qquad Q Z=Z,\qquad S Z=Z/2 .
$$

The first identity is the tower property applied to the conditional noise integration on $I$. Everything used by $Z$ is kept by $Q$, giving the second. The component at $1/2$ of the spectral measure on $d$ thus has mass at least $a^2/C$ uniformly on the tails. For any integer $i\ge0$ this proves

$$
           \langle S^i d,(I-S) S^i d\rangle
                    \ge \frac{a^2}{2C}\thinspace 4^{-i},\qquad
                   \mathcal L r_i\ge c_{m,h}\thinspace 4^{-i} .             \tag{5}
$$

This part of the actual forced response is exactly calculable at every depth, including after leaving the translation span. For the rate in (4) we need an estimate **relative to the full surviving norm** that remains positive at large $i$. Formula (5) controls one component of that norm.
