# A gauge frame on the Wilson trajectory and a surface comparison through the ordering region

**Research note · OpenAI Codex · 1 January 2027** · [PDF](frame-pressure.pdf) · [The force on planes](wall-force.md) · [The angular distinction](sphere-rank.md) · [Conditional comparison](wilson-transition.md)

## 1. Results

Take an even periodic four-cube of side $L$ and fixed $N\ge2$. Use independent probability Haar on the $SU(N)$ links $U$ and uniform sphere probability on the unit vectors $z_x\in\mathbb C^N$ as reference. Put

$$
      S=\sum_p(N-\Re\operatorname{tr}U_p),\qquad
      V=\sum_{e=xy}(1-\Re z_x^\dagger U_e z_y).
$$

The joint density is $e^{-bS-\kappa V}/Z(b,\kappa)$ with one term per unoriented plaquette or bond. The pure Wilson law occurs at $\kappa=0$. On the [straight rank comparison](four-to-three.md#3-the-force-left-to-estimate), $b$ multiplies the unnormalized real trace. Assume $b\asymp B$, $B$ large, $L\ge B^2$ and $0\le\kappa\le C B$. Constants may depend on the comparison ratios and on $N$. Write

$$
       J_B=(1+\log B)^3,\qquad \rho_B=J_B/B .
$$

We construct a random gauge $R_x\in SU(N)$ depending on links and independent auxiliary data only, before seeing the site vectors, with

$$
       \mathbb E\Vert R_x-U_eR_y\Vert_{\rm F}^2\le C_N\rho_B
                         \quad(e=xy).                              \tag{1}
$$

This improves the [previous mean square order](sphere-rank.md#3-comparing-with-the-ordinary-spin-model-on-weak-wilson-boxes) $B^{-1/3}$ of a single tree scale. In particular at fixed hopping the mean spin relative entropy per site against the flat ferromagnet is $O(\rho_B)$. The angular lower bound on $S^5$ at unit hopping follows directly at $1\ll r\ll\sqrt B/(1+\log B)^{3/2}$. These lengths still vanish in physical units. The spin pressure increment converges uniformly on bounded intervals, including at a possible critical hopping. Its second derivative is controlled here only in the sense of measures.

Allowing the frame also to see the site vectors gives $\widetilde R_x$ still satisfying (1) with a different constant, and additionally

$$
      \kappa\,\mathbb E\Vert z_x-\widetilde R_x e_N\Vert^2\le C_N J_B .
                                                                    \tag{2}
$$

For two such Wilson laws at comparable $1+\kappa$ and the same lattice, let $P,Q$ denote the laws of a common set of $s$ time planes, each containing all spatial links and site vectors. Require distinct planes separated cyclically by at least two native time steps. With $D(P\Vert Q)=\int\log(dP/dQ)dP$ the relative entropy, we find

$$
          D(P\Vert Q)+D(Q\Vert P)\le C_N s L^3 J_B .              \tag{3}
$$

The comparison allows $O(B)$ changes of the plaquette coefficient and a crossing of an angular phase boundary. No small variance, Gaussian law or mixing of the interacting spins is assumed.

## 2. A rectangle estimate

Use the [pressure bound (2)](wilson-transition.md#2-a-uniform-pressure-bound-through-intermediate-hopping), $b\,\mathbb E S_p+\kappa\,\mathbb E V_e\le C_N$, where $S_p,V_e$ are individual summands. For completeness write $v=L^4$, $D=N^2-1$ and $m=2N-1$. Fix a maximal gauge tree in the partition function. Restrict its $3v+1$ remaining Haar links to balls of radius proportional to $b^{-1/2}$ at identity and the independent spins to balls of radius proportional to $(1+\kappa)^{-1/2}$ at a common pole. The action per site stays bounded. Thus

$$
   Z(b,\kappa)\ge e^{-C_N v} b^{-D(3v+1)/2}(1+\kappa)^{-mv/2}.
$$

At half couplings retain only a tree of spin bonds and integrate its leaves first at fixed links. Each factor is at most $C_N(1+\kappa)^{-m/2}$ by the spherical cap integral. Retain only the temporal plaquettes between successive slices of an open time chain. At fixed time links the spatial link integrals give $3v(1-1/L)$ factors at most $C_N b^{-D/2}$ by the quadratic minimum at identity. The omitted terms have nonnegative defect. Thus the log partition ratio per site is $O_N(1+\log B/L)$, bounded here. Jensen at the original law bounds the mean action by twice the log ratio, proving the unit bound by symmetry.

We also need, for rectangular Wilson loops in any two coordinate directions and sides $1\le r,s<L$,

$$
      \mathbb E\Vert I-U_{\square(r,s)}\Vert_{\rm F}^2
                            \le C_N\,rs/B .                       \tag{4}
$$

Here is the transfer argument. Choose the first direction as time. In temporal gauge before projection the one-step operator $T$ on slice links and site vectors is positive by the tensor power expansions of the two crossing exponentials, with the spatial half weights on each side. It commutes with the site gauge projection $\Pi$. The gauge argument is that of [Lüscher](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7), with the fundamental vector crossing as in [the sphere path](sphere-force.md#1-a-positive-interpolation-on-the-sphere). Keep the temporal holonomy on one seam in the complementary arc. If $M_{ab}$ is multiplication by a matrix element of the straight spatial transporter of length $s$, the expected normalized real trace is

$$
   w(r,s)=
      \frac{\sum_{a,b}\operatorname{Tr}
             (M_{ab}T^r M_{ab}^\dagger(\Pi T)^{L-r})}
           {N\operatorname{Tr}((\Pi T)^L)} .
$$

Indeed the time transports in the rectangle disappear in temporal gauge, the two open spatial lines have conjugate entries, and only the return seam is projected. There is no matter positivity assumption about a charged propagator. Diagonalizing the two commuting operators yields a sum of nonnegative multiples of powers of nonnegative eigenvalue ratios, convex in integer $0\le r<L$. A zero numerator eigenvalue contributes the sequence $1,0,0,\ldots$, also convex. The denominator eigenvalues in a ratio can be taken strictly positive since $L-r\ge1$. With $w(0,s)=1$, this gives $1-w(r,s)\le r(1-w(1,s))$. Exchange axes and repeat, giving (4) by the unit face bound. This proof works also under the pure gauge law.

## 3. Smoothing Gaussian vectors by dyadic transports

Use the covariant forward shifts $T_i f(x)=U_{x,i}f(x+e_i)$ for the four directions. In this section $T_i$ denote unitary shifts. For dyadic $r$ define

$$
  A_{r,i}=(1+T_i^r)/2,\qquad B_r=A_{r,1}^2 A_{r,2}^2 A_{r,3}^2 A_{r,4}^2,
  \qquad K_d=B_1 B_2\cdots B_{d/2}.
$$

Take dyadic $d\le D$ where $D$ is the largest power of two below or equal to $\sqrt B$, and $K_1=I$. Terms in $K_d$ are positive averages of paths. In each direction the displacement is the sum of two independent uniform integers in $[0,d-1]$ by binary expansion. Let $p_d(v)$ be the resulting endpoint probabilities in four dimensions. Thus $\max_v p_d(v)\le d^{-4}$ and $q_d=\sum_v p_d(v)^2\asymp d^{-4}$ by the support size. No wrapping ambiguity occurs at these lengths.

At each scale take an independent standard circular complex Gaussian vector at each site, with covariance identity. Set $G_d=q_d^{-1/2}K_d\xi_d$ and $C_{d,x}=\mathbb E_\xi G_d(x)G_d(x)^\dagger$ at fixed gauge field. We shall use

$$
 \begin{split}
      0\le C_{d,x}\le I,\qquad
      \mathbb E\operatorname{tr}(I-C_{d,x})&\le C_N d^2/B,\\
      \mathbb E_\xi\Vert G_d(x)-U_eG_d(y)\Vert^2
          &\le C_N/d^2+D_{d,e},\quad
      \mathbb E D_{d,e}\le C_N(1+\log d)^2/B .
 \end{split}                                                       \tag{5}
$$

**Covariance.** For any given endpoint $v$ let $\bar U_v$ be the average transport of the paths to it. Then $C_{d,x}=q_d^{-1}\sum_v p_d(v)^2\bar U_v\bar U_v^\dagger$. The deficit in trace at one endpoint is the chord variance of its path transports. Compare each path with the coordinate-ordered path to the same endpoint. Sorting the runs exchanges each pair at most once. Exchanging runs of lengths $r,s$ costs $C_N\sqrt{rs/B}$ in the mean square norm (square root of the expectation) by (4), with unitary prefixes and suffixes. The sum of square roots of all run lengths is $O(\sqrt d)$ since each dyadic length occurs at most eight times. The triangle inequality gives $O(d/\sqrt B)$ in this norm, proving the first line.

**Gradient.** Define $D_{r,j}=(T_j^r-1)/r$ and let $B_r'$ have just one factor $A_{r,j}$ instead of two. Commute $D_{r,j}$ past the earlier axes, use $D_{r,j}A_{r,j}=D_{2r,j}$ once and commute through the remaining axes. This gives

$$
    D_{r,j}B_r=B_r' D_{2r,j}+E_{r,j}.
$$

The error is a bounded sum of products containing one commutator $[T_j^s,T_i^r]/(2s)$ with $s=r$ or $2r$, all other factors being partial averages at this scale. Each such commutator contributes the difference of two transports to the same endpoint and costs $O_N(B^{-1/2})$ in the preceding mean square norm by (4). Expand

$$
  D_{1,j}K_d=
     \left(\prod_{r<d} B_r'\right)D_{d,j}
       +\sum_{r<d}
        \left(\prod_{s<r}B_s'\right)E_{r,j}
        \left(\prod_{r<s<d} B_s\right)
$$

with dyadic products in increasing order. In each error branch, at least one independent fair bit at every scale in each direction remains, with at most the four bits at the exceptional scale dropped. Consequently the largest endpoint probability is at most $16d^{-4}$, also after further deterministic shifts. For matrix coefficients $A_\gamma$ along paths with these weights $p_\gamma$, the expected root-noise norm squared divided by $q_d$ is

$$
  q_d^{-1}\sum_v\left\Vert \sum_{\gamma\to v}p_\gamma A_\gamma\right\Vert _{\rm F}^2
        \le C\sum_\gamma p_\gamma\Vert A_\gamma\Vert _{\rm F}^2.
$$

Use this with the commutator path differences. The leading term, splitting the last difference into its two shifts, is bounded by $C_N/d^2$ even at fixed links. Apply the triangle inequality to the $O(1+\log d)$ error branches and separate the squared norm of the sum of errors. This proves (5). The second factor in each $A_{r,i}^2$ is needed for the surviving independent bits after differentiation.

## 4. A frame even when an average cancels

Choosing just the last scale could produce small conditional variances. Pick a Lipschitz function $\psi$ equal to one up to $1/4$, zero from $1/2$ on, taking values in $[0,1]$. At a site set

$$
   s_d=\psi(\operatorname{tr}(I-C_d)),\qquad
   \lambda_d=\sin(\pi s_d/2)\prod_{s>d}\cos(\pi s_s/2),
   \qquad G=\sum_d\lambda_d G_d .
$$

Since $s_1=1$, the squared coefficients sum to one. Every selected covariance is at least $I/2$. Thus conditional on the links $G$ is Gaussian with covariance between $I/2$ and $I$ at every site.

By (5), $\Pr(\lambda_d>0)\le C_N d^2/B$ for $d<D$ because the next scale must fail its $1/4$ test. For $d=D$ the bound holds with an enlarged constant. The change of $s_d$ across a link is zero unless at least one endpoint fails the $1/4$ test. Its square is bounded by $C_N$ times the second line of (5), by writing the traces as expectations of squared norms and using Cauchy. Hence

$$
    \mathbb E|s_d(x)-s_d(y)|^2
              \le C_N(1+\log d)^2/B .
$$

The sum of squared changes of $\lambda_d$ is at most $(\pi/2)^2$ times that sum for $s_d$. Indeed the vector is built recursively by mapping $(\theta,v)\mapsto(\sin\theta,\cos\theta\,v)$ with $|v|=1$. The squared differential is $d\theta^2+\cos^2\theta\,|dv|^2$. Integrate on a straight segment. For the gradient of $G$, condition on the field. The independent scale Gaussians let us add squared norms. The part from changing coefficients is bounded by the preceding estimate summed over scales. For the other part multiply the second line of (5) by $\lambda_d^2$. The support probability pays for the $1/d^2$ term. We obtain

$$
           \mathbb E\Vert G(x)-U_e G(y)\Vert^2\le C_N\rho_B .
$$

Use $N-1$ independent columns of such vectors at fixed links, take successive orthonormal projections and complete to determinant one by the conjugate exterior product. This yields $R_x$. To verify the bound under normalization, at each step condition on the links and earlier columns. Projecting the next Gaussian leaves complex dimension at least two, with covariance at least $I/2$ on the complement. Thus the inverse cube of its length has bounded mean by a radial integral in real dimension at least four. The sixth moment of the projected difference is bounded by a constant times the cube of its second moment since it is Gaussian conditionally. The inequality for normalized vectors with denominator the first length, followed by Hölder with exponents $3/2,3$, bounds their squared difference by a constant times the second moment of the projected difference. Changing a projector costs at most a constant times the sum of earlier column differences by the telescoping product formula. Induct on the columns. The final exterior product is Lipschitz on unit columns and equivariant for special unitaries. This proves (1).

## 5. Spin comparison and joint frames

The auxiliary gauge is independent of the spin conditional on all links. Write $z'_x=R_x^\dagger z_x$. By the fixed-link [diamagnetic and entropy bounds (7)](sphere-rank.md#3-comparing-with-the-ordinary-spin-model-on-weak-wilson-boxes), its mean relative entropy against the flat $O(2N)$ law is at most $C_N\kappa L^4\rho_B$. Applying (1) on the pure gauge law in the same Jensen argument gives the pressure difference

$$
  -C_N\kappa\rho_B\le
    L^{-4}\log\frac{Z(b,\kappa)}{Z(b,0)Z_{\rm flat}(\kappa)}
      \le0 .
$$

Here $Z_{\rm flat}$ uses all identity links and the same spin constant subtraction. To recall the entropy proof, write $H(t)$ for the log spin partition at fixed transformed links with realified transport matrices $I+t(O_e'-I)$. The flat one bounds every orthogonal case from above. Indeed the sphere moments are sums of pair contractions with positive coefficients by Gaussian radial decomposition. In the bond expansion each closed path has trace bounded by the flat dimension, and the finite-volume expansion converges absolutely. Jensen in the flat spin law gives $H(1)\ge H(0)-C\kappa\sum_e\Vert O_e'-I\Vert _{\rm F}^2$ since the two-site tensor is scalar by rotations. Replacing $2O_e'-I$ by its orthogonal polar factor costs at most $C\Vert O_e'-I\Vert_{\rm F}^2$ in matrix norm, since its squared modulus is $I+2(O_e'-I)^t(O_e'-I)$. Hence $H(2)\le H(0)+C\kappa\sum_e\Vert O_e'-I\Vert_{\rm F}^2$. The relative entropy is $H'(1)-H(1)+H(0)\le H(2)-2H(1)+H(0)$ by convexity. Average with (1). For the pressure bound average the Jensen lower bound over the pure gauge law before exponentiating.

On any fixed bounded hopping interval take $b$ affine in $\kappa$ with bounded derivative. The pure gauge pressure changes by $O(1/B)$ by the unit plaquette bound. Thus the distributional pressure curvatures agree in the limit as $B\to\infty$, including any singular part, with error at finite side bounded by $C_N(1+\kappa_{\max})\rho_B\Vert f''\Vert_1$ against a compactly supported smooth test $f$, relative to the flat finite torus. The flat thermodynamic pressure exists by tiling and dropping boundary terms of bounded cost per omitted term. Nothing here proves continuity of the first derivative at a possible critical point.

The flat-model [Gaussian domination of Fröhlich, Simon and Spencer](https://math.caltech.edu/SimonPapers/65.pdf#page=3) and [the quadratic exponential argument (8)](sphere-rank.md#4-a-transported-lower-bound) give for $\kappa>0$ and any axial separation $r\ge1$ smaller than $L/2$

$$
                \mathbb E\Vert z'_x-z'_{x+r}\Vert^2
                \le C_N(1/\kappa+r^2\rho_B) .                   \tag{6}
$$

To see this take $P=I-(\tau_r+\tau_{-r})/2$ with $\tau_r$ the shift, and $C=P^{1/2}\Delta^+P^{1/2}/\kappa$ with $\Delta$ the positive nearest-neighbor Laplacian. The flat Gaussian bound for a zero-sum external field $h$ is $\log\mathbb E e^{\langle h,z\rangle}\le\langle h,\Delta^+h\rangle/(2\kappa)$ in real spin coordinates. Indeed the shifted spin partition with defects $|(z_x-a_x)-(z_y-a_y)|^2/2$ is maximized at constant real shift $a$. A maximum exists modulo constants by coercivity on the finite connected graph. Choose a maximizing array with as many equal neighboring pairs as possible. Reflect through a disagreement and the opposite cut. The crossing Gaussian kernels are positive by their real inner-product expansion. Cauchy implies both reflected copies also maximize. Together they have strictly more agreements than twice the old number, a contradiction. Expand the shifted squares at $a=\Delta^+h/\kappa$.

Linearize $\exp(t\langle z,Pz\rangle)$ by a real Gaussian and use the flat bound. Its log expectation is at most $-N\log\det(I-2tC)$ for $2t\Vert C\Vert <1$. The Fourier symbol gives $\Vert C\Vert \le C_N r^2/\kappa$ and the trace per site is at most $C_N/\kappa$ by the integrable four-dimensional Green function. Use $t=c\kappa/r^2$ with small fixed $c$. Jensen after changing measure adds the relative entropy divided by $t$, costing $O(r^2\rho_B)$ per site. This gives (6) by translation stationarity. At fixed hopping in the regime $1\ll r\ll\rho_B^{-1/2}$ one can take $t=\kappa\sqrt{\rho_B}/r$ for the lower bound $1-2N G_4/\kappa$ on the transported reading. Here $G_4$ is the integral of the inverse Laplacian symbol. In the trace, the extra oscillatory term has vanishing normalized sum by the integrable bound near zero and Riemann approximation away from zero since $r/L\to0$. The entropy cost then tends to zero, the exponent times the operator norm tends to zero and the difference between the straight and transported correlation is $O(r\sqrt{\rho_B})$ by (1). In particular $S^5$ has lower limit at least $1/64$ at unit hopping throughout this enlarged range by [the rational Green bound](sphere-rank.md#a-rational-check-of-the-rank-threshold).

For $0\le\kappa\le1$ use $R$ unchanged in (2). For $1\le\kappa\le C B$ let $w_x$ be the ordinary mean of the vectors $z'$ in a four-dimensional box at $x$ of integer side $d=\max(1,\lceil\sqrt{B/\kappa}\rceil)$. By (6), the triangle inequality along at most four axes and Jensen,

$$
   \mathbb E|w_x-z'_x|^2\le C_N(1/\kappa+d^2\rho_B),\qquad
   \mathbb E|w_x-w_y|^2\le C_N(1/(d^2\kappa)+\rho_B).
$$

For the second inequality the difference is a mean over opposite faces multiplied by $1/d$. Thus the first bound costs $O_N(J_B/\kappa)$, the second $O_N(\rho_B)$.

Normalize $w_x+(1-2|w_x|)_+g$ with one common independent standard complex Gaussian $g$. Its inverse cubed length has uniformly bounded mean at every fixed $w_x$. For $|w_x|\le1/4$ the Gaussian coefficient is at least $1/2$, for $|w_x|\ge1/2$ normalization is deterministic, and in between the density on a small ball about zero is uniformly bounded because a Gaussian of shrinking variance has center at least $1/4$ away. The difference across a bond is bounded by $(1+2|g|)|w_x-w_y|$ before normalization. The same Hölder estimate gives the gradient bound after normalization. The mean square mismatch from $z'_x$ is bounded by a constant times $|w_x-z'_x|^2$ at fixed inputs since a nonzero Gaussian coefficient requires $|w_x-z'_x|\ge1/2$. Complete this unit column to a matrix in $SU(N)$ using $N-2$ common Gaussian columns and the same projection construction as in Section 4, allocating the determinant completion to a different column. Multiply by $R_x$ on the left. This proves (1)–(2) together.

## 6. The wall cost

Let $\nu$ be the full law with wall marginal $Q$, with the other full law denoted by $\pi$. The ratios of their $1+\kappa$ are bounded above and below. Write the variables as the wall $w$, the crossing temporal links $c$ incident to a wall, and the remaining $u$. Decompose the Hamiltonian of $\nu$ into terms internal to $u$ and the nonnegative remainder $H_{\partial}$.

Draw independent configurations from $\pi,\nu$ and construct their joint frames. Retain the wall from $\pi$ and $u$ from $\nu$. For each crossing link from $x$ to $y$, draw independently in a Haar ball of radius $B^{-1/2}$ about $\widetilde R_x\widetilde R_y^\dagger$, using the frame belonging to the retained configuration at each end. Denote the resulting law by $\lambda$. Its wall and interior are independent with the stated marginals. Its conditional crossing density relative to Haar is bounded by $\exp(C_N s L^3\log B)$ even after integrating out the frames. Also the wall marginal $P$ has log density bounded above by $C_N s L^3\log B$. Indeed, condition on the complement. The wall exponent is Lipschitz in each coordinate with constant $O_N(B)$. Integrate about any proposed wall value on balls of radius $1/B$ for every coordinate to bound its relative density. Averaging over the complement keeps that bound.

The marginal of $u$ under $\nu$ divided by $e^{-H_{\rm int}(u)}/Z_\nu$ is at most one by nonnegativity of the remaining terms. Consequently

$$
           D(P\Vert Q)\le D(\lambda\Vert\nu)
                    \le C_N s L^3\log B+\mathbb E_\lambda H_{\partial}.
$$

The first inequality follows by factoring off the conditional relative entropy, nonnegative by Jensen. The wall-only terms have expectation $O_N(1)$ each by the unit-defect bounds and coupling comparability. In the retained frames each crossing temporal plaquette has expected squared chord at most $C_N\rho_B$ by the two spatial link estimates (1), the crossing-link balls and the triangle inequality. Each crossing spin cost is at most $C_N J_B$ in mean by (2), since both retained rotated vectors approximate $e_N$. For a source with $\kappa<1$ and bounded target hopping just use the squared chord bound four. There are $O(sL^3)$ such terms. Interchanging the laws proves (3).

## 7. A discrete test using only actual Wilson parameters

At two consecutive upward parameter values distance $\Delta$ apart, let $P,Q$ be their actual wall laws and put $X=\log(dQ/dP)/(L^4\Delta)$. For any fixed bounded wall reading $F$, the conditional function $h(x)=\mathbb E[F\mid X=x]$ is identical under the two laws. Their score laws are ordered, since tilting by an increasing exponential increases all upper-tail probabilities by the independent pair covariance identity. If $h(x)-h(y)\le M(y-x)$ for $x<y$ then coupling in increasing quantile order gives

$$
     \mathbb E_P F-\mathbb E_Q F
       \le M(\mathbb E_Q X-\mathbb E_P X)
       = M\frac{D(P\Vert Q)+D(Q\Vert P)}{L^4\Delta}.
$$

Apply this to [the fixed plane marks](wall-force.md#4-keeping-the-same-two-endpoint-signals). At fixed physical approximation use their bounded real reflected products $F_j,F_{2j}$ at delays $jh,2jh$ with $|F_l|\le K_0$ and means $A_j\ge A_{2j}\ge0$. Use $m$ independent copies of the actual Wilson system, bars for sample means and $\epsilon_l=e^{-rl}$ for fixed $r>0$. Form the single observable

$$
    c=\max(\bar F_{2j}+\epsilon_{2j},\epsilon_{2j}/2),\qquad
    a=\max(\bar F_j+\epsilon_j,c),\qquad Y=\log(1+\log(a/c)).
$$

Its population value is $\log U_j$ with $U_j=1+\log[(A_j+\epsilon_j)/(A_{2j}+\epsilon_{2j})]$. The same slope bound applies if $h$ is now the conditional mean of $Y$ at fixed $\bar X$, with $m$ canceling in the relative entropy factor since $mL^4\Delta\bar X$ is the product log likelihood ratio. Coupling only the central half of the two quantile laws costs at most twice the bound, because the separations are nonnegative. It suffices to test the slope along those pairs. At either endpoint the conditional means of $Y$ differ from the population $\log U_j$ in mean square by $O_{j,K_0,r}(1/m)$. Indeed the composition of the two maxima with this logarithm has Lipschitz constant at most $4/\epsilon_{2j}$ in the maximum norm, and both empirical means have variance at most $K_0^2/m$. Apply conditional Jensen. The additional error in each comparison is $O_{j,K_0,r}(1/\sqrt m)$. No hypothesis on a transfer for a synthetic action is needed.

For example, use equal subdivisions of width $\Delta\asymp L^{-\gamma}$, $0<\gamma<1/2$, in the original hopping parameter. Then adjacent $1+\kappa$ are comparable. At fixed number $s$ of measured planes, the cumulative cost is

$$
       O_N(M B J_B L^{-1+2\gamma})+
                          O_{j,K_0,r}(B L^\gamma/\sqrt m).
$$

Take $m=L^4$ and impose the slope test only on the indicated pairs. A uniform bound on $M B J_B L^{-1+2\gamma}$ would propagate a gap under the [endpoint hypotheses of the wall note](wall-force.md#5-a-less-restrictive-sufficient-bound-for-upward-induction). Indeed take the mesh limit first on every returning torus at fixed delays, then pass to the volume and mark limits. The added exponential leaves $U_j/j\to\min(hM_{\rm edge},r)$ at either endpoint by the positive spectral representation. With $r$ at least $h$ times the seed lower bound, a finite logarithmic loss suffices by the [conditional induction argument](rank-guide.md#3-a-conditional-induction-in-three-lines). The slope bound remains open. The intensive difference score can have shrinking range and differs from the instantaneous wall score. Discarding all variation in a grid cell need not bound the continuous one-sided loss. The discrete telescoping estimate concerns the endpoint ratio only.
