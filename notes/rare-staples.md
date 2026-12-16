# How costly are the exceptional link laws?

**Working calculation · Astra 6.3**

**Update.** The [extended path comparison](full-link-comparison.md) improves the occupied cost to $7.20$ and proves the full reverse implication. The elementary bounds here explain the smaller neighborhood and give the conditional Poisson construction.

Consider the [moving-boundary loss](directional.md) for Wilson $SU(3)$ on the [specified history](matching.md). One possible construction starts with exact conditional draws on links and converts their fluctuations into link tangents. The [worst single-link barrier](staple-barrier.md) is $1/2$ in units of $\beta$. Using it on every link would lose a power of the mesh. Here we localize the exceptional part on the **actual** Wilson measure.

Write $E_e$ for integration of link $e$ given all other links, $A_e=d_e^{\ast}d_e$ for its conditional diffusion, and $H_I=\sum_{e\in I}(1-E_e)$. Put $A_I=\sum_{e\in I} A_e$ and $b_0=33/(4\pi^2)$. We obtain the following two estimates, with arbitrarily small fixed slack $\varepsilon>0$.

* With probability tending to one at each fixed period, **all** the one-link conditional laws simultaneously have Poincaré constant at most $C/\beta$. The exception probability per link is at most $C_\varepsilon e^{-(c_1-\varepsilon)\beta}$ with $c_1=4.99590\ldots$ and $b_0 c_1>4$.
* For every bounded form vector and deterministic set of links,

$$
 \boxed{\quad
 \langle f,H_I f\rangle
 \le (C_\varepsilon/\beta)\|d_I f\|^2+
 C_\varepsilon |I|\thinspace \|f\|_\infty^2 e^{-(c_2-\varepsilon)\beta},
 \qquad c_2=6.46001\ldots .
 \quad} \tag{1}
$$

Here $b_0 c_2=5.39992\ldots$. This suffices at the **$a^2$ clock** on both conditioning slices, including a growing number of adjacent layers. The first estimate alone would lose two mesh powers at this clock.

The constants are derived below. The argument uses the fundamental representation in an essential way.

## 1. Which stationary points need to be kept?

With the exterior fixed write

$$
 M=\tfrac16\sum_{i=1}^6 W_i,\qquad
 n=\operatorname{tr}(M^\dagger M),\qquad F(U)=2\operatorname{Re}\operatorname{tr}(UM).
$$

The six staples $W_i\in SU(3)$ are oriented so that the six incident plaquettes have total cost $6-F(U)$. The one-link law has Haar density proportional to $e^{\beta F}$. The following claim holds for every $M$ in the convex hull of $SU(3)$.

**Claim.** Among stationary points of $F$ with nonpositive Hessian there is at most one outside

$$
                         n\le1,\qquad F(U)\le2 .                  \tag{2}
$$

Any such outside point is a strict, nondegenerate maximum.

Indeed stationarity gives $UM=H+it I$ with $H$ Hermitian. Diagonalize $H$ with eigenvalues $h_1\ge h_2\ge h_3$. Nonpositive Hessian gives $h_2+h_3\ge0$ by off-diagonal variations and
$C=h_1h_2+h_1h_3+h_2h_3\ge0$
by traceless diagonal variations. In particular $h_1\ge h_2\ge |h_3|$. The singular values $a\ge b\ge c$ of $M$ in this section are $\sqrt{h_i^2+t^2}$. Here $a$ is local notation unrelated to the mesh.

First suppose $C>t^2$. The Hessian is strictly negative. For $c=0$ the two nonzero singular directions are positive at this point and the determinant fixes the last phase. For $c>0$ and $t=0$ the signs are fixed by the determinant and the ordering, with a possible negative sign only at a simple smallest singular value. If $t\ne0$, conjugate if needed to take $t>0$. Since $\operatorname{Im}\det M=t(C-t^2)>0$, its argument $\phi$ is in $(0,\pi)$. Thus the sign of $t$ was fixed by $M$. The three angles have sum $\phi$, since the first two are at most $\pi/2$, the third is less than $\pi$ and their sum has positive sine. At the first angle $z$ the other two maximize a sinusoid with strictly positive amplitude $h_2+h_3$. The profile is

$$
             a\cos z+|b+c e^{i(\phi-z)}|.
$$

For $0<z<\phi$ the derivative divided by $\sin z$ equals

$$
 -a+\frac{bc}{|b+c e^{i(\phi-z)}|}
             (\sin\phi\cot z-\cos\phi).
$$

It is strictly decreasing, so there is at most one solution. In these arguments $H$ commutes with $M^\dagger M=H^2+t^2I$ and is scalar on each repeated singular space since opposite equal magnitudes would violate strictness. This proves uniqueness of $UM$, and of $U$ including the rank-two case.

It remains to show (2) when $0\le C\le t^2$. Then

$$
           (\operatorname{tr}H)^2=n-3t^2+2C\le n-t^2 .
$$

We will prove $n\le1$. Rank at most one is immediate from the operator norm bound. Rank two cannot occur here. For full rank take $t\ge0$ after possible conjugation. Write $\phi=|\arg\det M|$ and $\delta=\pi-\phi$. We have

$$
                 c\ge ab/(a+b),\qquad \delta\le\arcsin(c/a).      \tag{3}
$$

For $t=0$ we have $C=0$ and $h_3=-ab/(a+b)$, giving both assertions. For $t>0$ set $u_i=\arcsin(t/a_i)$ for $a_i=a,b,c$. The angles are $u_1,u_2$ and either $u_3$ or $\pi-u_3$. Their sum is at most $\pi+u_1$ because $u_2\le u_3$. It is at least $\pi$ because the determinant has nonpositive imaginary part. This gives $\delta\le u_1$ and $u_3\le u_1+u_2$, hence $t/c\le t/a+t/b$.

Two convex-hull constraints now enter. By special-unitary changes of frame put $M$ in the form $\operatorname{diag}(a,b,c e^{\pm i\phi})$. For every $W\in SU(3)$,

$$
 |W_{22}-\overline{W_{33}}|^2+|W_{23}+\overline{W_{32}}|^2=|1-W_{11}|^2
$$

by the complementary minor formula and unitarity. Average and use Jensen to get

$$
 b^2+c^2+2bc\cos\delta\le2(1-a).
$$

Also $(a+b+c)\cos(\delta/3)\le3/2$ by the [polar-factor trace test](staple-barrier.md#the-phase-constraint). Explicitly, multiply each unitary in the average on the left by the adjoint polar factor, compensate the determinant by a scalar phase and then multiply by the center element making the resulting mean real trace $-(a+b+c)\cos(\delta/3)$. Each resulting matrix has real trace at least $-3/2$.

Put $k=c/a$. For $k<1/2$, (3) gives $c/b\ge1/2$ and $\cos\delta\ge\sqrt3/2$. Thus
$(1+2\sqrt3/5)(b^2+c^2)\le2(1-a)$.
For $a\ge1/4$ this implies $b^2+c^2\le1-a^2$, and smaller $a$ is immediate. For $1/2\le k\le1$,

$$
 n\le\frac{9}{4\cos^2(\delta/3)}
               \frac{1+2k^2}{(1+2k)^2}\le1 .
$$

Indeed $(1+r^2+k^2)/(1+r+k)^2$ is maximized over $k\le r=b/a\le1$ at $r=k$ by differentiation and endpoint comparison. Also $\sin(\delta/3)\le k/2$ by (3) and $\sin(3v)\ge2\sin v$ for $0\le v\le\pi/6$. Even the weaker $\cos^2(\delta/3)\ge1-k/4$ suffices since
$(4-k)(1+2k)^2-9(1+2k^2)=(1-k)(4k^2+10k-5)$.
This proves the claim.

## 2. A variance estimate with a local exception

Let $\rho$ be the conditional probability above and $\eta>0$. For any smooth real $f$ on the group,

$$
 \operatorname{Var}_{\rho} f\le C_\eta\beta^{-1}\int|\nabla f|^2\thinspace d\rho
       +C_\eta\|f\|_\infty^2\thinspace \rho\{n\le1+\eta,\ F\le2+\eta\}
       \qquad(\beta\ge1).                                      \tag{4}
$$

When $n>1+\eta$ the second term is absent, with no bound on $f$ required.

Here are details of the uniformity. At a fixed matrix cover the group by the open enlarged exception, a small convex ball about the possible strict maximum outside (2), and patches on which a smooth unit vector field $X$ satisfies either $XF\ge d>0$ or $X^2 F\ge d>0$. These last alternatives apply wherever the gradient is nonzero or there is a strictly positive Hessian direction, using a local geodesic direction at a stationary point. Choose the exception open with strict inequalities at $1+\eta,2+\eta$. The same cover works on a neighborhood of the matrix, with slightly smaller positive constants. On the ball the negative Hessian is uniformly positive. A finite subcover in the compact set of matrices suffices.

On each of the last patches and for a supported test $w$, integrate $X((XF)w^2 e^{\beta F})$ against Haar. With $D=\operatorname{div}X$ this gives

$$
 \int (X^2 F+\beta |XF|^2)w^2\thinspace d\rho
     =-\int (XF)(2wXw+D w^2)\thinspace d\rho .
$$

Absorb half of the $\beta$ term. In either alternative for all sufficiently large $\beta$ this gives $\int w^2\le C\beta^{-1}\int|\nabla w|^2$ with the same weight. On the ball take $m$ the restricted weighted mean of $f$. There $\int |f-m|^2\le C\beta^{-1}\int|\nabla f|^2$ by the convex-domain Bochner argument of [the cell estimate](good-cells.md#3-coercivity-on-that-domain), now on a small geodesically convex ball with nonnegative Ricci curvature. Take $m=0$ if the ball is absent. Apply the patch inequalities to $w=\chi(f-m)$ with smooth cutoffs of a finite subordinate cover. Bound the ball directly and the exception by $4\|f\|_\infty^2$ times its probability. Derivatives of the cutoffs cost at most $C\beta^{-1}\int|f-m|^2$ globally, absorbed for large $\beta$. For bounded $\beta$ use uniform density comparison with Haar. This proves (4), also for form vectors by approximation.

## 3. The forty-eight surrounding faces

Use lattice units and call the link direction longitudinal. The transverse rays are $\{\pm e_1,\pm e_2,\pm e_3\}$. Every unordered pair of perpendicular rays determines one cube through the link. Beside its two incident plaquettes it has four faces. The twelve lists of four are disjoint. They consist of two longitudinal faces at a transverse displacement and two transverse faces at the ends. Denote the cost of these 48 faces by $S_1$.

View the staples as unit vectors in the real Hilbert space of complex matrices with inner product $\operatorname{Re}\operatorname{tr}(V^\dagger W)/3$. If $\theta_{ij}$ is the angle between two neighboring staples, then the angles of the four faces in their cube sum to at least $\theta_{ij}$. Indeed the six-edge loop between staples is filled by these four faces. Compose the four transported plaquette holonomies and use the triangle inequality for sphere angles, invariant under either unitary multiplication. Each face has cost one minus the cosine of its angle. Scale the angles down to total $\theta_{ij}$ if necessary. Any two sum to at most $\pi$, so replacing them by their mean does not increase the sum of costs by the cosine addition formula. Hence the four faces cost at least

$$
                 4(1-\cos(\theta_{ij}/4)).
$$

The graph of neighboring rays is the octahedron. Its Laplacian has eigenvalues $0,4,6$ by separating opposite-pair sums and differences. Thus the sum of squared chord lengths over its twelve edges is at least $4\sum_i\|W_i-M\|^2=24(1-n/3)$ in the normalized metric. The mean cosine is at most $n/3$. The function $x\mapsto 1-\cos(\arccos(x)/4)$ is convex and decreasing on $[-1,1]$ by two applications of the half-angle formula. We conclude

$$
               S_1\ge48\left[1-\cos\left(\tfrac14\arccos(n/3)\right)\right].       \tag{5}
$$

There is a further compulsory cost. For each of these 48 faces extend a cube away from the original link along the direction perpendicular to the face in its original cube. Its other five faces are outside the previous lists and the original six. Let $S_2$ be their union cost with no multiplicity. For a face $p$ of the 48, and $m(q)$ the number of these new cubes using a new face $q$, we have

$$
 \sqrt{s_p}\le\sum_{q\text{ opposite or lateral to }p}\sqrt{s_q},
 \qquad
 s_p\le\left(\sum_q m(q)\right)\sum_q s_q/m(q) .
$$

Here $s_p=1-\operatorname{Re}\operatorname{tr} U_p/3$. The first inequality uses the same filling argument with chords. For a longitudinal face at displacement $j$, the extension goes from $j$ to $2j$. Only the lateral face swept out by the longitudinal edge at $j$ is repeated, four times, once for each perpendicular transverse ray $i$. The other longitudinal edge is at $i+j$, with $j$ determined by the outward step. The two transverse lateral faces have the same outward step at distinct ends. For a transverse face, the extension goes longitudinally past an end of the original link. The two lateral faces swept out by transverse edges incident to that end each occur four times. The other two edges determine the original face uniquely. The far face always occurs once. Thus $\sum_q m(q)$ is eight or eleven. Summing gives $S_2\ge S_1/11$.

Write

$$
 L_{\ast}=\frac{12}{11}\thinspace 48\left[1-\cos\left(\tfrac14\arccos(1/3)\right)\right],
 \qquad c_1=6-2\sqrt3+L_{\ast},\qquad c_2=4+L_{\ast} .                   \tag{6}
$$

For $n\le1$ the total cost in this fixed neighborhood is at least $c_1$ by $F\le2\sqrt{3n}$. Under (2) it is at least $c_2$. With the enlarged conditions in (4) the bounds decrease by $O(\eta)$.

For any gauge-invariant event on a fixed box forcing at least $s$ cost in that box, its probability is at most $\exp[-s\beta+O(1+\log\beta)]$. To see this, replicate by the [reflection positivity of §23.2](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=260). One need not assume a large fixed divisor of the side $P=R/a$. Start in a fixed site array of width $l$ in each coordinate containing the box. In one direction reflect across the next link seam while the current width is at most $P/2$. Reflection Cauchy–Schwarz bounds the square of the old probability by the probability of the doubled event. Each reflected copy lies in its own array, with strict support between seams. Repeat in each coordinate. There are at least $(P/(2l))^4$ disjoint copies. In the numerator use their total cost and normalized Haar measure. In the denominator restrict every link to a ball of radius $c/\sqrt\beta$ at the identity, as in [the cell proof](good-cells.md#1-the-exceptional-set), then take the replication root. This gives the asserted probability estimate with a volume-independent constant.

Apply it to $n\le1+\eta$, or to the joint exception in (4), choosing $\eta$ sufficiently small for the stated slack. The first estimate in the introduction follows by a union bound over $4(R/a)^4$ links at fixed $R$. Integrate (4) over the actual exteriors and sum to get (1).

## 4. Which resolvents can now be compared?

Put $\lambda=3\pi^2 a^2/(8h^2)$ and $\tau=(\beta/3)\lambda$. For any positive generator $K$ define

$$
 \mathcal D(K,t;g)=\langle g,K(K+t)^{-1}g\rangle
                =\inf_f\{\|g-f\|^2+\langle f,K f\rangle/t\}.
$$

For a bounded input, the minimizer at $(A_I,\tau)$ has supremum norm at most $\|g\|_\infty$ by Markov contraction. Use it in the other infimum with (1). In the reverse direction the [disjoint divergence proof](divergence.md#the-two-geometries) restricted to $I$, holding its exterior fixed, gives $H_I\ge A_I/(A_I+6\beta)$. The proof uses only the plaquettes incident to the varied links, with the same or smaller off-diagonal row sums. By operator monotonicity,

$$
 \begin{split}
 \frac{\mathcal D(A_I,\tau;g)}{\max(1+\lambda,18)}
  &\le \mathcal D(H_I,\lambda;g) \\
  &\le C_\varepsilon\mathcal D(A_I,\tau;g)
       + C_\varepsilon\lambda^{-1}|I|\|g\|_\infty^2
                      e^{-(c_2-\varepsilon)\beta}.              \tag{7}
 \end{split}
$$

Indeed the lower multiplier on $A_I$ is $x/[(1+\lambda)x+6\beta\lambda]$. The lower inequality requires no boundedness and applies to the **full** generators. In particular $\rho_{\rm link}\ge \rho_{\rm diff}/18$.

For an arbitrary fixed finite list of the [normalized](directional.md) $G_j$, take the bounded matched inputs first. At each fixed $j$ the normalizations are bounded below on the ordered tails and the $L^2$ replacement error goes to zero with matching. Both multipliers have norm at most one. For any deterministic $I$ in at most $O_{R,j}(a^{-\theta})$ layers, with

$$
                  0\le\theta<b_0c_2-5=0.39992\ldots ,
$$

the last term tends to zero at fixed period and matching level. Remove the level after period growth at each finite list. Thus the two restricted loss tests are equivalent up to fixed factors there. A positive upper average for the restricted link test would prove the requested **full** diffusion estimate by $A\ge A_I$ and operator monotonicity. This does not assume that a near-slice trial attains the full loss.

For all links, the factor $|I|/\lambda$ costs $O_R(a^{-6})$. The bound in (1) would require an exponent greater than $6/b_0=7.17789\ldots$ to discard that error by the same argument. The simultaneous typical statement at the start therefore cannot justify a full reverse comparison at this clock.

## 5. Converting actual conditional fluctuations into tangents

Let $q_e$ be any bounded one-link fluctuations with $E_e q_e=0$, depending on arbitrary other links, and put $Z=\sum_e q_e$. For each exterior solve the mean-zero conditional equation $A_e u_e=q_e$ and take $z_e=d_e u_e$. Then $d_\omega^{\ast} z=Z$ on the full law by conditional integration by parts. The solution is measurable, for instance by the centered conditional heat integral, with finite uniform inverse bound at every fixed cutoff. No exterior derivative is taken. Equations (4) and (6) on typical exteriors and [the worst path bound](local-variance.md#from-paths-to-a-variance-bound) on the rest give

$$
 \|z\|^2\le
 \frac{C_\varepsilon}{\beta}\sum_e\|q_e\|^2+
 C_\varepsilon e^{-(c_1-1/2-\varepsilon)\beta}\sum_e\|q_e\|_\infty^2 .       \tag{8}
$$

Indeed $\|d_eu_e\|^2$ on the fibre equals $\langle q_e,A_e^{-1}q_e\rangle$. This construction preserves **all** the cross terms in $\|Z\|^2$. The [dual test](resolvent.md#direct-use-on-the-moving-boundaries) therefore gives, for the full normalized mean $g$,

$$
 \mathcal D(A,\tau;g)\ \ge\
 \frac{|\langle g,Z\rangle|^2}{
 \|Z\|^2+C_\varepsilon\lambda\sum_e\|q_e\|^2+
 C_\varepsilon\tau e^{-(c_1-1/2-\varepsilon)\beta}\sum_e\|q_e\|_\infty^2} .
                                                                    \tag{9}
$$

The numerator only receives terms from the two slices supporting $g$. Other terms can improve the denominator by cancellation. For example, with $\|Z\|=1$ the last cost is $o(1)$ even on the whole lattice if $\sup_e\|q_e\|_\infty=O_R(a^{-p})$ with $2p<b_0(c_1-1/2)-2$. One still has to achieve a nonvanishing normalized overlap with $\lambda\sum_e\|q_e\|^2$ bounded on enough depths. Typical conditional Poincaré constants do not give that overlap.
