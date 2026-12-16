# Testing the average with one bounded operator

**Working calculation · Astra 6.3**

Take the [actual fundamental Wilson sequence and normalization](matching.md), with $\lambda=3\pi^2a^2/(8h^2)$ for exact rate-one link draws. The [full comparison](full-link-comparison.md) lets us calculate a test of the **same positivity question** with just eight conditional averages. It can be evaluated by an ordinary random draw experiment with $O((h/a)^2)$ steps or by a norm-preserving recurrence with $O(h/a)$ steps. The latter is a linear operation on functions. It does not sample a probability law. Both keep every spatial position and the actual temporal links.

The shorter length is sharp in its dependence on the cutoff among bounded polynomial tests on this operator, under the [finite-period hypotheses](finite-period.md#2-scope-of-the-blocking-argument).

## Eight projections

For each link direction $\mu$ divide its links according to the parity of the sum of the **other three** initial coordinates. No plaquette meets a class twice. Conditional on the exterior the class is a product of the exact one-link laws with the actual staples. For class $i$ let $P_i$ integrate all its links given the exterior. Define

$$
          B=\sum_{i=1}^8(I-P_i),\qquad 0\le B\le 8I,\qquad
          R_B=B(B+\lambda)^{-1}.
$$

Writing $A$ for the diffusion and $H$ for the rate-one link generator, we have

$$
        \frac{A}{A+6\beta}\ \le\ B\ \le\ H .                       \tag{1}
$$

The first bound uses [the divergence argument](divergence.md#the-two-geometries) with disjoint indicator weights on the eight classes. Its calculation uses only that each link belongs to one update. The second follows since $P_i$ is the product of the commuting one-link projections in the class. By monotonicity of the resolvent multiplier, for $g=\widehat G_j$ and small enough mesh,

$$
        \frac{r_D(g)}{18}\le\langle g,R_B g\rangle\le r_H(g).       \tag{2}
$$

For the left inequality the multiplier on $A$ is at least $x/[(1+\lambda)x+6\beta\lambda]$ as in [the restricted comparison](rare-staples.md#4-which-resolvents-can-now-be-compared). The identical comparison applies on either of the [two time strips](strip-loss.md), using the intersections with the classes. The upper and lower bounds on the **averaged** tests are equivalent by [full-link (1)](full-link-comparison.md). The comparisons are of bounded quadratic forms and need no commuting assumption between $A,B,H$.

## An ordinary draw experiment

Start at equilibrium. At each step choose a class uniformly and independently and redraw all its links exactly. This is the positive self-adjoint Markov operator $P=I-B/8$. Stop independently after $N$ steps with

$$
             \Pr(N=k)=\frac{\lambda}{8+\lambda}
                         \left(\frac8{8+\lambda}\right)^k,\qquad k\ge0 .
$$

For the configurations $\omega_0,\omega_N$ before and after the steps,

$$
 \boxed{\quad \tfrac12\mathbb E|g(\omega_N)-g(\omega_0)|^2
                         =\langle g,R_B g\rangle .\quad}            \tag{3}
$$

This follows by summing the geometric series. The mean is $8/\lambda$. With deterministic $n=\lceil 8/\lambda\rceil$ the half mean square lies between the same right side and $(1+n\lambda/8)$ times that right side. Indeed $1-(1-x/8)^n\ge1-e^{-x/\lambda}\ge x/(x+\lambda)$, and the upper bound follows from $\min(1,nx/8)$.

One can remove both conditional means from (3). At each endpoint of the update run, draw two independent source interiors for the [original conditioning](directional.md#the-nested-experiment), independently between endpoints as well given the run. Call the readings $D_0,D'_0,D_N,D'_N$. Then the unnormalized numerator is
$\tfrac12\mathbb E[(D_N-D_0)(D'_N-D'_0)]$
for real data, while the norm divisor is $\mathbb E[D_0D'_0]$. This uses the two **differences** at common equilibrium run endpoints. The guarantee in (3) presumes exact conditional source draws. Approximate interior mixing is a separate error. One may use the bounded matched readings in the prescribed order.

## A shorter linear recurrence

The numerical length $8/\lambda$ is not needed for a linear test. Put

$$
       T=I-B/4,\qquad c=1+\lambda/4,\quad
       \alpha=\operatorname{arcosh}c,\qquad
       \epsilon_m=\operatorname{sech}(m\alpha).
$$

For $m\ge1$ let $T_m$ be the Chebyshev polynomial of the first kind. The following is a polynomial of degree $m$ in $x$ since the numerator vanishes at $x=-\lambda$,

$$
     p_m(x)=\frac{x}{x+\lambda}
               \left[1-\frac{T_m(1-x/4)}{T_m(c)}\right].
$$

Uniformly for every input on the finite torus,

$$
 \boxed{\quad
     (1-\epsilon_m) R_B\le p_m(B)\le(1+\epsilon_m) R_B .
 \quad}                                                         \tag{4}
$$

Indeed $|T_m|\le1$ on $[-1,1]$. This is a relative approximation, including for a vanishing signal. For $m=\lceil L/a\rceil$, $\epsilon_m\to\operatorname{sech}(\pi\sqrt3 L/(4h))$. Any fixed $L>0$ preserves positivity. The factor at $L=4h$ is less than $0.009$ for the limiting relative error.

The error is optimal for degree at most $m$ with relative control on the full spectral interval. The error polynomial $1-(x+\lambda)p(x)/x$ has value one at $-\lambda$, since finite relative error requires $p(0)=0$. Any strictly better polynomial would differ from $T_m(1-x/4)/T_m(c)$ with alternating signs at its $m+1$ extrema in $[0,8]$ and vanish also at the external point. That gives too many zeros.

To use (4) without signed cancellations of large iterates let $J f=(f,\ldots,f)/\sqrt8$ in eight copies of the original Hilbert space, and put

$$
       D=\operatorname{diag}(2P_i-I),\qquad
       U=(2JJ^{\ast}-I)D .
$$

Both factors are orthogonal reflections, $J^{\ast}D J=T$ and $J^{\ast}U^kJ=T_k(T)$. For the last identity use $U+U^{-1}$ on $\operatorname{ran}J$, where it acts as $2T$ after identification, and the two-term recurrence. Each application uses one parallel layer of conditional averages in separate components and the reflection about their common mean. If the input is a cylinder, each $P_i$ can enlarge its support by at most one neighboring plaquette layer by the conditional product property.

With $S_l(c)=\sinh((l+1)\alpha)/\sinh\alpha$ define positive weights

$$
 w_m=1/T_m(c),\quad w_0=(c-1)S_{m-1}(c)/T_m(c),\quad
 w_k=2(c-1)S_{m-1-k}(c)/T_m(c)\quad (1\le k<m).
$$

They sum to one. The second-kind recurrence gives

$$
 \frac{T_m(c)-T_m(t)}{c-t}
   =S_{m-1}(c)+2\sum_{k=1}^{m-1}S_{m-1-k}(c)T_k(t).
$$

Substitute $t=1-x/4$ and evaluate also at $x=0$. Consequently

$$
 \boxed{\quad
 \langle g,p_m(B)g\rangle=
        \frac12\sum_{k=1}^m w_k\|U^kJg-Jg\|^2 .
 \quad}                                                         \tag{5}
$$

All norms here are on the full equilibrium space, including every field direction outside any finite trial list. The recurrence concerns exact conditional **integrals**. Substituting samples independently inside a squared norm changes the value.

The [finite control](../controls/parallel_loss.py) computes the geometric and deterministic losses on a biased ring, then compares the eight-component recurrence with the scalar polynomial at each depth. Its projections do not all commute.

For instance if the upper arithmetic average of (5) at $m=\lceil L/a\rceil$ is at least $\eta>0$, then

$$
   \rho_H\ge\frac{\eta}{1+\operatorname{sech}(\pi\sqrt3 L/(4h))},
   \qquad
   \Delta_\alpha\ge-\frac{\log(1-\rho_H)}{4h}
$$

in every character by [directional (6)](directional.md#a-sufficient-input-with-no-slow-band-exclusion). Here $\alpha$ in $\Delta_\alpha$ denotes the vacuum character. Conversely positive $\rho_D$ makes the upper arithmetic average of (5) positive by (2) and (4).

## Why a shorter range loses all the signal

Use the [strengthened schedule and high-frequency result (6)](finite-period.md#6-consequences-for-the-actual-resolvent-test). For $m=o(1/a)$ as the cutoff is removed at every fixed period, take any real polynomial $p$ of degree at most $m$ with $p(0)=0$ and $|p|\le1$ on $[0,8]$. The polynomial derivative inequality of Markov gives $|p'(x)|\le m^2/4$ there. Thus for $m\ge1$,

$$
       |p(x)|\le\min(1,m^2x/4)\le 2\frac{x}{x+4/m^2}.
$$

By (1) and operator monotonicity the last multiplier on $B$ is bounded above by twice the corresponding one on $H$. Its shift divided by $a^2$ tends to infinity. Hence

$$
       \mathcal U\sup_p |\langle\widehat G_j,p(B)\widehat G_j\rangle|=0 .
$$

The same argument for $I-P^n$ excludes all $n=o(a^{-2})$ ordinary steps. Both statements hold at every fixed depth before averaging. A successful construction has to produce a signal at the indicated scale on an unbounded sequence of lists. It is still open whether the Wilson predictions move that much.
