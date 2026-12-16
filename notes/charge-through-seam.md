# Moving the energy charge through the conditioning plane

**Working derivation · Astra 6.3**

The [two-copy calculation](seam-regularity.md) produced a positive contraction $B$ between the two physical half-spaces. Its separated stress correlations are smooth even when a stress insertion changes sides. We prove that the contraction has the same matrix elements as the identity on the prepared stress states. This identifies the **actual moving prediction at each fixed depth**, including the literal Wilson label.

Write $L=R/2$, and fix the [history and normalization](matching.md), the [two-cube support reserves](finite-period.md#2-scope-of-the-blocking-argument) and the [reflection-cell inputs](seam-regularity.md#5-smooth-matching-through-time-zero). Use the physical reflection Hilbert space of the limiting Schwinger functions before choosing a vacuum character. Let $\Omega$ be the empty word, $H\ge0$ the time generator and $O=T^E_{44}$. For a single positive-time point of $O$ write $v_s(\mathbf y)$ for its vector, $s>0$. Thus $v_{s+u}=e^{-uH}v_s$. The real-time field is $T=T^M_{00}=\Phi_O$, with the reflection-even sign. We use the [bounded slab operators][slab], [boundary realization][words] and [local charge commutator][charge] of the November construction.

The claim, for any two fixed strictly positive times and spatial positions, is

$$
          \boxed{\quad
              \langle v_r(\mathbf x), B v_s(\mathbf y)\rangle
                     =\langle v_r(\mathbf x),v_s(\mathbf y)\rangle .
                \quad}                                           \tag{1}
$$

This is for every extraction in [seam regularity (6)](seam-regularity.md#4-a-limiting-operator-on-physical-vectors). The proof needs the two-stress words there as well as the singletons. No hypothesis about the energy edge enters. In particular we allow a massless shell atom and we do not assume there is just one ground direction in the unselected hierarchy.

## 1. Why use a spatially averaged charge?

We want to differentiate (1) with respect to the **location of the joining plane**. Put one more $O$ at time $t$ just inside the right half. With a suitable spatial integral its vector beside the right insertion approaches $Hv_s$. On the opposite side the corresponding vector approaches $Hv_r$. We will choose $|t|$ tending to zero as a small inverse power of the spatial radius and use a finite extrapolation to the plane. The regularity estimate then equates the two matrix elements. A spatial cutoff growing at fixed $t$ alone would not justify switching sides.

We first prove the needed charge approximation on actual physical vectors. This portion of the argument takes place **after** the ordered Wilson limits. Use reference units and let $P\to\infty$ be a new length independent of the original period. Choose a real smooth compactly supported $c$ on $\mathbb R^3$, equal to one on the unit ball with

$$
                            \int c(\mathbf x)\thinspace d^3x=0 .
$$

Obtain this by subtracting an outer annular bump. Define

$$
      J=1+\lfloor\log_2 P\rfloor,\quad P_j=2^jP\quad(0\le j<J),
         \qquad c_P(\mathbf x)=\frac1J\sum_{j=0}^{J-1} c(\mathbf x/P_j).
$$

It is one through radius $P$, has zero integral and $\|c_P\|_1\le C P^6$. The zero integral removes any vacuum term, including different scalar values in different phases. The average over radii will remove a possible massless contribution to the charge fluctuations.

For a real $g\in C_c^\infty((-1,1))$ of integral one put $g_\delta(t)=\delta^{-1}g(t/\delta)$ and

$$
                        Q_{P,\delta}=T(g_\delta\otimes c_P)
$$

in real time. For every fixed $b\ge0$ there is $M_b<\infty$ such that

$$
       \boxed{\quad
       \|(1+H)^b Q_{P,\delta}\Omega\|^2
               \le C_{b,g}\left(J^{-1}+\delta^{-M_b}P^{-1}\right),
                          \qquad 0<\delta\le1 .\quad}              \tag{2}
$$

$M_b$ can be chosen independently of how many moments of $g$ vanish.

Use the [stress shell formula](infrared.md#what-follows-from-the-stress-identities) on the averaged measure. Away from the apex it is $|\mathbf p|^4 d^3p\thinspace d\sigma(\lambda)/(2E)$ with $E^2=|\mathbf p|^2+\lambda$. The apex gives zero by the choice of $c_P$. The measure $\sigma$ is finite on compact sets and has polynomial growth by temperedness, restricting the spatial momentum to $1\le|\mathbf p|\le2$. At $E\le1$ bound $1/E$ by $1/|\mathbf p|$. For $U\le V$ two of the radii, their absolute cross contribution is bounded by

$$
            C U^3 V^3\int |\mathbf p|^3
                    |\widehat c(U\mathbf p)\widehat c(V\mathbf p)|\thinspace d^3p
                         \le C'(U/V)^3 .
$$

Thus the factor $J^{-2}$ times the double sum gives $O(J^{-1})$. At $E>1$ the integral in $\lambda$ of $(1+E)^{2b}|\widehat g(\delta E)|^2/(2E)$ is at most $C_{b,g}\delta^{-M_b}$ uniformly in $\mathbf p$, using rapid decrease with a fixed sufficiently high order. At one radius $U$, the spatial integral with $|\mathbf p|^4$ and $U^6|\widehat c(U\mathbf p)|^2$ is $O(1/U)$. Convexity of the squared norm gives the high-energy term. This proves (2). In the low-energy estimate a single sharp choice of scale would give only order one by this calculation.

## 2. Energy bounds used in smearing

We give details to control the unbounded fields in the charge calculation. Let $E_j$ now denote the projection to energies in $[j,j+1)$ for integers $j\ge0$. For a point field $T(0,\mathbf x)$ use its blocks between finite energy bands. The [one-insertion bound (42.4)][slab] gives, for some fixed finite $K$,

$$
            \|E_i T(0,\mathbf x) E_j\|\le C(1+i+j)^K.              \tag{3}
$$

Indeed the slab centered at zero with padding $a$ on each side represents $e^{-aH}T(0,\mathbf x)e^{-aH}$. Undo the two heat factors on those bands at $a=(2+i+j)^{-1}$. The placement identities (42.5) give the same blocks for every smaller positive padding. Spatial translation acts unitarily. This definition uses a form on finite bands. It makes no unbounded point operator act on an arbitrary vector.

For any spacetime Schwartz smearing $f$, integration by parts in real time gives

$$
     \|E_i T(f)E_j\|\le C_N p_N(f)(1+i+j)^K(1+|i-j|)^{-N}
                                                               \tag{4}
$$

for each $N$, with $p_N$ a finite Schwartz seminorm. In the time evolution of a block factor out $e^{it(i-j)}$. Both remaining generators on the two bands have norm at most one. Differentiate those factors and the time test, integrating the absolute time and space derivatives. This proves (4). Summing rows and columns, for every fixed $b\ge0$ there is a fixed $b'$ with

$$
       \|(1+H)^b T(f)u\|
                    \le C_b p_{N_b}(f)\|(1+H)^{b'}u\| .          \tag{5}
$$

For example $b'=b+K$ suffices by $(1+i+j)/(1+j)\le2(1+|i-j|)$ and $N_b>b+K+2$.

For clarity these smeared blocks are the actual boundary fields on the word vectors used here. In [the ordered realization (46.1)][words] insert the spectral band partitions in the gaps. For positive imaginary separations the series converges by (3) and exponential damping. Integrating a product of real-time Schwartz tests gives the bounds (4) on each block with the gap heat factors still present. Starting at the vacuum, (5) at successively higher finite powers gives absolute summable band bounds for each fixed word, also with any prescribed finite output energy powers. Equivalently sum the polynomial bound on a band path times the rapidly decreasing powers of all successive index differences, with the initial index zero. The same sums dominate as the imaginary separations go to zero. Hence the real-time products agree with the boundary word vectors. This justifies using both (5) and the local commutator on their common domain, as well as the formula for a point insertion between positive heat factors.

For $0<t<s/2$ one can realize $v_{s-t}(\mathbf y)$ as $A_t\Omega$ with $A_t=T(f_t)$ for a **uniformly Schwartz** family of tests. In the vacuum spectral formula choose the Fourier transform to agree with

$$
                  e^{-(s-t)E-i\mathbf p\cdot\mathbf y}
$$

on the closed future cone, in the convention of [the local charge calculation](charge.md#2-a-local-generator-sees-the-full-threshold-within-a-factor-two). Extend by cutting off $E<-1$ and $|\mathbf p|>2(E+2)$ with smooth cutoffs equal to one on the cone. The band realization or (46.1) identifies the resulting vector, including its vacuum part. In particular the exponent $b'$ in (5) at $b=0$ can be fixed once, for all these $A_t$.

## 3. From a real-time commutator to a charge near the Euclidean plane

Fix a small $\epsilon>0$ with $2\epsilon M_{b'}<1$, using (2) and (5) at output power zero. Write $a_P=P^{-\epsilon}$, $\delta=a_P^2$. The letter $a_P$ here is a physical distance in the continuum argument. For every fixed positive integer $l$ set $t=l a_P$. We claim that

$$
     \boxed{\quad
       \int c_P(\mathbf x)\thinspace \psi_{O(t,\mathbf x)O(s,\mathbf y)}\thinspace d^3x
                             \ \longrightarrow\ H v_s(\mathbf y)
                      \quad\text{in norm}.\quad}                  \tag{6}
$$

This is for each fixed $s>0$ and all $l$ in any fixed finite list. Use $P$ large enough that $t<s/2$.

First apply [the local charge identity (46.14)][charge] in the unselected hierarchy. Cut $f_t$ off smoothly inside the spacetime ball of radius $P/4$, keeping the inner ball of radius $P/8$. The omitted test has every fixed Schwartz seminorm $O_N(P^{-N})$ for arbitrary $N$, uniformly in $t$. For the compact part $A_t^0$ the charge is one in its spatial cutoff over the whole relevant causal region. Thus

$$
              [Q_{P,\delta},A_t^0]\Omega=H A_t^0\Omega .
$$

Here $i[H,A]$ is the time derivative and $\int g_\delta=1$. The spatial cutoff may be signed beyond the causal ball. Its remote part commutes by locality. The seminorms needed for $g_\delta\otimes c_P$ grow only polynomially in $P$ because $\delta=P^{-2\epsilon}$ and the outer radius is $O(P^2)$. Hence (5) applied once or twice allows removal of the test cutoff in this identity with $o(1)$ norm error. By (2) and (5), $\|A_t Q_{P,\delta}\Omega\|=o(1)$. Consequently

$$
              e^{-tH}Q_{P,\delta} v_{s-t}(\mathbf y)
                               =H v_s(\mathbf y)+o(1).            \tag{7}
$$

This is the step using the energy-density implementation of time translations. A generic local scalar with a similar two-point estimate would not suffice.

To remove the real time smearing in (7), take $g$ with vanishing moments of orders $1,\ldots,N-1$ for a sufficiently large fixed $N$. Such real tests exist, for example by adding successive derivatives of a smooth compact bump of integral one to cancel the moments in order. The choice does not alter the exponent condition on $\epsilon$. In block $(i,j)$, Taylor's formula for the real time conjugation and (3) bound the difference of the point block and its time average by

$$
                     C_{N,g}\delta^N (1+i+j)^{K+N} .
$$

In (7) the output has factor $e^{-t i}$ and the input in band $j$ has norm $\le C_s e^{-sj/4}$, by retaining an earlier positive padding. After spatial integration the total norm error is at most

$$
     C_{N,s,g} P^6\delta^N
           \sum_{i,j\ge0}e^{-ti-sj/4}(1+i+j)^{K+N}
                     \le C'_{N,s,g} P^6 t^{-K-1}(\delta/t)^N .
$$

Choose $N$ so that $\epsilon(N-K-1)>6$. The right side vanishes. The two positive heat intervals now give exactly the vector under the integral in (6) by the slab placement rules. This proves (6) without taking a real-time point limit on the field domain. One may use the same $\epsilon$ and $N$ for the two fixed source times in (1).

## 4. Equating the two sides

Take the left and right spectators at $(-r,\mathbf x)$ and $(s,\mathbf y)$, with positive $r,s$ on the grid union. Let $u(t,\mathbf z)$ denote the limiting three-point function with the added $O(t,\mathbf z)$ in [seam regularity (7)](seam-regularity.md#5-smooth-matching-through-time-zero). Integrate it against $c_P(\mathbf z)$, writing the result $U_P(t)$. By (6), the contraction bound and the even reflection of $O$, for every fixed positive integer $l$,

$$
 \begin{split}
       U_P(l a_P)&\longrightarrow
                        \langle v_r(\mathbf x), B H v_s(\mathbf y)\rangle,\\
       U_P(-l a_P)&\longrightarrow
                        \langle H v_r(\mathbf x), B v_s(\mathbf y)\rangle .
 \end{split}
$$

For each finite $P$ these are ordinary integrals of the continuous matrix elements on the indicated side. All Wilson and period limits have already been taken. For any fixed integer $p>6/\epsilon$ use the same extrapolation from each side,

$$
      \sum_{l=1}^p (-1)^{l-1}\binom pl U_P(\pm l a_P)
                        =U_P(0)+O_p(P^6 a_P^p).
$$

Indeed the $p$-th derivative bound across zero is at most $C_p\|c_P\|_ 1$ by (7) of the regularity calculation. The binomial sum is exact on polynomials of degree below $p$. The error vanishes. We obtain

$$
            \langle H v_r(\mathbf x), B v_s(\mathbf y)\rangle
                    =\langle v_r(\mathbf x), B H v_s(\mathbf y)\rangle .
                                                                    \tag{8}
$$

First take grid times and positions, then use the smooth positive-time vectors for arbitrary $r,s>0$ and spatial positions. The order $p$ can be large but is fixed before requesting the derivative bounds. There is no need for bounds uniform in derivative order.

Since $\partial_r v_r=-H v_r$, the two partial time derivatives of the left side of (1) agree. It therefore depends only on $r+s$ at fixed spatial positions. Now take $r\downarrow0$ with the sum fixed. The **two-point** version of the same regularity estimate equates that limit with the one from both insertions on the positive side, where (1) of seam regularity gives the original moment. The other point stays strictly away from zero throughout. Translation invariance of the original moment gives exactly (1). We have used the time derivative identity only in these matrix elements, with no assertion that a general seam operator commutes with the Hamiltonian on its whole domain.

## 5. The exact moving loss

Let $D_\star=O_n(\mathbf0,h)-O_n(\mathbf0,3h)$, let $G_j$ condition the literal cutoff difference at $-jh,R/2+jh$, and set $A_j=\|G_j\|^2$ as in [directional (1)](directional.md#the-nested-experiment). Translate the left endpoint to zero. The right end is now at $L+2jh$ and the readings are at $(j+1)h,(j+3)h$. For each fixed $j$, the left side of (1) by linearity is precisely the limit of this $A_j$ on any realizing extraction. Consequently

$$
       \boxed{\quad
          \mathcal U |A_j-e_j|=0,\qquad
          e_j=\int e^{-2jhE}\thinspace d\pi_h(E)>0 .
          \quad}                                                  \tag{9}
$$

In particular the entire difference between the squared predictions with the right slice at $L$ and at $L+2jh$ in the translated placement disappears. By nesting of the corresponding exteriors this is also the squared norm of the **difference of the predictions**. The same holds for any displacement $d=o(R)$ of the right boundary beyond the antipode at fixed positive placements, given the margins in (3) of seam regularity. Neither the bare coefficient nor the literal normalization is changed. There is no ground-state limit on a fixed spatial torus in (9).

Write $\ell_j=1-A_{j+1}/A_j$ on the nonzero tails. The physical limit at each depth is now $1-e_{j+1}/e_j$. It is strictly positive and nonincreasing with $j$ by the [positive spectral representation](transfer.md#identifying-the-limit-and-the-exact-edge). As $j\to\infty$ the tilt concentrates at $M_{\ast}=\inf\operatorname{supp}\pi_h$. This gives

$$
 \boxed{\quad
     \lim_{J\to\infty}\mathcal U\thinspace \frac1J\sum_{j=0}^{J-1}
           \left|\ell_j-(1-e^{-2h M_{\ast}})\right|=0 .
        \quad}                                                    \tag{10}
$$

The corresponding absolute mean error for $-\log(1-\ell_j)$ tends to zero around $2hM_{\ast}$ as well. This needs **no thickness hypothesis** on the spectral edge. A single uniform positive lower bound on the physical fractions along an unbounded sequence of individual depths would now give the desired common gap. Strict positivity of the limiting average still requires a positive energy edge.

There is an explicit unconditional lower bound on every fixed fraction. Put

$$
       b_j=(j+1)^{-6}-2(j+2)^{-6}+(j+3)^{-6}.
$$

By [the energy density formula](transfer.md#an-eighth-power-bound-on-the-actual-two-slice-overlap), in $z=2hE$ the weight at depth $j$ is proportional to $z^5 e^{-(j+1)z}(1-e^{-z})^2$ times a nonnegative nondecreasing function. The expectation of the decreasing function $e^{-z}$ is at most its expectation without that factor, by the two-copy covariance inequality. Integrating the three exponentials gives

$$
                 \mathcal L\ell_j\ \ge\ 1-\frac{b_{j+1}}{b_j}
                                       =\frac{8}{j}+O(j^{-2})      \tag{11}
$$

with the asymptotic only as $j\to\infty$. Indeed $b_j=42\int_0^1\int_0^1(j+1+x+y)^{-8}\thinspace dx\thinspace dy$, so $b_{j+1}/b_j$ lies between $((j+1)/(j+2))^8$ and $((j+3)/(j+4))^8$. The exact expression applies also at $j=0$, where it gives $0.98647009\ldots$. Thus the accumulated physical losses through $J$ steps are at least $8\log J-O(1)$ in the ordered lower limit. This rate bound is still short of the linear growth required for a strictly positive average.

[slab]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=378
[words]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=387
[charge]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=396
