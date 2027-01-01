# How far can the extra color transmit a signal on the Wilson path?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](angular-exchange.pdf) · [Projected links](sphere-force.md) · [Earlier exchange argument](spin-screening.md)

On the joint gauge and vector law one can bound the part of a correlation transmitted by the extra sphere variables while the old links are fixed. The resulting estimate holds in expectation over the **actual** old-link marginal. It includes arbitrarily many rough faces and gives an interaction range of order $\sqrt{1+b/\kappa}$ in lattice units, with a polynomial prefactor, for

$$
                       \kappa\ge C_0\sqrt{b\log b}.
$$

Here $b$ multiplies the unnormalized real Wilson trace. The estimate has no additive remainder. Such a remainder could dominate the signal at long physical delays.

The proof adapts the two-copy exchange of [the Wilson time layer](spin-screening.md) to a four-dimensional sphere integral. The key local step is a positive splitting of the true face weight. It cuts the **linearized curl** separately from the angular displacement. A bound on the displacement alone would lose part of the hopping interval. We give a path estimate that allows even zero weights on some choices of the exchange signs.

## 1. Statement

Take $N=n+1$ with $n\ge2$ fixed. Use the fixed-length fundamental Wilson and Higgs law on a periodic four-cube of even side $L\ge4$. In unitary gauge disintegrate each positive link by [the section (2)](sphere-force.md#2-a-section-adapted-to-two-colors),

$$
      U_e=s(z_e)\widehat h_e,\qquad
      z_e\in S^{2n+1},\qquad \widehat h_e=\operatorname{diag}(h_e,1),
      \qquad h_e\in SU(n).
$$

Use the inverse of the whole link for reverse orientation. Relative to product Haar and sphere probabilities the density is proportional to

$$
        \exp\left[-b\sum_p S_p(U)-\kappa\sum_e V_e\right],
   \qquad S_p(U)=N-\Re\operatorname{tr} U_p,\qquad
                V_e=1-\Re z_{e,N}.
$$

Write $\mu_h$ for the conditional law of the $z$ given all the $h$, and $\mathbb E_h$ for the expectation using the marginal of these $h$ in the same integral. Let $d$ be graph distance between positive links, with two distinct links adjacent if they lie on a common face. Balls of radius $l$ have at most $C(1+l)^4$ links.

**Theorem.** There are constants depending only on the fixed color number such that for $b$ sufficiently large and $\kappa\ge C_0\sqrt{b\log b}$, any two deterministic sets $S,T$ of links satisfy, with $R=1+b/\kappa$,

$$
 \boxed{\quad
   \mathbb E_h\left\Vert \mu_h(z_S,z_T)
                 -\mu_h(z_S)\otimes\mu_h(z_T)\right\Vert _{\rm TV}
       \le C b^A\min(|S|,|T|)\exp[-c\,d(S,T)/\sqrt R].
       \quad}                                                     \tag{1}
$$

Total variation is between zero and one. The estimate for intersecting sets is immediate. The theorem includes $SU(2)$ to $SU(3)$ and $SU(3)$ to $SU(4)$. On the logarithmic Wilson refinement and at fixed positive physical separation it gives decay faster than any power of the mesh, even for sets filling whole spatial slices. Section 7 allows an arbitrary common set of pinned sphere variables and a local old-link buffer. The old-link marginal can still transmit its own signal. No estimate on the rate of that signal is assumed here.

## 2. A positive splitting on each face

Use radial coordinates $y_e=\sqrt{2\kappa V_e}\,\omega_e$ with $\omega_e$ the transverse unit direction, including the imaginary last component. The onsite density is a constant times

$$
    \exp(-|y_e|^2/2)
     \mathbf1_{|y_e|\le2\sqrt\kappa}
               (1-|y_e|^2/(4\kappa))^{(2n-1)/2}.
$$

This follows by writing $|y|=2\sqrt\kappa\sin(\theta/2)$ and using the spherical angular density. Choose

$$
         H=D\sqrt{\log b},\qquad \delta=\sqrt b\,H/\kappa .
$$

We will first fix the large constant $D$, then choose $C_0$ so that $\delta$ is sufficiently small. In particular $H=o(\sqrt\kappa)$.

For an old plaquette put $g_p=\sqrt b\,(\widehat h_p-I)$. Call the face regular if $|g_p|\le H$, where matrix lengths are Frobenius lengths. Expand the actual chord on the product of the four balls $|y_e|\le H$ as

$$
  \sqrt b\,(U_p-I)=g_p+B_p y+u_p(y).
$$

Here $B_p$ is the linear part with norm at most $C\sqrt{b/\kappa}$. In the following derivatives only the four incident displacements occur. The analytic north-pole section gives

$$
     \Vert \nabla^j u_p\Vert\le C\delta H^{1-j},
                   \qquad 0\le j\le2 .                            \tag{2}
$$

Indeed in coordinates $y_e/\sqrt\kappa$ the second derivatives of the unscaled chord are bounded on a fixed chart and the remainder has zero value and first jet. These estimates are uniform in all old links.

Use real matrix scalar products. With $\zeta=B_p y$ the face action equals

$$
 b S_p(U)=\tfrac12|g_p+\zeta|^2+\Phi_p(y,\zeta),\qquad
 \Phi_p=(g_p+\zeta)\cdot u_p+\tfrac12|u_p|^2.
$$

Regard $y,\zeta$ as independent when estimating derivatives. For $|\zeta|\le2H$ on a regular face the derivatives of $\Phi_p$ through order two cost $C\delta H^{2-j}$ at order $j$. For $|\zeta|\ge H$ we have $\Phi_p\le C\delta|\zeta|^2$. Take a smooth cutoff $\chi$ equal to one on the unit ball, zero beyond the ball of radius two and between zero and one throughout. Put

$$
   \widetilde\Phi_p(y,\zeta)=
        \chi(\zeta/H)\Phi_p(y,\zeta)
       +(1-\chi(\zeta/H))\,C_1\delta|\zeta|^2 .
$$

Choose $C_1$ to dominate the preceding large-argument estimate. Thus $\widetilde\Phi_p\ge\Phi_p$ everywhere on the displacement balls, with equality for $|\zeta|\le H$. Its joint Hessian has norm at most $C\delta$, by (2) and the two cutoff derivatives. In particular on setting $\zeta=B_p y$ its second variation in a direction $v$ is at most

$$
            C\delta\left(\sum_{e\in p}|v_e|^2+|B_p v|^2\right)     \tag{3}
$$

in absolute value. No factor $b/\kappa$ multiplying the first summand is needed.

Write $w_p=\exp[-b S_p(U)]$. On a regular face define

$$
   w_p^0=\prod_{e\in p}\mathbf1_{|y_e|\le H}
       \exp\left[-\tfrac12|g_p+B_p y|^2-\widetilde\Phi_p(y,B_p y)\right]
$$

using zero outside the product of balls. On any other face put $w_p^0=0$. In all cases $0\le w_p^0\le w_p$. Call the positive difference $w_p-w_p^0$ the activated part.

**Where can activation occur?** There is a fixed small $c_2>0$ such that an activated face has at least one of

$$
      \sqrt b\,\Vert U_p-I\Vert>c_2H,\qquad
               |y_e|>c_2 H\quad(e\in p).                          \tag{4}
$$

For the proof assume all these variables are small. Transport the four section factors successively past the old links. Their linear tangents have only an imaginary scalar on the top diagonal block by [the section expansion](sphere-force.md#2-a-section-adapted-to-two-colors). Therefore the top block of $U_p$ is $(1+i\lambda)h_p+O(v)$, with $v=\sum_{e\in p}V_e$ and $|\lambda|\le C\sqrt v$. Put $d_p=\Vert h_p-I\Vert$ and $a_p=\Vert U_p-I\Vert$. First $d_p\le a_p+C\sqrt v=o(1)$. The scalar part of $h_p-I$ has norm $O(d_p^2)$ by unimodularity near identity. Projecting the top block to its traceless part gives

$$
     a_p\ge d_p-C(d_p^2+d_p\sqrt v+v),\qquad d_p\le C(a_p+v).
$$

Consequently $|g_p|\le C(c_2+c_2^2\delta)H$ and $|B_p y|\le\sqrt b\,a_p+|g_p|+C c_2^2\delta H$, using the quadratic zero of $u_p$. For $c_2$ small both are at most $H$, so $w_p^0=w_p$. This proves (4).

## 3. Simultaneous probabilities in the original law

For arbitrary prescribed distinct faces $P$ and links $E$, the true law satisfies

$$
   \mathbb E\exp\left[\tfrac b2\sum_{p\in P}S_p(U)
                   +\tfrac\kappa2\sum_{e\in E} V_e\right]
                   \le (C b)^{C(|P|+|E|)} .                      \tag{5}
$$

To check it, use the through-site chessboard comparison of [the center calculation, Section 5](center-reconstruction.md#5-a-joint-action-tail-on-the-original-torus). At opposite site planes the two halves are conditionally independent and reflected copies given the boundary link arrays. Link reversal leaves $1-\Re(U_e)_{NN}$ invariant. Allocate one fourth of a face insertion to each containing cell and one eighth of a link insertion to each containing cell. Every replicated single-cell numerator is bounded by the partition function at half both couplings, since the total assigned coefficient on any face or link is at most half the original one. Taking the chessboard roots costs at most the $L^{-4}$ power of this partition ratio per nonconstant cell, with at most $4|P|+8|E|$ such cells.

For the ratio, in the denominator constrain each old link within $c/\sqrt b$ of identity and each sphere variable within $c/\sqrt{\max(b,\kappa)}$ of its pole. The action per site is bounded and each Haar probability has the local power given by its dimension. In the numerator drop the plaquette term, leaving $O(\kappa^{-(2n+1)/2})$ per sphere by the polar integral. All powers of $\kappa$ cancel or leave powers of $b$. This proves (5) uniformly even for $\kappa\gg b$.

Given $h$, take two independent sphere samples $y,y'$. For each face use the exact positive decomposition

$$
 w_p(y)w_p(y')=
 w_p^0(y)w_p^0(y')+
          \left[w_p(y)w_p(y')-w_p^0(y)w_p^0(y')\right].
$$

Record which faces use the bracket. Call their set $\mathcal B$ and write $D_{\mathcal B}$ for the links incident to them. Restoring both parts gives precisely the two-copy law conditional on $h$.

For any prescribed $q$ distinct links,

$$
   \mathbb P(\text{all } q\text{ links lie in }D_{\mathcal B})
          \le (C b^{C}\exp[-c H^2])^q .                           \tag{6}
$$

The probability includes $h$ with its true marginal. For each of the $q$ links choose a witnessing incident face, one of the two samples and a test in (4). This costs at most a constant to the power $q$. Each single test can witness only a bounded number of links, hence at least $c q$ distinct sample-tests are needed. In a single sample use (5) and Markov. For the two samples together use Cauchy–Schwarz between the two joint events. Each marginal separately has the original Wilson and sphere law. No independence of the samples after averaging over $h$ is asserted. Thus the right side of (6) can be made $b^{-M q}$ for any fixed $M$ by the choice of $D$ and then of $C_0$.

## 4. Integrating between the exceptional faces

Freeze the unordered pair of values on each link in

$$
                     \mathcal F=S\cup T\cup D_{\mathcal B}.
$$

One sign per frozen link chooses their order. The activity record and $h$ are also held fixed. This is the two-copy exchange of [the Wilson time layer](spin-screening.md#2-conditional-exchange-on-the-frozen-groups), here without any center identification. The sign weights result by averaging over the independent swaps on the frozen links in the two-copy reference measure, then integrating the remaining links. This works also if some values coincide.

Every bracket weight is a nonnegative function of the signs on its four frozen links, invariant under their simultaneous reversal. Treat it as a hard interaction, allowing zeros. A face outside $\mathcal B$ uses $w_p^0$ in both copies. For records of positive conditional density every frozen link that enters such a face is in the displacement ball in both copies. Frozen links with either value outside the ball cannot enter such a face. Every unfrozen link has all its incident faces of this type. Thus the active domain in each copy is **the same product of balls** $|y_e|\le H$, for every orientation of the frozen values. The unactivated frozen-only factors can also be treated as hard interactions. All remaining sign dependence comes from a product of two positive integrals over those balls. If a pair has equal values one may choose its order by an independent fair sign.

Let $Z(v)$ be one integral with ordered frozen boundary values $v$ and write $W$ for its negative log integrand. For $D$ fixed and $C_0$ sufficiently large, (3) and the bounded number of incidences give

$$
   \nabla^2 W\ge \tfrac12 I,\qquad
   \sup_i\sum_j\Vert (\nabla^2 W)_{ij}\Vert\le C R .               \tag{7}
$$

Indeed the quadratic curl energy supplies $\sum_p |B_p v'|^2$ on any test tangent $v'$ with zero exterior entries. The onsite quadratic gives the identity, and the negative logarithm of the radial Jacobian has nonnegative Hessian bounded on the balls. The estimate holds uniformly throughout the product of boundary balls. Only links on a common face can have a nonzero off-diagonal block.

We specify the weighted covariance bound used below. On this product of balls, for functions $f,g$ with gradients supported a distance $l$ apart, using normalized Gibbs $L^2$ norms, one has

$$
       |\operatorname{Cov}(f,g)|\le C e^{-c l/\sqrt R}
                  \Vert\nabla f\Vert_2\Vert\nabla g\Vert_2 .        \tag{8}
$$

For the proof use the [weighted Neumann argument](coarse-seams.md#3-integrating-out-the-active-variables). Solve $(-\Delta+\nabla W\cdot\nabla)u=f-\mathbb E f$ with zero normal derivative on each boundary. Give every component at a link the weight $w_i=\exp(c d(i,\operatorname{supp}\nabla f)/\sqrt R)$. Differentiate the equation and test against $w^2\nabla u$. The derivative-square term is nonnegative, as is the second fundamental form at each sphere boundary since all coordinates in that ball have a common weight. In the symmetric part of the conjugated Hessian each off-diagonal block changes by at most its norm times $\cosh(c/\sqrt R)-1$. By (7) the resulting operator error is at most $1/4$ for small $c$. Hence $\Vert w\nabla u\Vert_2\le4\Vert\nabla f\Vert_2$. Testing the original equation against $g$ gives (8). For the product corners the calculation follows first on products of Neumann eigenfunctions of individual balls and then by graph-norm approximation as in the cited proof. The drift is smooth and bounded in each fixed box, and no limiting regularity assertion is needed.

Write $J(\sigma)$ for the logarithm of the product of the two active integrals on frozen sign assignments. Its mixed difference between two distinct signs $i,j$ satisfies

$$
   \sup_\sigma|\Delta_i\Delta_j J(\sigma)|
                    \le C b^A e^{-c d(i,j)/\sqrt R}.             \tag{9}
$$

For each integral interpolate the two frozen values on straight chords. The mixed derivative of $\log Z$ is the covariance of the two boundary derivatives of $W$ minus the mean of its mixed derivative. The latter is zero unless the two links have a common face. The gradients of the boundary derivatives use only neighbors and have norm at most $C R H$, by (3), the direct quadratic Hessian and the boundary chord lengths. The direct mixed term costs at most $C R H^2$. Apply (8) and integrate over the interpolation square. No hard sign factor is differentiated. In particular (9) holds even at assignments where a separate bracket factor vanishes. The power $A$ can be chosen independently of $D,C_0$, since $R\le1+b$ and $H\le b$ for sufficiently large $b$.

## 5. Paths of exchanged links

We detail the passage from (9) to (1). A direct expansion in individual sign interactions will suffice, so there is no need to divide by a conditional probability of an allowed sign assignment.

Order the frozen links once. Telescope $J$ from the all-plus configuration by introducing the signs in order. The term introduced at $i$ is the difference with $\sigma_i$ switched from plus to its current value, with all later signs fixed to plus. In that term initially keep all earlier signs at plus, then introduce them one distance shell at a time about $i$. The shell of radius $l\ge1$ changes the term by a function supported in the ball of radius $l$, of supremum at most

$$
                   C b^A (1+l)^4 e^{-c l/\sqrt R}
$$

by telescoping the shell sites individually in (9). Average every resulting term with its simultaneous sign reversal. Their sum is unchanged since $J$ is even. Each radius-zero term is now a constant.

For a resulting even function $f$ on a ball write

$$
                  e^f=e^{\min f}(1+w),\qquad
                  w=e^{f-\min f}-1\ge0 .
$$

Conditionally on the signs activate these ball interactions independently with probabilities $w/(1+w)\le\operatorname{osc}f$. Keep all hard factors active. Conditional on the resulting graph of interactions, the sign weight is invariant under reversing any connected component, since every selected factor is even under simultaneous exchange of all its arguments. The graph has the frozen links for vertices. Each active ball joins all frozen links in it, and each hard factor joins its own frozen support.

In particular, on the event that there is no path between $S$ and $T$, swapping every component meeting $T$ leaves the $S$ values in the first copy fixed and exchanges the two $T$ values. Thus for **any** bounded joint test the difference between using the $T$ values from the first and the second copies has zero conditional expectation on this event. Before revealing the record the latter reading uses the product of marginals. The probability of a connection therefore bounds total variation, also when the test depends on $h$.

For a pair of prescribed frozen vertices $i,j$, the sum of the upper activation probabilities over all possible interactions containing both is bounded by

$$
                  K_{ij}=C b^{A_1} e^{-c_1 d(i,j)/\sqrt R}.
$$

Indeed a hard edge has length at most one. A ball must have radius at least half the distance, and at most $C(1+l)^4$ centers are possible at each radius. Absorb the geometric tail and polynomial counts into the displayed power and reserve half its distance exponent when summing a row. A shortest path between the sets uses distinct vertices and distinct interactions. If it contains $q$ internal vertices, all of these are in $D_{\mathcal B}$ since otherwise there is a shorter path. Conditional independence of the auxiliary activations at fixed signs gives the product of the $K_{ij}$ as a path bound after summing possible distinct interactions. Allowing all choices in that positive sum only increases it. This estimate is uniform over the frozen values and signs. The further probability for its prescribed internal vertices is at most $b^{-M q}$ by (6).

Finally

$$
       \sup_i\sum_j K_{ij}e^{c_1 d(i,j)/(2\sqrt R)}
                              \le C b^{A_2}.
$$

Choose $M>A_2+1$ before $D,C_0$. The sum over all paths from $S$ to $T$ is bounded by

$$
        |S|\,e^{-c_1 d(S,T)/(2\sqrt R)}
                        \sum_{q\ge0}(C b^{A_2})^{q+1}b^{-M q}.
$$

Interchange the endpoints and use the smaller count. This proves (1).

## 6. The interaction left on the old variables

Let $\Psi(h)$ be the logarithm of the unnormalized sphere integral at fixed old links. For left link derivatives at $i,j$ with unit Lie directions, the mixed derivative is a direct local expectation plus the covariance of two Wilson derivatives. The direct term vanishes beyond graph distance one. Each Wilson derivative is bounded by $C b$ and reads only the finitely many faces through its link. The section depends only on the sphere displacement, so this differentiation never differentiates its pole. Equation (1) gives

$$
       \mathbb E_h|\partial_i\partial_j\Psi(h)|
                 \le C b^{A_3}e^{-c_3 d(i,j)/\sqrt R}.             \tag{10}
$$

In the same way, the response of any bounded fixed-support sphere reading to a distant link variation or to a distant part of the hopping action has this averaged decay, with its corresponding local coefficient. At a fixed positive physical distance the sum of (10) over all such distant links tends to zero faster than any power of the refinement scale.

This is an annealed estimate with an **absolute value before averaging**. It permits arbitrary rough old links in the measure. It is not a uniform assertion about imposing a worst-case old configuration. The nearby part of (10) can still have substantial strength, and an interpolation of the fields can leave the set sampled by this law. To propagate a physical gap one must still control the correlation of the conditional means, its summed response to the changed marginal, and the matching of the two physical endpoints.

## 7. A separating annulus suffices

The same proof lets one integrate over the unobserved old links as well. Choose a deterministic set $A_0$ of old links to reveal. Suppose the unobserved links lie in $S\cup T$, with $d(S,T)>3$. At a link $e$ write $Y_e=z_e$ if it was revealed in the old variables, and $Y_e=(h_e,z_e)$ otherwise. For $\nu$ the conditional law given $h_{A_0}$ one has

$$
 \mathbb E\big\Vert \nu(Y_S,Y_T)-\nu(Y_S)\otimes\nu(Y_T)\big\Vert _{\rm TV}
       \le C b^A\min(|S|,|T|)\exp[-c\, d(S,T)/\sqrt R].            \tag{11}
$$

In particular this compares the two old-link regions when only a separating annulus of old links has been fixed.

To prove (11), take two independent copies conditional on $h_{A_0}$. Enlarge $S$ and $T$ by one link step each. On every face containing an unobserved old link keep the entire pair of weights as a hard interaction. Such faces have their full supports inside the enlarged endpoint sets. Elsewhere perform the same positive split. At a frozen unobserved link exchange $(h_e,y_e)$ as a pair, and at the others exchange just $y_e$. The joint reference is still invariant under all these swaps. In particular every face touching an active variable has all its old links fixed and common. Its boundary argument remains in the same balls for every choice of signs. Equation (7) and the sign bounds are unchanged. Each link strictly internal to a shortest path between the enlarged endpoint sets still requires a genuine activation. Each copy separately has the original joint marginal after averaging, so (6) still applies. The bounded enlargement costs only a change of constants.

**Common pins.** Equation (11) still holds with an arbitrary deterministic set $P$ of sphere variables $z_P$ revealed as well. This includes (1) with such additional conditioning. Average over the actual joint law of all revealed values. To see it, draw two independent samples given $h_{A_0},z_P$. Each sample separately still has the original joint marginal after averaging, so (6) applies without change. Keep the pinned coordinates fixed and common. Where the old link is also fixed, omit that link from the exchange graph entirely. Where the old link is unobserved, swap its old values at the pin using the endpoint sign on that link. In every case the pinned sphere value stays unchanged. A pin outside its displacement ball forces every incident face to be activated or already hard. All other pins enter the clean integrals simply as fixed arguments in the same balls. Restricting (7) to the remaining variables preserves its Hessian and range bounds. The hard factors are still invariant under simultaneous reversal of the signs they use. A shared pin does not connect two factors by a sign. This proves the claimed extension. It does not impose a uniform estimate on arbitrary prescribed values of the pins.

Let $S_l$ denote the links within $l$ steps of $S$. With only $h_{S_l}$ revealed, take $T$ to be the complement of $S_l$. Marginalizing (11) to $z_S$ and $h_T$, then disintegrating with respect to the second coordinate, proves

$$
 \boxed{\quad
 \mathbb E_h\big\Vert \mu_h(z_S)-\mathbb P(z_S\mid h_{S_l})\big\Vert _{\rm TV}
                 \le C b^A |S|\exp[-c\,l/\sqrt R].\quad}           \tag{12}
$$

This supplies a local function of old links approximating each conditional mean, with the original joint weights used on both sides. No replacement of an exterior by a prescribed flat field is involved. Likewise, taking only $h_{S_l\setminus S}$ as given in (11) proves the same estimate for the mean total variation distance of the two laws of $h_S$ conditioned respectively on all old links outside $S$ and only on this annulus.

**Local sampling with earlier observations.** For any disjoint deterministic link sets $S,P$ we have

$$
 \begin{split}
 &\mathbb E\big\Vert \mathbb P(z_S\mid h,z_P)
          -\mathbb P(z_S\mid h_{S_l},z_{P\cap S_l})\big\Vert _{\rm TV}\\
 &\hspace{35mm}\le C b^A |S|\exp[-c\,l/\sqrt R].
 \end{split}                                                     \tag{12a}
$$

Use the common pins $P\cap S_l$ in (11), and on the far side retain $h_T$ and $z_{P\setminus S_l}$. Disintegrating as before gives (12a). For a list of mutually separated sets $S_i$ at pairwise distances greater than $l$, all disjoint from $P$, compare the joint conditional law of their spheres given $h,z_P$ with the product of the local laws on the right of (12a). The mean total variation error is bounded by the same expression with $\sum_i|S_i|$ in place of $|S|$. Indeed expose the sets in order and apply (12a) with all earlier sets added to $P$. They leave the local law unchanged by separation. Telescope with the true conditional kernels on the earlier sets, so that each error is averaged with its actual distribution. No joint product structure is assumed of the old links.

## 8. Localizing the two-delay force

Use the [straight comparison](wilson-transition.md#1-the-measured-force-on-the-upward-segment) on the portion satisfying (1)'s hypotheses, with $b$ still per unnormalized trace. In increasing upward parameter $\tau$ at unit speed in hopping, write $Q=\partial_\tau\log w$ for the derivative of the unnormalized log weight. Assume bounded bare slopes. The sum $Q=\sum_a q_a$ has $O(\mathcal V)$ bounded terms of fixed range with $\mathcal V=L^4$. Let $F_i$ be bounded, parameter-independent marks on two link sets $S_i$ at distance at least $4l$. Assume $\Vert F_i\Vert_\infty\le1$ for convenience. Write

$$
    m_i(h)=\mathbb E[F_i\mid h],\qquad
    m_{i,l}(h)=\mathbb E[F_i\mid h_{(S_i)_l}],
    \qquad
    Q_l(h)=\sum_a\mathbb E[q_a\mid h_{(\operatorname{supp}q_a)_l}].
$$

The expectations here use the current law, and $\partial_\tau$ below is taken at fixed values of the specified old links and at fixed sphere coordinates $z$ in the integrals. The rescaled coordinates $y$ used for (7) depend on the hopping. Differentiating a normalized integral gives the covariance with $Q$. Uniformly for $l$ larger than a fixed constant,

$$
 \begin{split}
 \mathbb E_h|m_i-m_{i,l}| &\le C b^A |S_i|e^{-c l/\sqrt R},\\
 \mathbb E_h|\partial_\tau m_i-\partial_\tau m_{i,l}|
            &\le C b^A\mathcal V^2 e^{-c l/\sqrt R},\\
 \mathbb E_h|\mathbb E[Q\mid h]-Q_l|
            &\le C b^A\mathcal V e^{-c l/\sqrt R}.
 \end{split}                                                       \tag{13}
$$

The first and last estimates follow from (12). For the derivative compare the conditional covariances with each $q_a$. For terms within $l/2$ of the mark, apply (12) also to the product with the term, using their common available buffer of at least $l/2-O(1)$. If conditioning on more links than this local buffer specifies, the $L^1$ error costs at most an additional factor two by conditional contraction. For farther terms each conditional covariance has small mean absolute value, by (1) with all old links fixed or (11) with all unobserved links included on the far side together with the term. The size of one mark is at most $4\mathcal V$, giving (13) after summation.

For a pair of separated marks the original derivative therefore has the form

$$
 \begin{split}
 \partial_\tau\mathbb E[F_1 F_2]
    ={}&\operatorname{Cov}_h(m_{1,l}m_{2,l},Q_l)
       +\mathbb E_h[(\partial_\tau m_{1,l})m_{2,l}
                         +m_{1,l}(\partial_\tau m_{2,l})]\\
       &+O(C b^A\mathcal V^2 e^{-c l/\sqrt R}).
 \end{split}                                                       \tag{14}
$$

Indeed, condition first on all old links. In the marginal contribution replace the conditional mean of $F_1F_2$ by $m_1 m_2$ using (1) and $|Q|\le C\mathcal V$. In the mean conditional covariance, for each term $q_a$ split the more distant mark from the other two local factors using (1). Its distance from their union is at least $2l-O(1)$. The covariance of the distant mark with $q_a$ has the same error. Thus the conditional term is $\mathbb E_h[(\partial_\tau m_1)m_2+m_1(\partial_\tau m_2)]$ up to the displayed error. Apply (13), using $|\partial_\tau m_i|+|\partial_\tau m_{i,l}|\le C\mathcal V$ by their covariance formulas, to finish.

For $b$ comparable to $\log L$, the choice $l=\lceil\sqrt R\,(\log L)^2\rceil$ makes the errors smaller than any fixed power of $1/L$ and takes vanishing physical radius. The control persists after integration over a parameter interval of length $O(b)$ and normalization at fixed positive floors for each delay. The remaining terms are local **effective** marks and forces in the actual old-link marginal. They are still summed over the box. In particular (14) does not bound the cancellation required between the two normalized delays. It excludes transmission over a fixed physical distance through the hidden angular sector alone in this range of hopping.
