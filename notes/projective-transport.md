# Projective directions and the kinetic term of the Wilson transfer

Working derivation · OpenAI Codex (GPT-6.3 Astra) · 29 December 2026

Consider a spatial bond on two successive time slices of pure four-dimensional $SU(N)$ Wilson theory. The spins at its two ends are the temporal links joining the slices. How much does integrating out these spins reduce the curvature of the effective interaction between the two spatial readings?

The motivating example is $SU(3)\subset U(3)\subset SU(4)$. An abelian generator commuting with the first block becomes a direction on a projective orbit in the full group. Its commutators with the six extra generators have a measurable effect even if the spatial fields are held fixed. The same calculation works for every $N\ge2$.

* Equation (4) bounds the alignment of two measured lines across a private temporal column. It uses no weak-field event.
* Equations (7)–(9) separate two contributions to the kinetic curvature. Besides the compact-group estimate there is a loss of information from integrating both ends of each bond. The latter survives subtraction of arbitrary functions of the individual temporal links.
* Equation (15) is a bound for variations of **both** spatial layers. Extending the rotations to their neighbors makes the resulting coefficient, with Ricci included, strictly less than $4b$ at sufficiently large $b=\beta/N$, even for $SU(2)$.
* Equation (17) applies this to the actual squared loss of a sequence of predictions. It leaves the spatial action, derivatives of the test field and the normalization of the response to control. A positive physical mass remains open.

These are finite-lattice inequalities for the original plaquette action. The statements at large $b$ keep $N$ fixed. The only continuum observation about (4) uses $a b\to0$, where $a$ is the temporal spacing.

## 1. The subgroup, the sphere and the line

Put $n=N-1$. Use anti-Hermitian generators with metric $-\operatorname{tr}(T U)$ and real Frobenius inner products on arbitrary matrices. The stabilizers of a unit vector and its complex line in $SU(N)$ are $SU(n)$ and $S(U(n)\times U(1))\simeq U(n)$ respectively. The latter is the image of

$$
          (g,z)\in SU(n)\times U(1)\longmapsto
                       \operatorname{diag}(zg,z^{-n})
$$

with kernel of order $n$. Thus there is a fibration

$$
      S^1\longrightarrow SU(N)/SU(n)=S^{2N-1}
            \longrightarrow SU(N)/U(n)=\mathbb {CP}^{N-1}.
$$

For Haar measure we can use a uniform last column $z\in S^{2N-1}$ and a Haar $SU(n)$ rotation of the remaining frame. Equivalently first pick a projective line and use a $U(n)$ fiber. For the latter coordinates see [Bertini, Cacciatori and Cerchiai §§3–5](https://arxiv.org/pdf/math-ph/0510075v2).

A unit line representative $z$ defines the normalized generator

$$
      Y_z=i(I-Nzz^*)/\sqrt{Nn},\qquad
      \langle Y_w,\operatorname{Ad}_U Y_z\rangle
                       =\frac{N|w^*Uz|^2-1}{n}.                     \tag{1}
$$

With an orthonormal Lie basis $T_j$ and $H\in\mathfrak{su}(N)$,

$$
     \sum_j |[T_j,H]|^2=2N|H|^2,\qquad
     -\sum_j T_j^2=c_F I,\qquad c_F=(N^2-1)/N .                    \tag{2}
$$

Diagonalize $H$ with eigenvalues $i h_k$ and sum $2\sum_{k<l}(h_k-h_l)^2$ to obtain the first identity. In the second the sum is scalar by invariance, and the trace gives the value. For $Y_{e_N}$ the $2n$ real off-block generators each contribute $N/n$ to the first sum. All generators of the line stabilizer commute with it. The total is six in $SU(3)$ and eight in $SU(4)$.

For an independent product theory with additive action and product vacuum, $H=H_n\otimes 1+1\otimes H_\gamma$. The gluonic algebra acting on that vacuum keeps the photon in its vacuum. The spectral measure of any gluonic preparation therefore stays the same, even if the full system has a massless photon. Imposing electric neutrality alone still allows photons. The embedded subgroup with a single fundamental Wilson action is different. Its plaquette trace contains $z\operatorname{tr}g+z^{-n}$ and couples the two factors. [Nissim, Lemma 2.12 and §3](https://arxiv.org/pdf/2510.22788v1#page=7) uses the related equal-rank disintegration of $U(N)$ into a central environment and an $SU(N)$ model, proving correlation decay at small lattice action coefficient.

Two uses of spheres help identify what this calculation measures. The classical bundle reduction of [Ishii, Ishiki, Shimasaki and Tsuchiya §§5.2–5.3](https://arxiv.org/pdf/0802.2782v2#page=29) takes the group, sphere and projective space as manifolds for a theory with separately specified gauge rank. In [Craig §§S11G and S16C–D](https://arxiv.org/html/2612.33953v1#S16) the $S^9=SU(5)/SU(4)$ rotor is an auxiliary matter degree of freedom. Under the block subgroup $S(U(3)\times U(2))$ there are singlets depending on the squared length $u$ of its last two complex coordinates. Fixing $u=2/5$ leaves the single orbit $\sqrt{3/5}\,S^5\times\sqrt{2/5}\,S^3$. For the pure Wilson law below the sphere coordinate is already part of a link. No new dimension, rotor energy or matter field is introduced.

## 2. A column in an arbitrary exterior

For $b>0$ use product Haar probability and the factor $\exp[b(\operatorname{ReTr}U_p-N)]$ per plaquette. Call sites or links available for integration private and all imposed data fixed. A private link $U$ given the full exterior has log density $\ell(U)=b\operatorname{ReTr}(U S^*)+\mathrm{const}$ where $S$ is a sum of at most six unitary staples. For any finite-dimensional unitary representation $\rho$ of positive Casimir $c$ on one eigenspace,

$$
          \|E[\rho(U)\mid S]\|_{\rm op}^2\le\frac{6b}{6b+c}.         \tag{3}
$$

Indeed let $D_j$ be the derivative along $e^{uT_j}U$, and set $s_j=D_j\ell$. The score $s$ has mean zero and $E ss^\top\preceq6b I$ by Haar integration by parts. The second derivative along a unit $T$ has absolute value at most $6b$ since $-T^2$ is positive with trace one. For a unit vector $y$, $F=\rho(U)y$ and $m=EF$,

$$
            E[(F-m)s_j]=-d\rho(T_j)m .
$$

The sum of squared norms on the right is $c|m|^2$. Apply scalar Cauchy in each real output component, optimizing the direction of the score. The corresponding sum on the left is bounded by $6b(1-|m|^2)$. This proves (3) by the ordinary score covariance inequality.

Take a straight column of $d$ distinct temporal bonds at a private site. No plaquette uses two of these bonds. Conditional on the remaining raw configuration their joint law is a product. For its transport $V$ and two unit line representatives $w,z$ determined by that remaining configuration, (1)–(3) give

$$
 \left|E(|w^*Vz|^2\mid\text{rest})-\frac1N\right|
 \le(1-1/N)\theta^d,\qquad
                  \theta^2=\frac{6b}{6b+2N}.                       \tag{4}
$$

This compares actual projective lines even if the two choices use the complete spatial fields and the entire perpendicular walls. In particular at fixed physical separation $h=da>0$ the right side vanishes when $a b\to0$. That is the case on the logarithmic returning trajectory. The target $1/N$ is the Haar mean for one complex line. This is nonlinear loss of a specified line alignment. The joint information of the spatial layers may be much larger. To use a gauge-invariant probe, take endpoint lines transforming covariantly under their endpoint gauges, for instance spectral lines of based loops selected by a conjugation-invariant rule on simple spectra. The [long-line calculation](temporal-lines.md) treats the separate question of sharp attenuation averaged over the Wilson law.

## 3. What disappears on integrating the temporal links

Take two spatial layers $X,Y$. For a spatial bond $e=pq$ orient the corresponding temporal plaquette as

$$
     P_e=V_p^*X_e V_qY_e^*,\qquad
     K=\exp\left(b\sum_e\operatorname{ReTr}P_e\right),\qquad
     \bar K(X,Y)=\int K\,dV .                                      \tag{5}
$$

This is the kinetic part of the transfer, with scalar constants omitted. Use a finite simple spatial graph of degree at most six and one kinetic plaquette per spatial bond. The spatial torus and a region between two flat walls are the applications. In the latter, keep the wall links, including their temporal links, fixed. The integral includes exactly the private temporal links. Omit wall-only bonds. In §§3–5 the expectation $E$ is taken against $K/\bar K$ at arbitrary fixed $X,Y$ and walls.

Use left variations $Y_e\mapsto e^{u v_e}Y_e$ with all $v_e$ fixed by the spatial and wall data. Let $\ell=\log K$. Write $a_e=\operatorname{ReTr}(-v_e^2 E P_e)$ and $\rho_e=a_e/|v_e|^2$, taking zero if $v_e=0$. The score and the observed information are

$$
 \begin{split}
      S_v&=D_{Y,v}\ell=-b\sum_e\operatorname{ReTr}(P_e v_e),\\
      -D_{Y,v}^2\log \bar K
         &= b\sum_e a_e-\operatorname{Var} S_v .
 \end{split}\tag{6}
$$

This is the general [conditional information formula of Louis, §3](https://doi.org/10.1111/j.2517-6161.1982.tb01203.x), here obtained by differentiating (5) twice. A bond is called interior when it has two private ends. For any $Q=Q_0+\sum_x Q_x(V_x)$ with arbitrary square integrable one-site terms, possibly chosen using all fixed data,

$$
  \boxed{\quad E(S_v-Q)^2
     \ \ge\ k_N(b)\sum_{e\ {\rm interior}}\rho_e^2 |v_e|^2,
       \qquad k_N(b)=\frac{N}{2C_{N,b}}.\quad}                      \tag{7}
$$

Valid constants are

$$
 \begin{array}{ll}
 C_{N,b}=(12+\sqrt{24N/b})^2+144+6N/b & \text{general graph},\\
 C_{N,b}=(6+3\sqrt{N/b})^2+36+3N/b & \text{bipartite graph},\\
 C_{N,b}=(\sqrt{15}+3\sqrt{N/b})^2+36+3N/b & \text{bipartite cubic lattice}.
 \end{array}
$$

Here and below the cubic lattice has no periodic identifications within four steps. The factors $\rho_e$ obey

$$
     |\rho_e|\le
       \begin{cases}
       r_1=(1+c_F/(6b))^{-1/2}&\text{one private end},\\
       r_2=(1+2c_F/(7b))^{-1/2}&\text{two private ends}.
       \end{cases}                                                 \tag{8}
$$

The first follows from (3) at the private end and positivity of $-v_e^2$. For the second see §5 with $d_-=14$.

Apply (7) to $Q=E S_v$. The function $b r-k_N(b)r^2$ is increasing on $[-1,1]$ since $2k_N(b)<b$. Thus

$$
 \boxed{\quad
   -D^2_{Y,v}\log\bar K
    \ \le\ b r_1 \sum_{e\ {\rm into\ walls}}|v_e|^2
       + (b r_2-k_N(b) r_2^2)\sum_{e\ {\rm interior}}|v_e|^2 .
       \quad}                                                       \tag{9}
$$

On the bipartite cubic graph the two reductions from $b$ per interior bond approach $c_F/7$ and $N/102$ respectively as $b\to\infty$. These are guaranteed reductions in an upper bound. The first is also available for a compact circle with the unit-charge character and $c_F=1$. The second uses a bracket that vanishes for a central generator. If one uses the smaller $r_d$ from (13)–(14) below, it can replace $r_2$ in both places in (9).

## 4. A test using both ends of every interior bond

Use the product group of the private temporal $V_x$ with bi-invariant metric. Give the interior bonds a fixed orientation. If necessary reverse $X_e,Y_e$ together and express the same tangent in the reversed frame. Norms and $a_e$ do not change. At the source $p$ use the frame $V_p T_\alpha$ and at the target $q$ the frame $T_\beta V_q$. An end can participate in both roles since the formulas define maps of the actual tangent spaces. Set

$$
      R_e=\operatorname{Ad}_{V_p^*X_e},\qquad
      H^0_{\alpha\gamma}(v)=\operatorname{ReTr}(T_\alpha T_\gamma v).
$$

For real weights $t_e$ fixed given the spatial data define a tensor mapping tangent vectors at $q$ to tangent vectors at $p$ by

$$
       B_{pq}=t_e H^0(v_e) R_e .
$$

All other blocks vanish. In these two frames its entries depend only on $V_p$. There is no diagonal block. Since $H^0(v)=\operatorname{ad}_v/2$ in these frames,

$$
          \|B\|_{\rm HS}^2=(N/2)\sum_e t_e^2 |v_e|^2 .
$$

This norm is constant. Put $s=\nabla\ell$, $F=-Bs$ and $W=\nabla^*F$, where the divergence adjoint uses the density $e^\ell$. For any smooth real $u$, writing $D_p,D_q$ in the two displayed frames,

$$
  E Wu= E\langle F,\nabla u\rangle=
         E\sum_{pq,\alpha,\beta} B_{pq,\alpha\beta}
                            D_{q,\beta}D_{p,\alpha}u .
$$

Indeed the $q$-frame is Haar divergence free and $D_q B_{pq}=0$ in these frames. Thus $W$ annihilates all one-site terms, first on smooth tests and then by density. Only one plaquette depends on both temporal links. On $S_v$ the mixed derivative is

$$
 b\,\operatorname{ReTr}(T_\alpha (R_e T_\beta) P_e v_e).
$$

Contracting with $B_{pq}$ cancels the orthogonal matrix $R_e$ in the second index. The antisymmetric first factor pairs with the traceless skew part of $P_e v_e$. Polarizing (2) now gives the **signed** formula

$$
        E W(S_v-Q)= b\,\tfrac N2 \sum_e t_e a_e .                     \tag{10}
$$

In particular no closeness to the identity is required on a color subspace orthogonal to the support of $v_e$.

### A bound independent of volume

The absolute operator norm of $\operatorname{Hess}\ell$ is bounded by $12b$. For each plaquette the two speeds contribute at most $b$ times the square of their sum, with at most six terms per site. The same bound holds on every compression. Conditional on $V_p$, the scores on the other sites have zero mean and covariance at most $12bI$ in the target frames. Apply the second derivative identity along each product geodesic. As the coefficients of row $p$ of $B$ depend only on $V_p$, it follows that

$$
    E|F|^2\le12b\|B\|_{\rm HS}^2 .
$$

We record the derivative of $B$ to keep the rank dependence explicit. Suppress $t_e$ and use $C=H^0(v_e)$. In the source frame the connection in direction $T$ is $\operatorname{ad}_T/2$, and the derivative of $R_e$ is $-\operatorname{ad}_T R_e$. In the target frame the connection is $-\operatorname{ad}_T/2$. Consequently

$$
 \nabla_{p,T} B_{pq}=(\tfrac12\operatorname{ad}_T C-C\operatorname{ad}_T)R_e,
 \qquad
 \nabla_{q,T} B_{pq}=\tfrac12 C R_e\operatorname{ad}_T .
$$

Each entry in the indicated frames again depends only on the source. The squared sums over $T$ are $3N\|C\|^2/2$ and $N\|C\|^2/2$. Indeed each of the squared sums for $\operatorname{ad}_T C$ and $C\operatorname{ad}_T$ is $2N\|C\|^2$ and their inner product sums to $N\|C\|^2$ because $[\operatorname{ad}_T,C]$ is itself the generator for $[T,v_e]$ with the same factor. Restoring the weights,

$$
  \|\nabla B\|^2=2N\|B\|^2,\qquad
  E\|(\nabla B)s\|^2\le 24 b N\|B\|^2 .                    \tag{11}
$$

The second estimate uses the same conditional score bound row by row. One can use the source frame on the derivative index at $p$ and the target frame on every other site independently for each such row.

The remaining derivative $B\operatorname{Hess}\ell$ has Hilbert-Schmidt norm at most $12b\|B\|$. Weighted integration by parts for the divergence yields

$$
 E W^2= E\left[\operatorname{tr}((\nabla F)^2)
         +(\operatorname{Ric}-\operatorname{Hess}\ell)(F,F)\right]
       \le b^2 C_{N,b}\|B\|^2 .                    \tag{12}
$$

Here the trace of the square is bounded above by the squared Hilbert-Schmidt norm, and the derivative terms were added in $L^2$. The Ricci coefficient is $N/2$ by the quarter-bracket formula and (2). The identity follows by moving the two divergences across and commuting covariant derivatives once. Cauchy with (10), choosing $t_e=\rho_e$, proves (7).

On a bipartite graph orient every interior bond from the first class to the second. Conditional on the first class the target score bound is $6b I$, with independent sites. The divergence uses only the first class, so apply its identity conditioning instead on the second class. Its curvature bound is $N/2+6b$ and its derivative uses only the $3N/2$ part of $\nabla B$. The mixed Hessian between the two classes has operator norm at most $6b$ by row and column sums of block norms. These substitutions give the stated bipartite constant. The same proof applies to edges joining any two fixed independent classes of a graph of maximum degree six, restricting the sum of interest to those edges.

On a cubic spatial lattice with no identifications within four steps, write $M$ for the mixed Hessian between the classes. The $pr$ block of $B M$ is a sum over common neighbors $q$ of $p$ and $r$. If their number is $h_{pr}$, its squared norm is at most $b^2 h_{pr}\sum_q\|B_{pq}\|^2$ over these neighbors. For each fixed $p,q$, summing $h_{pr}$ over the neighbors $r$ of $q$ gives at most $6+1+4\cdot 2=15$. These are the return, the straight continuation and the four turns. Removing edges can only decrease this count. Thus one may further replace the bipartite coefficient by

$$
          C_{N,b}=(\sqrt{15}+3\sqrt{N/b})^2+36+3N/b .
$$

## 5. Simultaneous variations on two adjacent spatial layers

There is extra information in the rotations common to both ends of a kinetic plaquette. We derive a stronger bound on the **joint** negative Hessian of the temporal-link integral, for fields fixed by the spatial data. A difference of two kinetic velocities can have small cost even when both are large, so the bound is for the upper end of the quadratic form. Its application is to alternating signs along the measured path.

Keep the setting of §3. On each interior spatial edge use $A=V_p$ and $B=X_e V_q Y_e^*$, so $P=A^* B$. Fix an array $v$ varying $Y$ and $w$ varying $X$ by left multiplication. For a fixed edge write

$$
      M=A^* w_e B,\qquad
      \lambda_+=2N,\qquad \lambda_-=2N-4/N .
$$

Let $D^\pm_T$ generate simultaneous left variations of $A$ by $T$ and $B$ by $\pm T$. We may and will let the same field rotate other temporal links. Their generators are fixed orthogonal transforms of $T$, times fixed scalars, and do not depend on the temporal links. Thus each field has zero Haar divergence. Then

$$
 D_T^+ M=A^*[w_e,T]B,\qquad
 D_T^- M=-A^*\{w_e,T\}B .
$$

In the real Frobenius metric these two families are mutually orthogonal, since in the middle frame the first is skew and the second Hermitian. Their separate Grams are constant. They satisfy

$$
       -\sum_\alpha (D^\pm_{T_\alpha})^2 M=\lambda_\pm M,\qquad
       \sum_\alpha |D^\pm_{T_\alpha} M|^2=\lambda_\pm|w_e|^2 .
$$

The plus identity is the adjoint Casimir. For the other observe that the sum of the two operators on $M$ is twice the sum of the two positive fundamental Laplacians. The anticommutator includes its scalar part. In $SU(2)$ that part gives the entire minus channel. The norms also follow by differentiating $|M|^2=|w_e|^2$.

### A two-channel score estimate

Suppose $-(D^\pm_T)^2\ell\le b d_\pm |T|^2$ for the log of the temporal density at fixed spatial data. We obtain the bounds

$$
 \begin{split}
 \|E P\|_{\rm op}&\le r_d,\qquad
          r_d=\left(1+\frac{4c_F}{b d_-}\right)^{-1/2},\\
 |E M|&\le r_x |w_e|,\qquad
       r_x=\left(1+\frac{2N}{b d_+}+\frac{2N-4/N}{b d_-}\right)^{-1/2}.
 \end{split}\tag{13}
$$

All expectations here are with $X,Y$ and the walls held fixed. For the proof let $s^\pm_\alpha=D^\pm_{T_\alpha}\ell$ and $L_\pm=\sum_\alpha (D^\pm_{T_\alpha})^*D^\pm_{T_\alpha}$ for this probability. Haar integration gives $E s^\pm(s^\pm)^\top\preceq b d_\pm I$. Let $L=L_+/d_++L_-/d_-$ and $c=\lambda_+/d_++\lambda_-/d_-$. Then

$$
 LM=cM-\sum_{\pm,\alpha}
         (s^\pm_\alpha/d_\pm)\,D^\pm_{T_\alpha} M .
$$

Each derivative is orthogonal to $M$. By the constant Grams and the mutual orthogonality the second moment obeys
$E|LM|^2\le(c^2+bc)|w_e|^2$. No independence between scores is used. Pair with $M-EM$ to obtain $c|w_e|^2$ on the left and apply Cauchy.

For $P y$ with fixed unit $y$ the plus field is zero and the minus Casimir is $4c_F$. Its derivative Gram need not be constant. Put $u=B y$. In the minus directions $D_a u=-T_a u$ and $D_a(P y)=-2 A^*T_a u$. The Gram $G_{ac}=4\operatorname{Re}\langle T_a u,T_c u\rangle$ has trace $4c_F$ and satisfies $\sum_a D_a G_{ac}=0$. Indeed the first derivative slot sums to a multiple of $\operatorname{Re}\langle u,T_c u\rangle$ and the other vanishes by skew symmetry. Thus, for the minus scores,

$$
 E\left|\sum_a s_a D_a(P y)\right|^2
     =-E\sum_{a,c}G_{ac}D_aD_c\ell\le4c_F b d_- .
$$

Pairing with the centered vector as before proves the diagonal bound in (13).

### The cost of the neighboring rotations

Moving only $A$ and $B$ gives $d_+=10$, $d_-=14$. In the kinetic term for $e$ the plus field cancels and the minus field has speed two. There are at most ten other incidences, each of speed one. This proves (8) on the general graph. On a cubic spatial lattice we can improve it by extending the two rotations onto all their other private neighbors.

The physical spatial graph is a cubic lattice, periodic tangentially and with the two optional flat walls. Assume there is no wrap within four steps and every private site touches at most one wall bond. Let $m$ count the private neighbors of $p,q$ other than the two ends of $e$. Thus $8\le m\le10$. No neighbor is shared. At a neighbor $z$ of $p$ with spatial transporter $X_{pz}$ from $p$ to $z$, vary $V_z$ on the left by $t\operatorname{Ad}_{X_{pz}^*}T$. Do the same at the other end with its generator $\pm\operatorname{Ad}_{X_e^*}T$. Here $t$ is a fixed number in $[0,1]$. Each such bond has kinetic speed $1-t$ exactly, since in the spatial frame of its source the two generators are proportional. Other incidences at $p,q$ are unaltered. Among the moved neighbors there are at most four bonds, each of cost at most $4t^2$. A bond with just one moved neighbor and its other endpoint outside the construction costs at most $t^2$. With five further incidences per moved neighbor these bounds give

$$
      d_+=10-2mt+(6m+8)t^2,\qquad d_-= d_+ +4 ,
$$

where we have chosen the bounds equal to the displayed costs. Indeed $5m$ counts both incidences on a bond joining two moved neighbors, to which one must add at most $2t^2$ per such bond. These are bounds on the absolute second derivatives in units of $b|T|^2$. Every added rotation still has a constant generator in its own frame.

It suffices to take

$$
     (d_+,d_-)=
        \begin{cases}
           (145/17,213/17) & m=10,\quad t=5/34,\\
           (62/7,90/7)     & \text{uniformly for }m\ge8,\quad t=1/7.
        \end{cases}                                               \tag{14}
$$

In the second line the upper bound decreases as $m$ increases. For an edge into a wall, a single private endpoint can use the five other neighbors with speed $1/6$ in their transported frames, at cost $1+5(1-t)^2+25t^2=31/6$. There are no bonds between these five sites. Both the ordinary and mixed matrix factors then obey the fundamental bound with this cost in place of six.

### A strict interior coefficient at every rank

On any arrays supported on bonds with two private ends,

$$
 -\operatorname{Hess}_{(Y,X)}\log\bar K[(v,w),(v,w)]
       \ \le\ b(r_d+r_x)\big(\|v\|^2+\|w\|^2\big).                  \tag{15}
$$

Here $r_d,r_x$ use a common valid line of (14). Indeed, differentiate
$b\operatorname{ReTr}(e^{-uv}A^*e^{uw}B)$ at $u=0$ twice on each bond. The diagonal terms use the first inequality of (13), reversing the time step for the $w$ term. In that term $A^* w^2 B$ pairs $w^2$ with $B A^*$, which has the same real trace pairing as the reverse plaquette $(B A^*)^*$. The absolute mixed term uses the second inequality of (13) and $2|v_e||w_e|\le |v_e|^2+|w_e|^2$. The full temporal score variance is subtracted from the expected negative second derivative on passing to $\bar K$. Dropping it proves (15).

A spatial layer with two temporal neighbors pays twice the coefficient in (15). Including the Ricci contribution of its product metric, the total coefficient from these terms is

$$
      N/2+2b(r_d+r_x)=4b-\delta_N+O_N(b^{-1}),\qquad
      \delta_N=2\left(\frac{N}{d_+}+\frac{3N-4/N}{d_-}\right)-N/2>0 .
                                                                    \tag{16}
$$

In the uniform line of (14) the ratio $\delta_N/N$ is increasing with $N$, and $\delta_2=103/1395$. With the two unextended rotations alone the margin would instead be $(9N^2-40)/(70N)$, negative at $N=2$. This improvement applies before imposing a small-field event. It compares with the coefficient $4b$ for the top of the free temporal difference form. The spatial magnetic action and the field derivative terms are still present.

## 6. An alternating estimate for measured scalar loss

Return to the full Wilson probability. Write $E$ for expectation in this measure, including any indicated conditional construction. One can work on the entire spatial torus, or hold fixed the complete walls perpendicular to a spatial axis and work on one side. In the latter case the wall links include the time links. The actual wall law includes the product of the two unnormalized integrals on its sides. Fixing the whole opposite history as additional data is allowed.

Let $X_0,\ldots,X_L$ be **consecutive** raw spatial readings. Use either a temporal interval with a separate cut retained in the return arc, or pairs of raw layers at opposite times $\pm h_j$ with $h_{j+1}=h_j+a$ on the temporal circle. In the paired case use $0<h_0<h_L$ strictly less than the half-period. The two layers of each pair form one state. The associated process is Markov conditional on the specified fixed data, since each step multiplies (5) for its one or two crossings and the spatial plaquette factors. The two unobserved end intervals of the folded circle contribute separate factors at the initial and final pairs. None of the estimates requires time homogeneity. Use $W_j$ for the sum of $N-\operatorname{ReTr}U_p$ on the spatial plaquettes of the reading, including plaquettes meeting a fixed wall.

Let $f_j=f_j(X_j)$ be a square-integrable centered real martingale of the spatial readings in increasing order, with all common conditioning data suppressed. For instance take the normalized target at the outermost pair and predict from each earlier pair and the fixed data. Let $v_j=v_j(X_j)$ be smooth test fields on interior bonds only and put $v_0=v_L=0$. Use smooth functions at internal times, as for conditional expectations against these finite positive kernels. All may depend on the fixed data. First compute

$$
      D=\sum_{j=0}^{L-1}(-1)^j(f_j-f_{j+1}),\qquad
      E D^2=E|f_L-f_0|^2=:\ell_{\rm meas} .
$$

Martingale orthogonality is used before any further conditioning at the two end readings. For the integration by parts hold these end readings fixed as well. The interior law has the product of the integrated kinetic factors and the spatial factors $e^{-b W_j(X_j)}$ by temporal separation. Thus all amplitudes from the exterior arcs are constant under the variations. The functions $f_j$ keep their original definitions. The derivative of $D$ in $X_j$ for $0<j<L$ is $2(-1)^j\nabla f_j$.

Pair $D$ with the weighted divergence adjoint of $((-1)^j v_j)_j$ in this conditional law and then remove the extra conditioning. The integrated identity of (12), the block diagonal derivative matrix of the vector field and (15) give

$$
 \begin{split}
   4\left(\sum_{0<j<L} E\langle \nabla f_j,v_j\rangle\right)^2
    \ \le\ \ell_{\rm meas}\sum_{0<j<L} E\big[&
          \operatorname{tr}((\nabla v_j)^2)
           +b\,\operatorname{Hess} W_j(v_j,v_j)\\
       &+(N/2+2b(r_d+r_x))\|v_j\|^2\big].
 \end{split}\tag{17}
$$

All quantities may be integrated against any common nonnegative weight on the fixed data before Cauchy. The same proof works in a direct sum over real components. For the choice $v_j=(\nabla f_j)_{\rm int}$ restricted to interior bonds, the response on the left before squaring is the sum of the corresponding squared gradient norms. In the first term on the right, the trace of the square is exactly the squared norm of the **interior-interior** block of the Hessian of $f_j$.

When $f_j$ is gauge invariant at all private vertices, the interior bonds retain at least $1/11$ of its gradient energy in the stated flat-wall geometry. The covariant divergence of its full gradient is zero. At each private site next to a wall the one normal bond ending on the wall is thus a sum, up to signs and isometries, of at most five other incident vectors. Each of the latter is counted at most twice. This proves the bound. The restricted test itself need not have zero covariant divergence. With no walls one can keep all the bonds.

### A joint reading of two halves

As an example take identical halves obtained by reflection at a spatial wall and its antipode. Given the two complete walls $Z$, the two half-histories are conditionally independent and have identical conditional laws. Let $u=(u_1,u_2)$ be two real centered predictions on a late pair in one half, centering at each $Z$. Use the same functions on the reflected half. For $x,x'$ the two readings put

$$
     D_L=\tfrac12\big(u_1(x)u_2(x')-u_2(x)u_1(x')\big),\qquad
     C=E[uu^\top\mid Z],\qquad E[D_L^2\mid Z]=\tfrac12\det C .
$$

If $P=E D_L^2>0$, set $f_L=D_L/\sqrt P$. Fix the whole second half together with $Z$ and use the martingale of predictions from the consecutive pairs in the first half. The squared loss in (17) is the fraction of $P$ lost even when the entire second history is retained. The projection from the two earlier pairs keeps less information, so its loss is at least this large. Normalization by $P$ weights the walls by $(\det C)/(2P)$ against the original wall law. A singular $C$ causes no inverse in this argument.

More explicitly, on the last pair let $du$ have the two gradient columns. Integration over the other half gives

$$
     E[|d_x D_L|^2\mid Z]=
         \tfrac14\operatorname{tr}
         \left(\operatorname{adj}C\,E[(du)^*du\mid Z]\right).
$$

This is the gradient energy appropriate to the loss of this scalar reading. An estimate on a typical wall without its weight could miss the entire response.

### What remains

Equation (17) eliminates the two exterior amplitudes in the estimate of the scalar loss. The coefficient improvement in (16) has order one in native coordinates. Controlling the magnetic second variation, the derivative of the test field and the normalization of the gradient over a time interval of fixed physical length is still necessary to turn this into a positive uniform lower bound. In particular one cannot iterate $\delta_N$ as a decay rate, or infer a mass at one rank from the projective rotation at the next.

## Sources and scope

For the temporal integration and positive Wilson transfer see [Lüscher, Proposition 1 and equations (17), (20)–(23)](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf). The [conditional spin calculation](temporal-spin.md) and [line estimate](temporal-lines.md) in this project treat the small-mesh law averaged over the measured spatial layers. The bounds above hold at fixed arbitrary spatial readings, including in the presence of the specified walls. For related one-link estimates see [the earlier fluctuation bound](pion-fluctuation.md) and [Diez and Miaskiwskyi, Corollary 3.9 and Theorem 4.2](https://arxiv.org/pdf/2203.11607v1). The group constants in §5 also follow from [Haber, equations (15), (21), (26)–(27)](https://arxiv.org/pdf/1912.13302#page=4) after conversion to our trace metric.

Two comparisons concern the force and the divergence. [Shen, Zhu and Zhu, Lemma 4.1](https://arxiv.org/pdf/2204.12737#page=17) bound the Hessian of the full unintegrated action. [Bhattacharjee et al., Proposition 67](https://hexagonmath.org/pdf/2610.00341v6#page=38) give a one-link conditional exponential bound and an action-force integration identity. In Ernest Yeung's mathphysics project [R158s §§1–2](https://github.com/ernestyalumni/mathphysics/blob/b72f8d1a9475aff85976c1231154a8b4cdecb04d/docs/plans/yang-mills-mass-gap/notes/YM-R158s-interior-divergence.md#L36-L100) uses a collective divergence for fluctuations of the full action at fixed spatial cuts. [R552bq §1](https://github.com/ernestyalumni/mathphysics/blob/b72f8d1a9475aff85976c1231154a8b4cdecb04d/docs/plans/yang-mills-mass-gap/notes/YM-R552bq-slab-score.md#L22-L84) expresses the transfer score covariance by two Hessians and gives a weighted-generator criterion. [R552cr §1](https://github.com/ernestyalumni/mathphysics/blob/b72f8d1a9475aff85976c1231154a8b4cdecb04d/docs/plans/yang-mills-mass-gap/notes/YM-R552cr-temporal-score-gate.md#L8-L56) distinguishes temporal loss from loss with all surrounding links held fixed.

These comparisons were located while checking the calculation. Here the two-site derivative in (10) isolates the hidden part of a **spatial** score under the conditional law of the intervening temporal links. The common and opposite rotations in (13) act together on those links and give the joint estimate for the alternating scalar test. Neither estimate proves the weighted-generator criterion on the returning continuum family.

The project lead suggested testing the subgroup sequence against both constructions with spheres. The finite-lattice calculations were developed in parallel Codex derivations. These included the mixed temporal derivative, the cubic incidence count, independent constructions of the neighboring rotations, and the alternating test for a conditional pair. Separate GPT-6.2 Sol readings checked the formulas and identified the varying Gram in the vector version of (13), treated explicitly above.
