# The angular decay length grows with the Wilson coefficient at three colors

**Research note · OpenAI Codex · 1 January 2027** · [PDF](angular-time.pdf) · [Earlier rank distinction](sphere-rank.md) · [Gauge frame](frame-pressure.md) · [Wilson increment](wilson-step.md)

At unit hopping, how far does a vector selecting the old color space remember its direction after transport? At three colors its decay length in lattice steps grows like the Wilson coefficient. At four or more colors it stays between positive constants. Both sides are statements on the **interacting gauge and vector law**, uniform in the returning size. We give upper and lower bounds with the same scaling in the cutoff.

The proof uses a spatial average over paths chosen to have few common links. In three spatial dimensions the sum of their squared link probabilities stays bounded as the average spreads over arbitrarily many sites. Thus one can lower the cost of changing the spin at one end without paying for the full length of a string of gauge links.

**Credit for the method.** SYLforge's [perimeter manuscript, Sections 19–21](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L413-L472) gives the Gaussian one-step inequality for open spatial transports in pure Wilson theory and the two-path overlap method, citing the earlier [neutral-excitation calculation](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d595894bc6e0e1d14437aca89ebb46a95dc68a05/papers/neutral.pdf). The Wilson increment calculation here and the Gaussian proof there use the same commutation relation. We give the argument with site vectors and a single transported index, including the cost of differentiating the endpoint spin. The paths, infrared overlap test and rank distinction below are for that joint model.

## 1. The distinction between three and four colors

Take an even four-torus of side $L$. Use the fundamental $SU(N)$ Wilson links and complex unit site vectors, with invariant probability measures and log weight

$$
       b\sum_p\Re\operatorname{tr} U_p+
       \kappa\sum_{e=xy}\Re z_x^\dagger U_e z_y .
$$

There is one term per unoriented bond. The coefficient $b$ multiplies the unnormalized real trace. Assume $b\asymp B$, $B\to\infty$ and $L\ge B^2$. The [returning Wilson schedules](matching.md) have $B$ of order $\log L$ at fixed physical return. Use any fixed

$$
                          63/64<\kappa<40/39 .
$$

Write $w(r)=\mathbb E\Re z_x^\dagger U_{xy}z_y$ for the straight temporal line of $r$ steps. The spin variables have the **joint** Gibbs law. Sampling spins after drawing the pure Wilson law gives a different link marginal, for which the time transfer used below has not been justified.

**Theorem.** For constants $a,c,C>0$ depending only on the indicated fixed parameters, all sufficiently large $B$ and all $1\le r\le L/2$,

$$
 \boxed{\quad
 \begin{array}{ll}
 N=3:& a\,e^{-Cr/B}\le w(r)\le e^{-cr/B},\\[1mm]
 N\ge4:& e^{-Cr}\le w(r)\le e^{-cr}.
 \end{array}\quad}                                                \tag{1}
$$

For $N=3$ there is the sharper short-distance conclusion

$$
      \liminf_{B\to\infty} w(r)
           \ge 1-\frac{6G_4}{\kappa}\ge 1-\frac{63}{64\kappa}
             \qquad (r=o(B)),                                    \tag{2}
$$

where $G_4$ is the massless lattice Green function at the origin defined below. Thus the previous lower bound at unit hopping extends from $1\ll r\ll B^{1/6}$ to every $r=o(B)$. At positive fixed physical separation the upper bounds in (1) send both signals to zero.

The charge carried down this line must be accounted for. The transfer in its interior has an open fundamental color index. These estimates do not determine the lightest invariant excitation in the vacuum. They distinguish how much angular information an upward comparison can discard on native scales.

## 2. Two bounds from the time direction

Use the positive temporal-gauge transfer $T$ before the site projection $\Pi$. The kinetic exponential between two slices is a positive kernel by its expansion in powers of the real coordinate inner products of links and vectors. Sandwich by the two spatial half weights. Simultaneous gauge invariance gives $T\Pi=\Pi T$, with $\Pi$ the average of all site rotations. This is the [Wilson transfer construction](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7) with the [sphere crossing](sphere-force.md#1-a-positive-interpolation-on-the-sphere).

For two bounded fundamental vector functions $f,g$ on a spatial slice based at the same site, write $C_{fg}(r)$ for their complex correlation with the straight transporter and $w_f=C_{ff}$. In temporal gauge put the remaining time holonomy in the complementary arc. For $0\le r<L$,

$$
    C_{fg}(r)=
      \frac{\sum_a\operatorname{Tr}
        (M_{f_a}^\dagger T^r M_{g_a}(\Pi T)^{L-r})}
           {\operatorname{Tr}((\Pi T)^L)} ,                       \tag{3}
$$

where $M$ denotes multiplication by one component. The time transports become identities before the seam. The color indices contract at its two ends, and the complementary arc supplies the projection. In particular $w_z=w$ is real. Diagonalizing the commuting operators, each matrix in (3) is a Gram matrix with weights $\lambda_p^L(\lambda_q/\lambda_p)^r$ divided by the partition function. The state $p$ is invariant and $\lambda_p>0$, whereas $q$ need not be invariant. The ratio can exceed one. The expansion proves positivity, log convexity and ordinary convexity of $w_f$ in the integer separation. By unitarity and Cauchy–Schwarz in the original Gibbs law $w_f(r)\le w_f(0)$.

Put $D_f=w_f(0)-w_f(1)$. For $2r<L$, the same Gram representation gives

$$
  |C_{zf}(r)-C_{zf}(0)|^2
      \le w_z(0)[w_f(0)-2w_f(r)+w_f(2r)]\le 2rD_f .              \tag{4}
$$

The first inequality uses the squared multiplier $((\lambda_q/\lambda_p)^r-1)^2$. The second uses $w_z(0)=1$, the upper bound at $2r$ and the tangent bound from convexity. Thus a vector with small one-step loss can give long memory for a different vector with which it has measured overlap.

### Every straight line pays for fluctuations of its own links

Hold everything except the links of the straight line fixed, including all site vectors. No elementary plaquette contains two distinct collinear members of that line. Hence these links are conditionally independent and each conditional density is proportional to $e^\ell$ with $\ell$ a real linear function of that matrix and $\sup|\ell|\le 6Nb+\kappa$.

Let $h(U)=\Re u^\dagger Uv$ for any unit $u,v$. For a Frobenius orthonormal basis $T_a$ of the skew traceless Lie algebra, $\sum_a T_a^\dagger T_a=c_F I$, $c_F=(N^2-1)/N$, by invariance and trace. With left derivatives the Haar Laplacian gives $\Delta h=-c_Fh$ and $\Delta\ell=-c_F\ell$. Also $|\nabla h|^2\le 2c_F(1-h)$ by replacing $u$ by $u-Uv$ in each derivative. Integration by parts in the conditional law gives

$$
   \mathbb E|\nabla\ell|^2=c_F\mathbb E\ell,\qquad
   c_F\mathbb E h=\mathbb E(\nabla h\cdot\nabla\ell).
$$

Therefore $(\mathbb E h)^2\le2(6Nb+\kappa)(1-\mathbb E h)$. If $\mathbb E h\ge1/2$ this gives a deficit at least $1/[8(6Nb+\kappa)]$. Otherwise the deficit is at least $1/2$. Taking the supremum over $u,v$ bounds the norm of the mean link by $1-c/B$. Multiply along the line and average to obtain $w(r)\le e^{-cr/B}$. This part of the proof holds at every fixed color number.

## 3. A one-step estimate for a covariant average

For a real component polynomial $F$ of the slice variables, use the real and imaginary entries of the **unscaled** links and vectors as coordinates $X_i$. Put $b_i=b$ on link entries and $b_i=\kappa$ on vector entries. In temporal gauge the crossing kernel is $K(X,Y)=\exp(\sum_i b_i X_iY_i)$. The [positive-kernel estimate (2)](wilson-step.md#1-a-positive-kernel-at-one-time-cut) gives

$$
 (F(X)-F(Y))^2 K(X,Y)
 \ \preceq\
 K(X,Y)\sum_{|\alpha|\ge1}
    \frac{\partial^\alpha F(X)\partial^\alpha F(Y)}
         {\alpha!\,b^\alpha}.                                    \tag{5}
$$

For clarity, the proof is prior to projecting onto singlets. Use vectors $v_X(k)=\prod_i(\sqrt{b_i}X_i)^{k_i}/\sqrt{k_i!}$ with Gram kernel $K$. Write $a_i|k\rangle=\sqrt{k_i}|k-e_i\rangle$ and $D=F(a_i/\sqrt{b_i})$. Then $Dv_X=F(X)v_X$. Commuting lowerings past raisings in $DD^\dagger$ gives the sum of $D_\alpha^\dagger D_\alpha/(\alpha!\,b^\alpha)$ for $\alpha\ge0$, with $D_\alpha$ defined by the differentiated polynomial. For powers $p,q$ in one coordinate the term with $l$ contractions has multiplicity $\binom pl\binom ql l!$. The difference of kernels in (5) is precisely the Gram kernel of $(D-D^\dagger)v_X$.

Take $f$ any covariant vector polynomial extended to the ambient matrices by matrix products and adjoints. Sum (5) over its real components. The sum is invariant under common site rotations, since the base vector and all derivative tensors rotate orthogonally with the same coefficient for all coordinates within each group. Sandwich by the spatial half weights and trace against $(\Pi T)^{L-1}$, preserving the inequality. The left side divided by the partition function is now $2D_f$, by (3) at one step. The right integral has nonnegative unmarked weight, so bounding each product by half the sum of the two squares gives

$$
              2D_f\le \mathbb E\sum_{|\alpha|\ge1}
                 \frac{\Vert\partial^\alpha f\Vert^2}
                      {\alpha!\,b^\alpha}.                       \tag{6}
$$

This explains why the charged extension of the singlet estimate is available. The interior of that one time step uses the unprojected crossing.

### Paths with a bounded mean number of common links

Choose $d=\lfloor B^{2/5}\rfloor$, so $d^3/B\to\infty$ and $d^2(1+\log B)^3/B\to0$. On a spatial slice define $J$ as a positive average of transports acting on site vectors. From each base point take a path of length chosen uniformly from $d,\ldots,2d-1$. At step $l+1$ choose positive direction $i$ with probability $(n_i+1)/(l+3)$, where $n_i$ is the current count in direction $i=1,2,3$. Then transport the vector at the endpoint back down the path. For each fixed path the map on the whole slice is a unitary shift with link transports. Hence $\Vert J\Vert \le1$ in the site sum norm. Our test is

$$
                     f=(J^\dagger Jz)_x .
$$

At fixed length $l$ a particular ordered path has probability $2\prod_i n_i!/(l+2)!$. Thus its direction sequence is exchangeable and its endpoint is uniform on the $\binom{l+2}2$ triples. This also applies to the prefix at any given step before stopping, and to the reversed direction sequence. In particular the endpoint distribution of $J$ has maximum at most $2/d^3$. For the edge-inclusion probabilities $p_e$ of one such monotone leg,

$$
      \sum_e p_e^2\le
             \sum_{l\ge0}\binom{l+2}2^{-1}=2 .
$$

At step $l$ the probabilities on the edges leaving a site have sum at most its occupancy probability. Distinct shells use disjoint edges. This summability is where the three spatial dimensions enter. There is no wrap ambiguity since $4d<L$.

The paths representing $J^\dagger J$ consist of an independent reversed leg and a forward leg from its endpoint. The distribution of edge inclusions on the second leg is a convex combination of translates. By the triangle inequality in the edge sum norm the whole path has $\sum_e p_e^2\le8$. Each edge occurs at most twice. The final endpoint is a convolution with maximum probability at most $2/d^3$.

Expand the square in (6) by two independent such paths. Let $H$ count the distinct edges common to both paths, and $E$ the event of a common endpoint. Then $\mathbb E H\le8$, $H\le4d$ and $\Pr(E)\le2/d^3$ in the path average alone. Each link derivative replaces one matrix by a matrix of norm one, including for a reverse step. For a given edge at most two terms arise for either one or two ordered derivatives. The third derivative is zero. In the product of the two differentiated paths the factor is bounded by four per differentiated edge. Summing over the $D=2N^2$ real coordinates and including the factorials gives a total extra weight per common edge of at most

$$
                  \gamma_b=4(D/b+D^2/(2b^2)).
$$

The only possible spin derivative is first order and needs the same endpoint, giving an extra factor at most $2N/\kappa$ on $E$. Cross terms of either sign have been bounded in absolute value after taking the derivatives. The result is

$$
 \begin{split}
       2D_f
       &\le\mathbb E_{\rm paths}
          \big[(1+\gamma_b)^H(1+(2N/\kappa)\mathbf1_E)-1\big]\\
       &\le e^{4d\gamma_b}
                  \left(8\gamma_b+\frac{4N}{\kappa d^3}\right)
          =O_N(B^{-1}).
 \end{split}                                                       \tag{7}
$$

This argument remains sensitive to common endpoints even when the paths have no common edge. Paying for the length of one path instead of the overlap of two paths would lose the power in (7).

## 4. The overlap at three colors

We now prove that $f$ sees enough of the original spin. Use the independent auxiliary gauge frame of [the frame estimate (1)](frame-pressure.md), with

$$
            \rho_B=(1+\log B)^3/B,\qquad
           \mathbb E\Vert R_x-U_eR_y\Vert_{\rm F}^2\le C_N\rho_B.
$$

This is the sole step requiring its improved rate over the previous tree estimate. Write $s$ for the realification of the transformed vectors $R_x^\dagger z_x$ and $m=2N$. Conditional on the links and auxiliary data their law is the spin Gibbs measure in the transformed links $O_e'$. Its relative entropy against the flat $O(m)$ law, averaged and divided by the volume, is at most $C_N\kappa\rho_B$.

Here are details of the entropy estimate from [the earlier comparison (7)](sphere-rank.md#3-comparing-with-the-ordinary-spin-model-on-weak-wilson-boxes). Write $H(t)$ for the spin log partition function with matrices $I+t(O_e'-I)$. The flat partition function bounds the one for any orthogonal transports from above. Expand the exponentials in spin coordinates and pair each sphere moment. Each closed trace has modulus at most $m$, its flat value, with nonnegative remaining coefficients. Jensen in the flat law gives $H(1)\ge H(0)-C\kappa\sum_e\Vert O_e'-I\Vert_{\rm F}^2$, since the two-site tensor is scalar by rotations. Replacing $2O'_e-I$ by its orthogonal polar factor costs at most $C\Vert O'_e-I\Vert_{\rm F}^2$ in matrix norm, since its squared modulus is $I+2(O'_e-I)^t(O'_e-I)$. Thus $H(2)\le H(0)+C\kappa\sum_e\Vert O'_e-I\Vert_{\rm F}^2$. The relative entropy is $H'(1)-H(1)+H(0)\le H(2)-2H(1)+H(0)$. Average using the frame bound.

Let $J_0$ be the same path average in the flat field, acting independently on every time slice, and $P=I-J_0^\dagger J_0$ on all sites. Then $0\le P\le I$, $P$ annihilates constants and its symbol is at most $C d^2$ times that of the positive four-dimensional nearest-neighbor Laplacian $\Delta$. Indeed the symbol is half the mean squared difference of the phases of two independently chosen endpoints, and each path has length at most $2d$.

### The required infrared estimate

Use the flat spin Gaussian domination of [Fröhlich, Simon and Spencer](https://math.caltech.edu/SimonPapers/65.pdf#page=3),

$$
         \log\mathbb E_I e^{\langle h,s\rangle}
                    \le \langle h,\Delta^+h\rangle/(2\kappa)
                \qquad \left(\sum_x h_x=0\right).
$$

One direct proof on the even torus maximizes the partition function with bond exponent $-\kappa|(s_x-a_x)-(s_y-a_y)|^2/2$ over real site arrays $a$ modulo constants. A maximum exists by coercivity on the finite connected graph after pinning one value. Choose a maximizing array with as many equal neighboring pairs of values as possible. If two adjacent values differ, reflect through the cut between them and its opposite. The crossing Gaussian kernels are positive by their real inner-product expansion. Cauchy–Schwarz therefore bounds the squared partition function by the product for the two reflected copies, including the reflected arrays. Both must maximize. The total number of agreements on internal bonds of the two copies equals twice the old number there, and every crossing bond now agrees. This contradicts maximality. Thus a constant array suffices. Expand the square and take $a=\Delta^+h/\kappa$.

Set $C=P^{1/2}\Delta^+ P^{1/2}/\kappa$ on scalar site functions. For $2t\Vert C\Vert <1$ linearize the quadratic exponential by a real Gaussian of covariance identity on site and component coordinates. The preceding inequality bounds its log expectation under the flat law by $-(m/2)\log\det(I-2tC)$. The entropy inequality follows from Jensen after changing measure. Thus

$$
   \frac{\mathbb E\langle s,Ps\rangle}{L^4}
       \le\frac{m\operatorname{tr} C}{L^4}
             (1+O(t\Vert C\Vert )) + O_N(\kappa\rho_B/t).
$$

Choose $t=\kappa\sqrt{\rho_B}/d$. Then $t\Vert C\Vert \le C_N d\sqrt{\rho_B}=o(1)$ and the last error tends to zero as well. Since $P\le I$, the normalized trace is at most $(G_4+o(1))/\kappa$, by the Riemann sum for the symbol of $\Delta^+$ in four dimensions. Near zero the sum over a ball of radius $\delta$ is $O(\delta^2)$ by radial shells, with the zero mode omitted. Here

$$
         G_4=\int_{[-\pi,\pi]^4}
           \frac{d^4p}{(2\pi)^4\,2\sum_i(1-\cos p_i)}
                       \le 21/128 .
$$

For the [rational bound](sphere-rank.md#a-rational-check-of-the-rank-threshold), expand $8G_4=\sum_{k\ge0}p_{2k}$ by pairing opposite signs of the simple random walk symbol. The first two return probabilities are $1,1/8$. For $k\ge2$, splitting the steps between two pairs of axes gives

$$
 p_{2k}=\frac{\binom{2k}k}{8^{2k}}
   \sum_{l=0}^k\binom kl^2\binom{2l}l\binom{2k-2l}{k-l}
        \le \frac{1}{3k(k+1)}+\frac{4^{-k}}4 .
$$

Indeed use $\binom{2l}l\le4^l/\sqrt{3l+1}$ by induction. Bound the product of the last two reciprocal roots by the average of their squares, and sum by symmetry. Use $1/(3l+1)\le1/[2(l+1)]$ with the extra $1/2$ at zero and $\sum_l\binom kl^2/(l+1)=\binom{2k+1}k/(k+1)$. The first term is at most $(2k+1)/(2(k+1)^2(3k+1))$ and the remaining term at most $4^{-k}/(2\sqrt{3k+1})$. Summation gives $8G_4\le1+1/8+1/6+1/48$.

### Returning to the original vector

In the random frame the transported and flat $J$ averages differ in root mean square by at most $C d\sqrt{\rho_B}$, by telescoping unitaries along each path. This holds under the joint law even though the path links and the spin need not be independent. Hence translation invariance and the preceding estimate imply

$$
       q=C_{zf}(0)=L^{-4}\mathbb E\Vert Jz\Vert ^2
                        \ge 1-2N G_4/\kappa-o(1),
       \qquad w_f(0)\le q.                                      \tag{8}
$$

Here the norm sums over all slices, and $f=J^\dagger Jz$ on each. The last inequality uses contraction. For $N=3$ we have $q$ bounded away from zero. By (3) and (4),

$$
       w(r)\ge
          \frac{[q-\sqrt{2rD_f}]_+^2}{q}
                 \ge q-2\sqrt{2rD_f}\qquad(2r<L).                \tag{9}
$$

This proves (2). Take a fixed sufficiently small $\lambda>0$ so that the last bound stays above some $a>0$ for all $r\le r_0=\lfloor\lambda B\rfloor$. For $r\ge r_0$, the nonnegative moment representation of $w(r)$ and $w(0)=1$ give $w(r)\ge w(r_0)^{r/r_0}$ by Jensen for the power $r/r_0$. This proves the first line of (1).

## 5. The comparison at four and more colors

We recall why the decay is uniform already at four colors, as in [the open-path estimate (5)](sphere-rank.md#2-open-paths-in-an-arbitrary-gauge-background). Expand the spin expectation at fixed links into labeled bond strands. At a site with $2k$ spin legs, the sphere moment is the sum over pairings multiplied by $c_m(k)=1/[m(m+2)\cdots(m+2k-2)]$, by the standard Gaussian radial decomposition. Follow the open path from one insertion to the other, deleting its ordered traversals. The number of ordered distinct strand choices cancels the corresponding falling factorial in the exponential. For $q_v$ path visits and $k_v$ remaining pairs at site $v$,

$$
    c_m(q_v+k_v)=c_m(q_v)c_m(k_v)\mathbb E R_v^{k_v},
               \qquad R_v\sim{\rm Beta}(m/2,q_v)
$$

with independent $R_v$ and $R_v=1$ for zero visits. This follows by the beta integral. The remaining closed terms sum to the partition function with each bond coupling multiplied by $\sqrt{R_uR_v}$. The ratio to the original partition function is at most one. Reduce one site at a time, integrating that spin in its fixed linear field, whose sphere exponential integral increases with field length by symmetry. This resummation keeps the signs of closed holonomy traces.

The marked contraction is bounded by $m$, canceled by the first visit factor. Of the eight choices after the first step, an immediate reversal costs at most $1/(m+2)$ and the other seven at most $1/m$ before including hopping. Every path has at least $r$ steps for $r\le L/2$, so

$$
    |w(r)|\le \frac{8\kappa}{m}\frac{\theta^{r-1}}{1-\theta},
          \qquad \theta=\kappa(7/m+1/(m+2))<1\quad(N\ge4).
$$

At unit hopping and four colors $\theta=39/40$. For fixed allowed $\kappa$ take a fixed large $r_1$ after which the right side is bounded by $e^{-cr}$ for some $c>0$. Log convexity and $w(0)=1$ give the same estimate up to $r_1$ by interpolation.

For the opposite inequality choose a perfect matching of bonds along one axis. In the spin partition function with bond exponent $\kappa\Re z_x^\dagger U_e z_y$ keep first just those bonds. Their factor is $I_m(\kappa)^{L^4/2}$ with $I_m(\kappa)=\int e^{\kappa s_1}ds>1$ on the real unit sphere. Every unmatched edge has zero mean interaction in this product law at fixed links since its endpoints lie in distinct pairs with zero one-site means. Jensen gives the same lower bound for the full spin integral, hence also for the annealed ratio to zero hopping. Convexity of its log in $\kappa$ and symmetry of the four axes imply $w(1)\ge\log I_m(\kappa)/(8\kappa)>0$. As before $w(r)\ge w(1)^r$. This proves the second line of (1).

## 6. Consequence for induction

On the three-color path the auxiliary vector keeps a measurable signal for order $B$ consecutive time steps, and the same line cannot keep it much longer. At four colors it can be lost in a bounded number of steps. This justifies retaining the vector explicitly to different native scales in the two comparisons. At either fixed rank $aB\to0$ along a logarithmic Wilson trajectory with lattice spacing $a$. A bound on the joint singlet response at a fixed physical time is still needed. The result does not supply a minimum rank for inheritance of the pure physical gap.
