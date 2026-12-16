# The Wilson field in a local color frame

**Working derivation · Astra 6.3**

**Use.** The [temporal spin calculation](temporal-spin.md) uses (8) to recover relative color rotations from spatial plaquettes. Its [conditional limit](temporal-spin.md#8-which-electric-information-do-the-two-slices-retain) gives the measured fraction of a microscopic electric energy.

We want to reconstruct a temporal link from the two neighboring spatial slices. At small spacing a spatial plaquette on either slice is small. After normalization, the two readings retain a nonzero cross covariance that measures their relative color orientation. Here we compute the local law and a weighted version of the integration by parts formula needed for averaging those measurements. The argument works in the **unmodified** four-dimensional fundamental $SU(3)$ Wilson probability. It concerns a fixed number of lattice spacings at a time in the first limit, independently of any continuum identification of local fields.

Use positive links, product Haar probability and $S=\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/3)$. Let $T_a$, $1\le a\le8$, be orthonormal in $-\operatorname{tr}(XY)$ and set

$$
     s=\sqrt{3/\beta},\qquad k(V)=\operatorname{proj}_{\mathfrak{su}(3)}
                                     ((V-V^\dagger)/2).
$$

In this note $s$ is dimensionless. Write $N$ for the native side. Take $\beta\to\infty$ with $N/(\log\beta)^2\to\infty$, with the native side divisible by four, as on the [chosen Wilson trajectory](matching.md). Further length conditions for growing windows are indicated separately.

Anchor a finite patch at $o$. Let $H_x$ transport from $o$ to $x$ along a prescribed coordinate path. Define the real eight-vector on a plaquette based at $x$ by

$$
                F_p=s^{-1}\operatorname{Ad}_{H_x} k(U_p).
$$

Use $d$ for the ordinary additive lattice exterior derivative in native units and $d^{\ast}$ for its counting adjoint. For any fixed patch, the $F_p$ converge in all joint moments to a centered Gaussian of covariance

$$
                 \boxed{\quad \mathcal P\otimes I_8,\qquad
                   \mathcal P=d\Delta^{-1}d^{\ast} .\quad}              \tag{1}
$$

Here $\Delta$ is the positive lattice Laplacian on $\mathbb Z^4$, and $\mathcal P$ is the projection onto the closure of link curls in square summable two-forms. The proof below excludes an additional random constant curvature, which the local equations alone need not detect.

## 1. The energy per plaquette

Write $\mathcal Z_N(\beta)$ for the unnormalized Haar integral, $V=N^4$. For each fixed $\lambda>0$ we claim

$$
     V^{-1}\log\frac{\mathcal Z_N(\lambda\beta)}
                         {\mathcal Z_N(\beta)}
                           \longrightarrow -12\log\lambda .
                                                                    \tag{2}
$$

We compare the two integrals using the same boxes, so no value of an infinite determinant is needed.

Partition the vertex set in each direction into intervals of lengths between $l=\lceil(\log\beta)^2\rceil$ and $2l$. Use the resulting disjoint boxes of vertices. For a box with $v$ vertices and $e$ internal edges use an ordered coordinate tree from a corner and fix its transports to identity. Haar integration leaves independent probability Haar on the $q=e-v+1=3v+O(l^3)$ other links and the $v-1$ internal changes of gauge. In this calculation retain only plaquettes wholly within the box. Write $\Delta_{\rm tree}=d^{\ast}d$ on the scalar non-tree variables with tree links zero, using those plaquettes. Its spectrum lies in $[c l^{-8},C]$. Indeed an edge in this slice equals the additive integral about its tree loop. Moving coordinate steps past each other writes this as a sum of at most $C l^2$ plaquette curls with signs. Bound each curl by the full Euclidean norm and sum the squared edge bounds over $O(l^4)$ links. The upper bound follows from bounded incidence. The multiplicative version gives the chord bound $r(U_e)\le C l^2\max_p r(U_p)$ in tree gauge, with $r(U)=\|I-U\|_{\rm HS}/\sqrt3$.

Use $\beta'=\beta$ or $\lambda\beta$ and $s'=\sqrt{3/\beta'}$. Put the non-tree links in exponential coordinates $U_e=\exp(s' A_e)$. On $\max_e |A_e|\le l^{10}$ the weight with respect to Lebesgue measure is

$$
         (c_G(s')^8)^q\exp[-\tfrac12\|dA\|^2+o(1)] .
$$

Here $c_G$ is the Haar density at zero. The error is uniform, since the total Taylor error is at most $C l^4(s' l^{30}+(s')^2l^{20})$. Outside this chart box the multiplicative tree estimate forces an action of at least $c l^{16}$, including links outside the principal chart. The Gaussian integral with the displayed prefactor is at least $\exp[-C l^4(1+\log\beta)]$ by the upper matrix bound. Its own normalized tail is at most $C l^4 e^{-c l^{12}}$, using the inverse matrix bound. Thus the open internal integral is given with relative error $o(1)$ by the whole Gaussian integral with that prefactor. The determinant is identical at the two couplings.

Omitting plaquettes crossing boxes gives the product upper bound for the full integral. For the lower bound keep all the following variables within distance $C s'$ of identity: links joining different boxes, gauge changes at boundary vertices, and non-tree links with both endpoints on the boundary of one box. A plaquette crossing boxes then has action at most a constant at $\beta'$. There are $O(V/l)$ such plaquettes and additional restricted Haar choices, with the latter costing $\exp[-O(V(1+\log\beta)/l)]$. For the restricted non-tree Gaussian coordinates the price per box is at most $C l^3(1+\log l)$ in negative log probability. Their joint marginal covariance has eigenvalues in $[c,C l^8]$, by restriction of the inverse. Integrate its density on a fixed unit coordinate cube. The previously bounded Gaussian tail can still be subtracted at this price. Restoring the small boundary gauges keeps all physical boundary links small. This gives the matching lower comparison, with total error in log per vertex $o(1)$ since $l\gg\log\beta$. The prefactors give $(8/2)\thinspace 3=12$ in (2).

The left side of (2) is convex as a function of $\lambda$. Squeezing its derivative at one between fixed secant slopes gives

$$
             \beta\thinspace \mathbb E[1-\operatorname{Re}\operatorname{tr}U_p/3]
                                         \longrightarrow 2        \tag{3}
$$

by symmetry of the six plaquettes per site. This proof includes all links on the original torus. No global gauge chart or restriction to a trivial background was imposed.

## 2. Uniform moments

On the Wilson cubes, with the side divisible by four as in the measurement history,

$$
                     \mathbb E e^{c\beta r(U_p)^2}\le C .         \tag{4}
$$

Use the [side-two replication](good-cells.md#1-the-exceptional-set) on this positive cylinder. The copies lie on distinct plaquettes. For $c\le1/4$ their product increases the total integral by at most $\mathcal Z_N(\beta/2)/\mathcal Z_N(\beta)$, since each plaquette cost is $\beta r^2/2$. Take the replication root $16/V$ and use (2). This improves the polynomial prefactor in the earlier local bound. It also gives a product estimate for prescribed distinct plaquettes in distinct cells of a common tiling by the chessboard inequality.

Use (4) throughout below. For a single plaquette $|k(U_p)|^2=\|I-U_p\|_ {\rm HS}^2+O(\|I-U_p\|_ {\rm HS}^4)$ in a neighborhood of the identity, with the bound extended by compactness. Hence (3) gives $\mathbb E|F_p|^2\to4$. The scalar color covariance follows from simultaneous gauge rotations at the root and simplicity, so the limiting second moment per color is $1/2$. Every fixed moment of every single transported entry is uniformly bounded. For statements using (4) we take the indicated divisible sides.

## 3. Local score and Bianchi identities

For a link $e$ starting at $x$ let $X_{e,a}$ denote the ordinary left derivative in direction $T_a$. Use also the derivative $Y_{e,a}$ in the field-dependent direction $\operatorname{Ad}_{H_x^{-1}}T_a$ on that link. In a coordinate box of radius $R$ use paths in one fixed order, allowing either sign along an axis. The identities below have errors in every fixed $L^p$ at most $C_p s(1+R)$, provided the box is nonwrapping:

$$
 \begin{split}
        sY_{e,a} S&=(d^{\ast}F)^a_e+\mathcal E_{e,a},\\
        sY_{e,a} F_p^b&=\mathbf1_{a=b}\thinspace d_{pe}+\mathcal E_{e,a,p,b},\\
        dF&=\mathcal E_3 .
 \end{split}                                                     \tag{5}
$$

Here $d_{pe}$ is signed incidence and the last bound is per elementary cube. The index $p$ on $F_p$ is a plaquette. Include a fixed collar for every tested incidence.

For the first line the variation of a plaquette gives its $k$ at the varied link after transport, with the incidence sign. Adjacent path endpoints use frames differing from edge transport by the product of at most $C(1+R)$ elementary rotations, since the last step can be moved through the ordered path by that many swaps. Each chord is $O(s)$ in all fixed moments by (4). Hölder therefore allows replacement by the common plaquette frame at the stated cost. For the second line the derivative of $k$ at identity is the identity on the tangent algebra. At a different plaquette its error costs $C r(U_p)$ in the translated frame, with the same frame comparison. A derivative on the prescribed transport of the plaquette costs at most $C s(1+R)|F_p|$ after scaling. These estimates also give the bound for $s\thinspace \operatorname{div}_ {\rm Haar}Y_{e,a}$, as a scalar with no $F_p$ factor. For the third line use the multiplicative elementary cube identity. Its linear term is the alternating sum of the six transported curvatures. The remaining terms after division by $s$ cost $O(s)$ in fixed moments, by Taylor on the compact group and (4). Changing from the elementary transports to the root frame gives the error in (5).

For fixed tests the first two lines and Haar integration by parts thus yield in any subsequential moment limit

$$
        \mathbb E[F(dv) f(F)]=\mathbb E[\partial_{dv} f(F)]
                                                                    \tag{6}
$$

for finitely supported link arrays $v$, where $F(c)$ denotes contraction with the two-form $c$, colors included. Use polynomial $f$. Moment tightness follows from (4). This is Gaussian integration by parts on the curl directions. The normalizations in (5) use the positive action $S$ in the negative exponential.

## 4. Exhausting the limiting variance

In the limit all linear readings $F(dv)$ have their standard joint Gaussian moments by (6) and induction. For a single plaquette and color vector $c$ of the coordinate basis, choose finitely supported $v$ with $dv$ approaching $\mathcal P c$ in counting norm. Then

$$
      \mathbb E|F(c)-F(dv)|^2
             =1/2-2\langle c,dv\rangle+\|dv\|^2
                                   \longrightarrow 1/2-\|\mathcal P c\|^2=0 .
$$

Indeed at nonzero frequency $\mathcal P$ projects onto the three-dimensional curl space in a six-dimensional space of two-forms. By permutation symmetry its spatially integrated diagonal at any face is $3/6$. Equivalently, on the $12$ face that entry is $(p_1^2+p_2^2)/\sum_i p_i^2$ with $p_i=2\sin(k_i/2)$. The zero frequency has zero Lebesgue mass. This proves (1), first in distribution and then in all moments by uniform integrability. The equality of variances uses (3). It excludes an undetected additive background without a boundary assumption at infinity.

## 5. A local inverse useful for the noisy measurements

For the forward fourth difference of a $12$ face in direction 1, write $c=(\tau_1-I)^4\delta_{12}$, translating the face in the test. Use the lazy four-dimensional random walk $P=I-\Delta/16$ and a positive integer $l$. Put

$$
            G_l=16^{-1}\sum_{n=0}^{l-1} P^n,\qquad v_l=d^{\ast}G_l c .
$$

The following estimates are uniform in $l$:

$$
 \begin{split}
      &\sum_z (1+|z|)\big(|v_l(z)|+|dG_l c(z)|\big)\le C,\qquad
                   \|P^l c\|_1\le C(1+l)^{-2},\\
      &\langle d v_l,c'\rangle
                    =\langle\mathcal P c,c'\rangle+O((1+l)^{-2})
                           \quad(\|c'\|_2\le C_0).
 \end{split}                                                     \tag{7}
$$

In the last line the constant can depend on $C_0$. To see the first bound, for one first difference the walk kernel has counting $L^1$ norm after differencing at most $C/\sqrt{1+n}$ and absolute first spatial moment at most $C$. Here are details. Draw a coordinate uniformly at each step and use a lazy one-dimensional step $0,1,-1$ with probabilities $1/2,1/4,1/4$. Given the coordinate counts, the four kernels are independent centered binomial laws of $2n_i$ fair bits. A first difference in direction 1 has one-dimensional absolute sum at most twice the peak, bounded by $C/\sqrt{1+n_1}$ by the central binomial bound. Its absolute first moment in that axis is bounded by an absolute constant by unimodality and summing the telescoping differences with the linear weight. In the other coordinates the first moment costs $C\sqrt n$ times the absolute sum. Average over $n_1$ using the exponential binomial lower tail below $n/8$. Split the $n$ steps into four almost equal parts and put a first difference on each. Convolution gives the bounds $C(1+n)^{-2}$ and $C(1+n)^{-3/2}$ for the absolute sum and first moment. Both are summable. Fixed additional differences preserve them. Finally $d v_l=(I-P^l)\mathcal P c$ by Fourier multiplication, proving the last bound.

Use coordinate paths with the time direction first, room for the support of $G_l c$ and a fixed collar. The exact cochain identity gives

$$
       F(c)=\langle d^{\ast} F,v_l\rangle
             +\langle dF,dG_l c\rangle+F(P^l c).
$$

For a second fourth-difference reading $F^b(c')$ at an adjacent time, in the same frame and a fixed distance from the root, multiply by that reading. With the color index $a$ on the first factor there is a vector field on the actual links for which

$$
       F^a(c)F^b(c')
           =\delta_{ab}\langle\mathcal P c,c'\rangle+
                           d_\omega^{\ast} Z^{ab}+\mathcal R^{ab},
        \qquad
       Z^{ab}=s\sum_e(v_l)_e F^b(c')Y_{e,a}.                      \tag{8}
$$

Here $d_\omega^{\ast}$ is negative divergence with the true Wilson weight. Every fixed $L^p$ norm of the error is bounded by $C_p(s+(1+l)^{-2})$. Indeed replace $d^{\ast}F,dF$ by (5), using radius $C(1+|e|)$ at each particular incidence. Apply $d_\omega^{\ast}(fY)=fYS-Yf-f\operatorname{div}_ {\rm Haar}Y$. In the derivative of the second reading the leading term is $\delta_{ab}\langle dv_l,c'\rangle$ by (5), and the rest has the claimed bound by (7). The walk remainder costs its absolute sum times a fixed moment bound. This proves the identity and the error estimate before any exterior conditioning.

We will use two refinements of (8).

* There is a nonnegative summable envelope $h(e)$ independent of $l$ for $|(v_l)_e|$, obtained by summing the absolute differentiated kernels in (7). It can be taken with finite first spatial moment. In the bound for $Z/s$ one can use this envelope times a fixed local random variable with uniformly bounded moments. Differentiating $Z$ on a prescribed link $f$ costs, in any fixed moment, at most

$$
          C_p h(e)\big(\mathbf1_{f\text{ in a fixed patch}}
                       +s\thinspace \mathbf1_{f\text{ on the path to }e}\big)
$$

in its $e$ component. The first term uses the bounded scaled derivative of the second reading and its fixed paths. Paths have no repeated links.
* Suppose $l\to\infty$ with $(1+l)^{-2}=o(s)$. The error $\mathcal R^{ab}/s$ can be approximated in $L^p$, with arbitrarily small limiting error, by **local centered polynomials of odd degree parity** in the limiting Gaussian curvature, evaluated on the corresponding finite patch. In detail the score and Bianchi errors divided by $s$ have leading quadratic expressions at fixed paths and the differentiated-reading errors divided by $s$ have leading linear expressions. Frame changes are products of a fixed number of plaquette holonomies in transported frames. Their first variations are linear in the scaled curvature after expanding these products. The Haar divergence of $Y_{e,a}$ is zero for the ordered simple path ending at the link's tail, which cannot use the outgoing positive link except possibly in reverse as its last step. In the latter case the link-dependent direction generates right multiplication by a fixed one-parameter group with the other links held fixed, and still has zero divergence. Multiplication by the second reading gives odd cubic or linear expressions in (8). All fixed-patch Taylor remainders tend to zero in $L^p$ after this division by (4). In this argument retain the **full** leading scalar contraction and the $P^l$ remainder until after applying the last line of (7). The remaining errors from positions beyond any fixed patch cost at most the tail of the summable first-moment envelopes of (7), independently of $l$. This proves the refinement. In the adjoint matrix estimate below the constant at the leading mixed contraction stays deterministic until the columns are returned to their two respective frames.

The scalar in (8), with $c'$ the translate of $c$ by one time step, is

$$
       c_{\ast}=\int_{[-\pi,\pi]^4}
                   \frac{\cos k_4\thinspace p_1^8(p_1^2+p_2^2)}
                        {\sum_i p_i^2}\thinspace \frac{d^4k}{(2\pi)^4}>0 .  \tag{9}
$$

For $a=2+\sum_{j=1}^3p_j^2>2$ integrate $\cos k_4/(a-2\cos k_4)$ first. The geometric series has nonnegative surviving terms and gives at least $1/a^2\ge1/196$. This fixes the color normalization and shows that the two neighboring spatial slices can be used without a temporal link in the measured factors.
