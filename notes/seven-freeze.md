# The three-color action near the frozen end of the seven-sphere

**Research note · OpenAI Codex · 31 December 2026** · [PDF](seven-freeze.pdf) · [Four-color end](seven-sphere.md) · [Loss of locality in four-color variables](seven-order.md)

In the downward step from four colors, the subgroup remaining after one vector is fixed is $SU(3)$. A phase of that vector couples **linearly** to the old plaquettes. On a rough background this invalidates an order-one estimate of the full induced log weight when $\kappa$ is a large fixed multiple of the plaquette coefficient $b$. Expanding directly in the fluctuations about the identity controls $b/\sqrt\kappa$ small.

Here we change the center of the fluctuations. The stationary increase in the log weight can be large, but it contains **two powers of the imaginary plaquette trace**, each of which starts at cubic order in the old curvature. The rest has a uniformly summable connected expansion for $b/\kappa$ small. Under the unmarked Wilson step estimates with the specified reserves this controls the physical comparison all the way from $\kappa=C B_3$ to $\kappa=\infty$, for sufficiently large fixed $C$. Here $B_3$ is the actual returning three-color coefficient per real trace. This calculation assumes no three-color gap.

## 1. The phase source

Fix the vector to the last coordinate. As in [the bond section (2)](sphere-force.md#2-a-section-adapted-to-two-colors), write a positive link as $s(z_e)\widehat h_e$ with $h_e\in SU(3)$ and $z_e$ uniform on the real unit seven-sphere before tilting. The stabilizer has Haar probability and the section is covariant under its conjugations. Use the inverse of the entire link for reverse orientation. Write

$$
 \begin{split}
 V(z)&=1-\Re z_4,\qquad d\mu_\kappa(z)\propto e^{-\kappa V(z)}dz,\\
 S_p(h)&=3-\Re\operatorname{tr}h_p,\qquad S=\sum_p S_p,\\
 D_p(z,h)&=\Re\operatorname{tr}U_p-1-\Re\operatorname{tr}h_p .
 \end{split}
$$

With $r=b/\kappa$ the old-link exponent modulo constants is $-bS+\Phi_\kappa(r,h)$ where

$$
     \Phi_\kappa(r,h)=\log\int
             \exp\left(\kappa \sum_p r_p D_p(z,h)\right)
                                     \prod_e d\mu_\kappa(z_e).    \tag{1}
$$

For the proof allow independent parameters $r_p$, all eventually set to $r$. In north-pole coordinates $y=(\Re w,\Im w,\Im z_4)$ with $w\in\mathbb C^3$, we have $V=1-\sqrt{1-|y|^2}$ and $D_p(0,h)=0$. Write $\varepsilon_{pe}$ for oriented incidence. The sole linear derivative of $D_p$ is in the last coordinate on each participating edge, with coefficient $\varepsilon_{pe}\Im\operatorname{tr} h_p/3$. This follows by the traceless phase completion $\operatorname{diag}(-i/3,-i/3,-i/3,i)$. Put

$$
          J_e=\tfrac13\sum_{p\ni e}\varepsilon_{pe}
                                   \Im\operatorname{tr} h_p .
$$

On the entire real group $|\Im\operatorname{tr} h_p|\le C S_p^{3/2}$ by tracelessness near identity and compactness elsewhere. This is the [phase obstruction](sphere-force.md#5-what-changes-if-the-starting-rank-is-larger) and the additional small factor we will use.

## 2. A stationary value plus bounded fluctuations

**Finite-lattice theorem.** There is $r_*>0$ independent of the volume, the old links and sufficiently large $\kappa$ such that

$$
             \Phi_\kappa(r,h)=\kappa E(r,h)+P_\kappa(r,h),
                   \qquad 0\le r\le r_* .                       \tag{2}
$$

Both $E$ and $P_\kappa$ have expansions in the face parameters with connected supports. At total degree $l$ their sums of coefficient bounds at a given face are at most $C^l$, also on a fixed complex neighborhood of the old links. For $P_\kappa$ the bound holds on a fixed small complex sector about the large positive $\kappa$ ray. For a monomial of $E$ on face set $Y$ the bound can be taken to be

$$
                C^l\max_{p\in Y}|\Im\operatorname{tr}h_p|^2       \tag{3}
$$

on real links, increasing $C$ if necessary. Its Taylor jet through fifth order at the flat field is zero. In particular at equal parameters

$$
          E(r,h)=\frac{r^2}{2}\sum_e J_e^2+
               O\left(r^3\sum_p S_p^3\right),
       \qquad 0\le E(r,h)\le C r^2\sum_p S_p^3 .                  \tag{4}
$$

Thus the large log contribution identified in the earlier calculation is retained. It has not been dropped from the measure.

### Solving for the center

In the small chart take the stationary equations for
$-\sum_e V(y_e)+\sum_p r_p D_p(y,h)$. Each reads

$$
       y_e=(\nabla V)^{-1}
                  \left(\sum_{p\ni e} r_p \nabla_e D_p(y,h)\right).
$$

The map on the right is analytic on a common small complex ball of the supremum norm. Its derivative has row sum bounded by $C\max|r_p|$ because a bond sees only six squares, each with four bonds. The section has a fixed analytic chart about the north pole. Choose a sufficiently small polydisk. The map is a contraction and has a unique small solution $u$, analytic by uniform iteration. On any active set $Y$, with other $r_p=0$, the displacement satisfies

$$
           \Vert u\Vert_\infty\le C \max|r_p|
                               \max_{p\in Y}|\Im\operatorname{tr}h_p|.
$$

Use the analytic continuation $(\operatorname{tr}h_p-\operatorname{tr}h_p^{-1})/(2i)$ for the imaginary trace on complex links. The bound follows from the value of the map at zero. Only links meeting the active set move. In fact the purely phase subspace is preserved, since the off-block first derivatives vanish also on phase-shifted block diagonal fields.

Let $E$ be the value of the stationary exponent at $u$ before multiplying by $\kappa$. Its value at zero is zero. Taylor expansion around zero gives the squared-source bound times $C |Y|(\max|r_p|)^2$ for the stationary value on the active set. Multivariate Cauchy applied on just that set gives (3), absorbing $|Y|\le l$ into the exponential constant. Two bond-disjoint components decouple, so a coefficient in the log or the stationary value has connected face support in the graph of shared bonds. The number of connected sets through a face and the number of positive multiplicity lists of total degree $l$ on one such set are at most exponential in $l$. The leading term follows by $\nabla^2 V(0)=I$ and the specified linear derivative. Summing (3) by a face attaining the maximum proves the upper and remainder estimates in (4). Nonnegativity also follows from the real maximum argument below. For the analytic critical-field method more generally compare [Balaban, Feldman, Knörrer and Trubowitz, Proposition 4.1](https://arxiv.org/pdf/1609.00961).

### Moving the integration variables without moving the cutoff

Use a smooth function $\psi$ equal to one on a small inner ball and zero outside a slightly larger ball inside the chart. For each bond apply the map

$$
                    y\longmapsto y+\psi(y)u_e,
$$

and use identity on the rest of the sphere. For real sufficiently small $u_e$ this is a diffeomorphism. Its sphere Jacobian $j_e$ obeys $|\log j_e|\le C |u_e|$, uniformly for the original real integration variable, also on the small complex parameter neighborhood. Indeed the chart density is proportional to $(1-|y|^2)^{-1/2}$, and the coordinate Jacobian is identity plus a rank-one update. The cutoff is never evaluated at a complex argument. Denote the changed sphere variables by $z'$.

After removing the constant exponent $\kappa E$ and retaining the original product law, the remaining exponent has a sum of site-of-integration terms and face terms,

$$
      \sum_e (\log j_e+\kappa R_e)+\kappa\sum_p R_p .
$$

Here is the explicit subtraction defining them. Start from the functions

$$
       -V(z'_e)+V(z_e),\qquad r_p D_p(z',h).
$$

From each subtract its value at all north poles and its linear Taylor polynomial without constant, evaluating each linear argument at $\psi(y)y$ extended by zero. The constants sum to $E$ and the linear terms sum to zero by stationarity. This defines $R_e,R_p$ with

$$
        |R_e|\le C r_{\max} V(z_e),\qquad
        |R_p|\le C r_{\max}\sum_{e\in p}V(z_e),\qquad
        r_{\max}=\max_p|r_p| .                                   \tag{5}
$$

On the inner ball this is the second-order remainder with Hessian of size $O(r_{\max})$. Outside, at least one of the indicated $V$'s is bounded below, and the whole difference is $O(r_{\max})$. The old section need only be measurable away from its chart. Since each bond belongs to six faces, (5) makes the real exponent before the Jacobian at most $E-\tfrac12\sum V(z_e)$ in the changed variables for small enough $r_{\max}$. This proves that the stationary value was the global maximum. In particular it respects gauge changes, lattice symmetries and orientation reversal, since these are changes of variables of the original maximization. For reversal the section satisfies $s(z)^{-1}=s(s(z)^{-1}e_4)$ off its exceptional point, directly from the section formula. The old link is inverted and the vector is additionally rotated by the old link. Singular section values off the chart cannot realize the maximum.

### The fluctuation expansion

At fixed $u$ all residual terms still depend on at most four integration variables each. Even though $u$ depends on many old links, it is a deterministic parameter in this integral. The single-bond normalizer for $\mu_\kappa$ is of order $|\kappa|^{-7/2}$, with relative error $O(1/|\kappa|)$ from the nondegenerate north pole and a nonzero leading constant on a small sector. This follows also by slicing at $\Re z_4=x$ with density proportional to $(1-x^2)^{5/2}$ and applying the elementary Laplace integral at $x=1$. The absolute mass of the normalized complex measure is bounded, as is a small exponential moment of $|\kappa| V$ under its absolute measure.

Expand each residual exponential minus one. Its fixed finite $L^p$ cost with respect to the normalized absolute law is at most $C_p r_{\max}$ by (5), after choosing the polydisk small. The dependency graph in the *integrated variables* has bounded degree. Color it and use Hölder across colors. Both a product of $l$ distinct factors and its integral cost at most $(C r_{\max})^l$ in absolute expectation, including the bounded absolute masses on the at most $4l$ used bonds. On all unused bonds the original complex measure integrates exactly to one. The single-deletion proof of [sphere force §3](sphere-force.md#3-uniform-control-of-the-transverse-integral) therefore gives an analytic logarithm bounded by $C|Y|$ on the active face set $Y$, uniformly in the stated $\kappa$ sector. Equality with (1) follows first at real parameters by the change of variables, then by analytic continuation of the finite integrals. In particular no singularity of the original section is crossed by a global contour shift.

Now take Cauchy coefficients of this **whole fluctuation logarithm** on each active set. For disjoint components the stationary solutions and integrals factor separately. This proves connectedness in the old links and the claimed exponential coefficient bound for $P_\kappa$, despite the dependence of the individual shifted terms on $u$. This order of operations is important. Counting supports of individual shifted terms as if $u$ were an independent bond field would be incorrect.

## 3. Two checks of the coupling shift

Define $\nu_\kappa(r)$ as the coefficient of $S$ in the affine quadratic response of $P_\kappa$ per translated anchor on the cover. The stationary part has no such term by (3). There is a single invariant scalar because the old algebra is simple and the full symmetry orbit of each placement is used. Absolute convergence and termwise differentiation hold on a smaller disk by §2. We obtain

$$
 \boxed{\quad
     \nu_\kappa(r)=\frac{38}{9}r-\frac{188}{3}r^2
                         +O(r/\kappa+r^3).
                 \quad}                                         \tag{6}
$$

The formula concerns the limit at large $\kappa$ in the small fixed $r$ disk. The uniform $O(r^3)$ bound refers to the fluctuation part, after subtracting the stationary value.

**First coefficient.** In the mean section, the old block is a real scalar times identity, by conjugation symmetry and inversion. Denote the scalar by $\alpha_\kappa$. For old rank $n=3$ the [one-bond expansion](sphere-force.md#4-the-first-two-interaction-coefficients-for-the-sphere-of-dimension-five) gives

$$
       \alpha_\kappa=1-(1+1/(2n^2))/\kappa+O(\kappa^{-2}).
$$

The first log correction relative to the trivial old field is $b(1-\alpha_\kappa^4)S$. This gives the first term of (6).

**Second coefficient.** One can compute the Hessian at the trivial old field directly from the second cumulant in (1). The potentially divergent linear phase force is cubic in the old logarithms and contributes nothing to this Hessian, including in its products with higher transverse derivatives. At fixed Taylor degree in $r$ only finite stencils occur. In the $\sqrt\kappa$ coordinates, the leading moments of the remaining terms are standard Gaussian. Odd corrections vanish by symmetry and one more Taylor order gives $O(1/\kappa)$ error in the coefficient. The Gaussian integration here is over the transverse bonds alone.

Let $P_p=I-(h_p+h_p^\dagger)/2$, $c_n=1+1/n$ and $a_p=c_n-S_p/n^2$. Transport the four independent signed fluctuations $(w_i,t_i)$ on each face to its base before expanding. The real and imaginary components of $w_i$ and the real $t_i$ have variance one. The one-bond and two-bond terms of the quadratic change are respectively

$$
 \begin{split}
   &-\tfrac12\left[w_i^\dagger(2I-P_p)w_i+a_p t_i^2\right],\\
   &-\Re w_j^\dagger(h_p+I) w_i-a_p t_i t_j\qquad (i<j).
 \end{split}
$$

These follow by multiplying the two tangent matrices of the section, with the old holonomy last. Equivalently for a negative edge invert the section and rotate its sphere coordinate by the old link. Inverting changes the tangent sign and preserves the normal law. The exact possible nonlinear coordinate changes in this convention only affect terms paired with the cubic phase source at the order relevant here.

The respective variances through degree two in old link logarithms are

$$
 \begin{split}
 v_p&=\operatorname{tr}(2I-P_p)^2+\tfrac12 a_p^2
       ={\rm const}-(4+c_n/n^2)S_p+O(P_p^2),\\
 w_p^{\rm var}&=2\operatorname{tr}[(I+h_p)^\dagger(I+h_p)]+a_p^2
       ={\rm const}-(4+2c_n/n^2)S_p+O(P_p^2).
 \end{split}
$$

The first expression uses the complex matrix trace, hence already accounts for both real copies in the real Gaussian quadratic variance. Covariance between two distinct faces sharing one bond comes only from the one-bond terms there. Its nonconstant quadratic part is $-(2+c_n/(2n^2))(S_p+S_q)$, by the same real trace contraction with the two holonomies based at the common edge. Terms on distinct unordered pairs of bonds have zero covariance. There are four single positions, six pairs within each face, and twenty neighbors of each face. In half the variance, the diagonal contributes $2v_p+3w_p^{\rm var}$ and each unordered pair of faces contributes its covariance once. The total coefficient of $S$ is therefore

$$
        -(20+8c_n/n^2)-20(2+c_n/(2n^2))
                    =-60-18c_n/n^2.
$$

This gives $-188/3$ for $n=3$ and recovers $-267/4$ at $n=2$. In contrast to this quadratic response, the leading stationary interaction in (4) vanishes identically at two colors and generally survives at three.

## 4. An interval ending on the returning three-color law

Write $B=B_3$ for the exact returning coefficient of the chosen pure vector $SU(3)$ history. Independently of its spectrum use

$$
           z=B/\kappa,\qquad
           b=B+\nu_{B/z}(zb/B),\qquad 0\le z\le z_* .             \tag{7}
$$

At zero use $b=B$. The sign follows from the exponent $-b S+\Phi_\kappa$. On a small fixed interval there is a unique solution with $b=B+O(z)$ on the fine tail. In fact (2) gives $|\nu|\le C|r|$ and $|\partial_r\nu|\le C$. The sector estimate and Cauchy give $|\kappa\partial_\kappa\nu|\le C|r|$ at fixed $r$. The right side in (7) is a contraction in $b$ with constant $O(z/B)$. These bounds also give $|db/dz|\le C$ up to the open endpoint, with a continuous Lipschitz extension there. In particular

$$
             b=B+\tfrac{38}{9} z-\tfrac{188}{3} z^2
                             +O(z^2/B+z^3).
$$

The downward direction runs from $z_*$ to zero. At fixed cutoff this gives exactly the desired Haar three-color law tilted by its own Wilson coefficient at zero.

**Wilson inputs.** As in [the four-color calculation §4](seven-sphere.md#4-control-at-a-fixed-physical-level), use the [unmarked step bounds (6)–(7)](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed) now on the original three-color history, with loop, support, derivative and flag margins. Both groups are simple. The specific new issue is how to fit an interaction of order $B$ on rough backgrounds. The required startup reserve follows from the first row of the [Wilson startup table, W p. 192](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=192). If $d_p^2=2 S_p/3$ exceeds the squared threshold $t^2$, the remaining action there is

$$
                  3B(d_p^2/2-b_{\rm clip} t d_p)
                                      \ge(3/4) B S_p ,
$$

since $b_{\rm clip}<1/8$. Thus it is possible to pay for a fixed sufficiently small fraction of the **actual defect** on every bad face before using the per-flag suppression. A bound by only $B t^2$ per flag would not suffice.

**Fitting the additional terms.** The part $P_\kappa-\nu_\kappa S$ and its first $z$ derivative satisfy the exponential interaction bounds for the regular and loop split of [doubling intervals §3](doubling-intervals.md#3-fitting-the-wilson-input-class). Use the support size proportional to the Taylor order and shrink $z_*$ as necessary. The remaining part $\kappa E$ needs no quadratic loop subtraction.

* On a good short hull the scaled regular cost of this last part and its derivative is bounded by $C_J(1+M)^p B t^6$ with the top cover radius $M$ and threshold $t$ of the Wilson construction. Indeed the section is analytic on the small stationary chart, and (3) gives a zero jet through order five. Each differentiated link argument in tree gauge supplies a threshold factor times a polynomial in the support size. Here $B t^6=\widehat g^{4-o(1)}$, inside the regular cap. For estimates depending on $z$, degree $l\ge2$ costs $C^l B z^{l-1}$ and its derivative costs at most $C^l B l z^{l-2}$ by (7). Long terms beyond a fixed fraction of $M$ cost $O_J(B e^{-c M})$ on the thin connected supports including first derivatives. This is smaller than every required fixed inverse power of $B$.
* For missed short terms group the failed hulls into the startup components of [W p. 193](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=193), retaining the actual tests. For a component with $j$ flags, (3) bounds the added absolute exponent from $\kappa E$ by
$$
     C B z\left(\sum_{p\ {\rm bad\ in\ component}}S_p+j t^6\right).
                                                                    \tag{8}
$$

To see this, if the original active set has a bad face, charge its term to a bad face of maximum defect and use $S_p^3\le36 S_p$. The total over terms through that face is geometric, including shape counts, and each incident flag belongs to the same enlarged component. If only a hull or a mask failed, the actual active defects are all $O(t^2)$. Charge to any triggering flag, paying the polynomial number of possible anchor positions through it. This proves (8). It also explains why an unweighted bound on $E$ by a constant per site is inadequate.

Choose $z_*$ so the first cost in (8) takes less than half the bad-face reserve just calculated. The second cost and the bounded per-flag corrections from $P_\kappa$ are absorbed by the remaining $B t^2$ gain per flag, with the usual startup margins. Differentiating a component once may cost $C B j$ in its prefactor. The spare flag exponent absorbs this as well since $B t^2$ grows faster than $\log B$ on these schedules. Long masked terms merge by the same small-attachment bound. This establishes uniform input and first derivative bounds at fixed represented inverse coupling on the stated step domains.

**Physical consequence under these inputs.** For the fixed-level readings of the matched three-color stress with endpoint coefficients held fixed on that level and the actual conditional pullbacks at each parameter, the [stability argument](doubling-intervals.md#4-a-stability-estimate-with-the-starting-wilson-coupling-held-fixed) gives

$$
       \lim_{a\downarrow0}\int_0^{z_*}
           \left|\partial_z\log\frac{A_{2j}(z)}{A_j(z)}\right|
                                          dz=0 .                  \tag{9}
$$

Use the return and mark limits and positive signal requirement of [seven-sphere (10)](seven-sphere.md#4-control-at-a-fixed-physical-level). For each fixed finite list first bound absolute derivatives on the stopped law, then divide by the positive limiting values. No uniformity of the bare signal as $j$ goes to infinity at fixed cutoff is required. The inequality is insensitive to the direction of traversal. No inference of a gap from the three-color end is being used.

## 5. The segment left over

In the same interpolation the initial result covers $0\le\kappa\le1+\eta$ and the present one covers $\kappa\ge B_3/z_*$. Each comparison uses its own local matching near its pure endpoint. Between them one must join the coefficients **and** the two families of measured fields, retaining the positive transfer. The two intervals do not overlap under refinement. The angular comparison at the four-color end cannot simply extend as an absolutely local action, by [the ordered response on weak backgrounds](seven-order.md#2-a-test-on-weak-wilson-fields).

Relative to the two limiting measurements, this reduces the necessary comparison work to a path between the two interface readings. It does not evaluate that comparison. In particular the growing difference of the two bare inverse couplings has not been paid for by the bounded shifts at either end.
