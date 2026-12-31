# What survives the projection of a Wilson loop to one fewer color?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](projected-curvature.pdf) · [Joint fluctuation law](joint-curvature.md) · [Bond section](sphere-force.md#2-a-section-adapted-to-two-colors)

In the transition $SU(n+1)\to SU(n)$ a projected plaquette can have much larger curvature than the parent plaquette. One term is the area swept out by the fluctuating color direction. In four dimensions the area becomes comparable with the weak curvature at hopping of order $\sqrt b$, with $b$ multiplying the **unnormalized** real trace. Below this scale there is a distinction between the steps ending in three, four and five colors when going **up**. Beginning at five colors, one projected plaquette still reveals the parent Gaussian scale in the splitting of a cluster of eigenvalues. At the earlier steps an arrangement of several faces suffices.

The calculations concern fixed sets of lattice bonds on the interacting Wilson path. An eigenvalue spacing of a unitary holonomy is distinct from a transfer energy. The results identify a local reading to use in a gap comparison. No lower bound on a physical mass follows from a variance at a fixed number of lattice spacings.

## 1. An exact quadrilateral identity

Use the [section (2)](sphere-force.md#2-a-section-adapted-to-two-colors). Set $N=n+1$, $e=e_N$. Perpendicular spaces in this note are **complex** perpendicular spaces. They omit the real tangent direction $ie$ of the sphere. For a unit vector $p=(w,a)$ the section is $s(p)=R_{p\leftarrow e}\operatorname{diag}(r^{-1/n}I_n,1)$, where $r=(1+a)/(1+\bar a)$ with the indicated branch. Here $R_{p\leftarrow q}$ is a unitary map from the frame of the unit vector $q$ to that of $p$. It sends $q$ to $p$, and its restriction to $v\perp q$ is

$$
     R_{p\leftarrow q}v
      =v-(p+q)\frac{p^\dagger v}{1+p^\dagger q}.                 \tag{1}
$$

The formula at $q=e$ follows by multiplying the section without its last diagonal factor. Unitary equivariance gives the general case. The map on the perpendicular space preserves inner products by $\Vert p+q\Vert^2=2+2\Re p^\dagger q$. Its inverse is $R_{q\leftarrow p}$. Exclude antipodal consecutive vectors, a null condition in the applications.

On a directed bond write $U_i=R_{U_i e\leftarrow e}\operatorname{diag}(q_i,1)$ with $q_i=r_i^{-1/n}h_i\in U(n)$, $h_i\in SU(n)$. Under reversal the two smaller unitary matrices are inverted. Indeed equivariance and inversion of (1) give this for $q_i$ and the scalar branch is conjugated. For the ordered product $U=U_0U_1U_2U_3$ let $G_0=I$, $G_i=U_0\cdots U_{i-1}$, $p_i=G_i e$ and $H=h_0h_1h_2h_3$. The full ambient product has final vector $p_4=Ue$. By successive conjugation,

$$
 R_{p_4\leftarrow p_3}R_{p_3\leftarrow p_2}
 R_{p_2\leftarrow p_1}R_{p_1\leftarrow e}
     = U\operatorname{diag}((q_0q_1q_2q_3)^{-1},1).
$$

Close the quadrilateral with $e$ in place of $p_4$. Define $H_0$ on $e^\perp$ by inverting this closed product. Define $A$ by restriction to the same subspace. Then

$$
  \left(\prod_i r_i^{-1/n}\right)H=H_0 A,\qquad
          A=R_{e\leftarrow p_3}R_{p_3\leftarrow Ue} U
                   \big|_{e^\perp}.                              \tag{2}
$$

**Rank bound at all angles.** Let $u_i=p_i+p_{i+1}$ with $p_4$ now replaced by $p_0=e$. By (1) every increment of a transported perpendicular vector lies along the corresponding $u_i$. But $u_0-u_1+u_2-u_3=0$. The total increment also lies in $e^\perp$ and $e^\dagger u_0\ne0$. Thus the increment belongs to a subspace of dimension at most two. Inverting preserves the rank of the difference from identity. Hence

$$
                 \boxed{\quad\operatorname{rank}(H_0-I)\le2.\quad} \tag{3}
$$

This is before removing the scalar trace. An arbitrary scalar subtraction from $H_0-I$ need not preserve its rank. The multiplicity of the central eigenvalue survives every common phase. At flat ambient holonomy $A=I$ exactly. The argument applies even to four composite sides with the section taken on each total transporter.

Write $q=p_3$, $d=q_{1:n}/(1+e^\dagger q)$ and define $L_q v=(v,-d^\dagger v)$. At $U=\exp Z$ near identity,

$$
        A=I+ L_q^\dagger Z L_q + O_q(\Vert Z\Vert^2).             \tag{4}
$$

For verification take $v,w\perp e$, put $u=Ue$ and apply (1) twice. One gets

$$
 \begin{split}
 w^\dagger A v={}&w^\dagger Uv
  -\frac{w^\dagger q}{1+e^\dagger q}e^\dagger Uv\\
 &-\left[w^\dagger u+
      \frac{w^\dagger q}{1+e^\dagger q}(1-e^\dagger u)\right]
                      \frac{q^\dagger Uv}{1+q^\dagger u}.
 \end{split}
$$

Substitution gives (4), uniformly away from $q=-e$. One also has
$\Vert A-I\Vert\le C\Vert U-I\Vert/\Vert q+e\Vert^2$ globally. This is immediate from unitarity when $\Vert U-I\Vert\ge\Vert q+e\Vert^2/8$. Otherwise $|1+q^\dagger u|\ge c\Vert q+e\Vert^2$, $|q^\dagger Uv|\le C\Vert q+e\Vert\Vert v\Vert$, and $\Vert d\Vert\le2/\Vert q+e\Vert$. Apply the displayed identity.

## 2. The crossover in a weak Wilson box

Work on the even tori of [the joint Wilson and vector calculation](joint-curvature.md#1-the-joint-projection), with $L\ge b^2$, $b\to\infty$ and initially $1\ll\kappa\ll b$. Use unitary gauge with the remaining $SU(n)$ frames fixed on an old spanning tree of the patch, leaving the root unrotated. The joint local law on each fixed patch gives the following inputs.

* The matrices $\sqrt b\,\log U_p$ of the full plaquettes converge to a centered Gaussian $G_p$ in $\mathfrak{su}(N)$ with covariance $\mathcal P_{pq}I$ in the metric $-\operatorname{tr}(XY)$. Here $\mathcal P$ is the orthogonal projection onto lattice curls, with diagonal $1/2$ in four dimensions.
* The scaled tangential displacements of the last columns converge to independent real gradient Gaussian components with covariance the projection onto gradients, independently of $G$. The convergences include all fixed moments.

Use the local logarithm near identity with a bounded extension for exceptional matrices. The difference from the skew projection in the joint calculation after scaling tends to zero by [its uniform moments (5)](joint-curvature.md#2-a-trace-identity-excludes-missing-fluctuations). The joint calculation transports by **full** links. In the old tree gauge full links along the tree are sections and have distance $O(\kappa^{-1/2})$ from identity in each fixed probability norm. Each full transporter on another fixed path differs from this one by $O(b^{-1/2})$ by filling their loop with a fixed number of plaquettes. Hence replacing the full transport by the old tree frame in either scaled reading costs $o(1)$ by Hölder. If $w_i$ denotes the top $n$ components of $p_i$, the consecutive differences $\sqrt\kappa(w_{i+1}-w_i)$ therefore have the common-frame gradient limit. For the closed last step use also $\sqrt\kappa\Vert U-I\Vert\to0$. Use

$$
 X_b=\sqrt\kappa(w_0-w_2),\qquad Y_b=\sqrt\kappa(w_1-w_3),\qquad
            W(X,Y)=\tfrac12(XY^\dagger-YX^\dagger).
$$

The limiting $X,Y$ have independent real and imaginary components of variance $\sigma^2=2(\mathcal G(0)-\mathcal G(e_1+e_2))$ for the elementary 12 face, where $\mathcal G$ is the inverse positive lattice Laplacian. This follows by the equal diagonal lengths and the cancellation of all four nearest-neighbor terms in the covariance of the two differences.

For $\theta=\max_{i\le3}\Vert p_i-e\Vert$, a vector $v$ initially perpendicular to $e$ moves by $O(\theta^2)$ in its top block and has final coordinate $-w_i^\dagger v+O(\theta^2)\Vert v\Vert$ at vertex $i$. Apply (1). Its top increment is
$-\tfrac12(w_i+w_{i+1})(w_{i+1}-w_i)^\dagger v+O(\theta^3)\Vert v\Vert$.
The diagonal products telescope. Inverting the closed product gives

$$
       H_0=I+\kappa^{-1}W(X_b,Y_b)+O(\theta^3).                  \tag{5}
$$

This is a lattice version of the second fundamental form correction to the quotient connection. Compare [Bott and Chern, Lemma 4.8 and (4.10)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bottchern.pdf#page=17) and [their projective example](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bottchern.pdf#page=25). Formula (3) uses the finite quadrilateral and does not rely on the small-angle expansion.

Let $\pi_n$ take the traceless top block of a skew-Hermitian matrix, or the traceless part for an $n$ by $n$ input. The scalar in (2) disappears after taking a logarithm near identity and using $\pi_n$. Equations (2), (4) and (5) imply

$$
 \begin{split}
 \sqrt b\,\log H &\ \Longrightarrow\
       \pi_n G_p+\lambda\pi_n W(X,Y)
       \qquad\text{if }\sqrt b/\kappa\to\lambda<\infty,\\
 \kappa\,\log H &\ \Longrightarrow\ \pi_n W(X,Y)
       \qquad\text{if }\sqrt b/\kappa\to\infty.
 \end{split}                                                       \tag{6}
$$

For $\lambda$ finite, a unit generator with eigenvalues $i t_j$, $\sum t_j^2=1$, has limiting characteristic function

$$
             e^{-s^2/4}\prod_{j=1}^n(1+s^2\lambda^2\sigma^4 t_j^2)^{-1}.
$$

Indeed each component of the area reading is a difference of two independent products of centered real Gaussians. The variance is $1/2+2\lambda^2\sigma^4$. At $\lambda=0$ the Gaussian law returns. For any positive finite $\lambda$ the fourth cumulant is $12\lambda^4\sigma^8\sum t_j^4$.

## 3. A distinction at five parent colors

Almost surely $iW$ has one positive and one negative eigenvalue, since

$$
       iW=\tfrac14(X-iY)(X-iY)^\dagger
             -\tfrac14(X+iY)(X+iY)^\dagger
$$

and the two columns are independent as vectors almost surely. Thus its traceless part has $r=n-2$ identical middle eigenvalues. At $n=2,3$ these impose no repetition. In fact every traceless Hermitian matrix of either size with simple spectrum can be obtained after subtracting the trace of such an indefinite rank-two matrix. For size three first subtract the middle eigenvalue. For size two take the traceless matrix itself. At $n\ge4$ repetition is a genuine constraint. The five-color parent $N=n+1=5$ is the first example.

For $r\ge2$ use only the eigenvalues $\ell_i$ of the **old** plaquette $H$ and set

$$
 D(H)=\min_{|J|=r}\sum_{i\in J}
              \left|\ell_i-\tfrac1r\sum_{j\in J}\ell_j\right|^2 .
$$

Then on the whole interval $1\ll\kappa\ll\sqrt b$,

$$
                 \boxed{\quad bD(H)\ \Longrightarrow\
                        \tfrac12\chi^2_{r^2-1}.\quad}             \tag{7}
$$

In particular for $N=5$ the squared distance between the closest eigenvalues multiplied by $b$ tends in law to $\chi^2_3$. This test resolves a gauge scale even when the ordinary scale of the projected curvature is dominated by the area of the color directions.

**Proof.** By (5), the two noncentral eigenvalues of $H_0$ are separated from identity and each other by gaps of order $1/\kappa$ times asymptotically positive random coefficients. By (3) all remaining eigenvalues are exactly one. Denote their projection by $R_b$. Its limit $R$ is the projection onto the orthogonal complement of $X,Y$. The perturbation $A-I$ has norm $O_{\rm prob}(b^{-1/2})$ and $d=o_{\rm prob}(1)$ in (4). Since $\kappa/\sqrt b\to0$, the minimizing cluster in $D$ is the perturbation of this one with probability tending to one. The first-order splitting is the restriction of $L_q^\dagger Z L_q$ to $R_b$. For instance, eliminate the other two dimensions by the eigenvalue equation at distance $O(\Vert A-I\Vert)$ from one. The inactive inverse has norm at most twice the reciprocal unperturbed separation with probability tending to one, so the induced correction is $O_{\rm prob}(\kappa/b)=o_{\rm prob}(b^{-1/2})$. Equivalently rotate the spectral cluster back to the initial space by the isometry of its graph. Its tilt is $O_{\rm prob}(\kappa/\sqrt b)$ and the unperturbed block displacement is $O_{\rm prob}(1/\kappa)$, yielding the same second-order estimate. The trace subtraction within this space removes the common scalar. Conditional on $R$, the remaining traceless compression of $G_p$ is isotropic of variance $1/2$ in $r^2-1$ orthonormal directions. This proves (7). Replacing $H_0$ directly by (5) in the splitting calculation would incorrectly require $\kappa\gg b^{1/3}$.

**Moments and exceptional angles.** For a normal unitary perturbation the first $r$ singular values in increasing order of $H_0 A-I$ are bounded by $\Vert A-I\Vert$, using the repeated subspace as a trial space. Thus $D(H)\le r\Vert A-I\Vert^2$. The potential singularity of (4) is controlled by going back to the original vertex spins. Conditional on links and all spins except that at the last distinct vertex, the spin has density proportional to $e^{h\cdot z}$ with $|h|\le8\kappa$. Its density relative to uniform probability is bounded by $C_n(1+\kappa)^{(2n+1)/2}$ by integrating in a cap of radius $(1+|h|)^{-1/2}$. The root frame is immaterial for $|e+p_3|$. For any $s<2n+1$ the inverse moment $\mathbb E\Vert e+p_3\Vert^{-s}$ is uniformly bounded. On a ball of radius $(1+\kappa)^{-a}$ at the antipode, use the density bound and choose $a$ large enough. Between this radius and distance one use the arbitrarily high moment bounds for $\sqrt\kappa\,|e-p_3|$. On the rest the integrand is at most one. Since $2n+1\ge9$, Hölder and the parent moments control a moment of $bD$ of order strictly higher than two. The first two moments in (7) converge.

## 4. Two old plaquettes recover a signed covariance

Use two neighboring plaquettes $p,q$ at a common root. Transport the measurements into that frame by old tree links if necessary. Let $R_{p,b}$ be the observed minimizing cluster projector. Define $Y_{p,b}$ as the traceless part on this subspace of $\sqrt b\,(H_p-H_p^\dagger)/(2i)$, extended by zero to the other dimensions. Ties can be resolved arbitrarily. In the range of (7) the common scalar phase tends to one, so this gives the same limiting splitting. Define the real orthogonal projection onto Hermitian traceless matrices in a subspace of rank $r$ by

$$
              \Pi_R H=RHR-\operatorname{tr}(RH)R/r .
$$

The joint limit conditional on the limiting planes is $Y_p=\Pi_{R_p}(-iG_p)$, with the planes embedded in $e^\perp$. The two planes depend on the gradient field and are independent of the ambient curls. In particular

$$
 \frac{\mathbb E\,\operatorname{tr}(Y_{p,b}Y_{q,b})}
      {\mathbb E\,\operatorname{Tr}(\Pi_{R_{p,b}}\Pi_{R_{q,b}})}
       \longrightarrow \mathcal P_{pq}.                          \tag{8}
$$

Here $\operatorname{Tr}$ is the trace on the real matrix space. For projections $R,S$ the denominator integrand is explicitly

$$
   (\operatorname{tr}RS)^2-\frac2r\operatorname{tr}(RSRS)
                      +\frac1{r^2}(\operatorname{tr}RS)^2 .
$$

Expand the projections into compression and scalar subtraction to obtain this identity. The expression is nonnegative as the squared overlap of two orthogonal projections. For two distinct adjacent elementary plaquettes sharing an edge, the four vertex differences on their diagonals are a nonsingular joint Gaussian. Indeed their difference graph has no cycles and each nonzero coefficient vector of total charge zero has positive Laplacian inverse form. The two planes can therefore be arbitrarily close with positive probability. The denominator tends to a strictly positive constant. The moment bound after (7) passes the expectation in the numerator since $\operatorname{tr}(Y_{p,b}^2)\le bD(H_p)$. This proves (8) even if $R_p$ and $R_q$ have trivial intersection. A literal common non-Abelian subspace exists generically when $n-4\ge2$.

### Bounded hopping, including zero

Here use only pairs of faces based at the same vertex. The old tree frames can differ substantially from the full frames. We first explain the ambient input when $0\le\kappa\le C$. Leave the spins unfixed and transport a fixed list of them and the full curvatures by full link paths to a common root. In any subsequential limit the ambient Gaussian curvatures are independent of this list of spins.

Indeed apply the [small hopping pressure comparison](wall-force.md#pressure-comparison) at $\lambda b$ for $\lambda\in[1/2,2]$, with $\kappa$ held fixed. The same tree and flat-spin argument costs $O(\kappa b^{-1/3})$ per site even at bounded hopping. The flat-spin pressure cancels from the difference. Thus convex secants and [the pure pressure calculation](joint-curvature.md#2-a-trace-identity-excludes-missing-fluctuations) give $2b\,\mathbb E S/\mathcal V\to3(N^2-1)$, with $\mathcal V$ the number of sites. The replication argument there gives the same parent exponential moments. In [the common-frame integration by parts](joint-curvature.md#3-integration-by-parts-in-a-common-frame) use just the link variation and curvature tests, multiplied by a smooth function $f$ of the transported spins. The spin weight derivative is $O(\kappa/\sqrt b)$ per unit variation and the extra derivative of $f$ costs $O_f(1/\sqrt b)$ on fixed paths. The trace argument with just the curl projection thus applies, first at fixed polynomial radius and then sending that radius to infinity. In the characteristic function equation the initial value is now $\mathbb E f$, giving the asserted independence. Conditional on the links the spin law on a fixed list of vertices has density bounded above relative to uniform product measure by a constant depending only on the list and the hopping bound. This remains true in the transported frame and passes to weak limits. A final rotation taking the root spin to $e$ preserves independence by isotropy of the ambient Gaussian. Choices of fixed paths to a given vertex change the transported spin by $O_{\rm prob}(b^{-1/2})$.

For absolutely continuous spin data, rank two in (3) is attained and the other two eigenvalues are distinct almost surely. The exceptional sets are zeros of analytic minors and the discriminant of the two noncentral eigenvalues. Nontriviality follows by the small-angle test (5), and the domain excluding antipodal incidences is connected since they have codimension at least two. The repeated subspace is the orthogonal complement in $e^\perp$ of
$\operatorname{span}(p_0+p_1,p_1+p_2,p_2+p_3,p_3+p_0)\cap e^\perp$.
The same reasoning for two neighboring faces gives a common dimension $\max(n-4,0)$ almost surely, using four independent small-angle diagonals as a witness.

Take the cluster's mean phase out of the measured $H_p$ before taking its skew part in the definition of $Y_{p,b}$. The scalar phase no longer tends to one. Now (4) yields, conditional on the limiting geometry, the traceless compression of $L_q^\dagger(-iG_p)L_q$. For a traceless Hermitian test $K$ on the repeated subspace and $u=R_pd$, the variance of its pairing is

$$
 \tfrac12\big[\operatorname{tr}K^2+2\Vert Ku\Vert^2
                         +(1-1/N)(u^\dagger K u)^2\big].
$$

To see this take the squared norm of the traceless part of $L_q K L_q^\dagger$ using $L_q^\dagger L_q=I+dd^\dagger$. Thus a nondegenerate Gaussian fluctuation persists, possibly with an anisotropic covariance depending on the spins. Its squared norm dominates the law in (7) by diagonalizing its conditional covariance. It need not equal that law.

For $n\ge6$ choose two neighboring plaquettes with the same final directed edge arriving at the common root. In the flat limit their $p_3$ is the same since $p_3=U U_3^{-1}e$. Both therefore have the same $L_q$. Let $R_b$ project onto the intersection of their empirical cluster spaces, of almost sure limiting dimension $n-4$. On exceptional data of incorrect dimension set the measurement to zero. After projecting the two measured splittings again to the traceless part on $R_b$, call them $Z_{p,b}$ and $Z_{q,b}$. Their common conditional covariance distortion cancels in

$$
         \frac{\mathbb E\operatorname{tr}(Z_{p,b}Z_{q,b})}
              {\mathbb E\operatorname{tr}(Z_{p,b}^2)}
            \longrightarrow \frac{\mathcal P_{pq}}{\mathcal P_{pp}}.
$$

This holds along any such subsequential spin limit. Inversion of one face changes the signed orientation convention in $\mathcal P_{pq}$ and has to be tracked when choosing the last edge.

## 5. Using several faces at every color number

Here is a complementary test when $n=2$ or $3$, where one face has no protected multiplicity. There is a local gauge-invariant function of the old links alone which vanishes on the projection of every regular flat parent. Its fluctuations stay of order $b^{-1/2}$ even at bounded or vanishing hopping. The proof uses the Wilson conditional measure itself and local curvature tightness. A Gaussian approximation for a propagating particle is unnecessary.

In a finite connected contractible cubical patch with $v$ vertices and $e_0$ directed positive bonds, put $H$ links equal to identity on a spanning tree by the remaining $SU(n)$ gauges. Let $l=e_0-v+1$ denote the number of chords and $D=(n^2-1)l$. The observed chord tuple $Y\in SU(n)^l$ is defined up to simultaneous conjugation at the root.

On each tree edge the full matrix now equals the section $s(z)$. For a flat parent every chord equals the product of those full matrices on its tree path. Take the smaller link of that product using (2) of [the bond calculation](sphere-force.md#2-a-section-adapted-to-two-colors). Let $\mathcal S$ be the closure of the resulting tuples over all regular choices of the tree sphere variables. The set is compact and stable under simultaneous conjugation, so

$$
       \mathcal D(Y)=\operatorname{dist}(Y,\mathcal S)
$$

in the product Frobenius metric is an old-link gauge invariant. It depends only on the chosen finite patch and color number. A sufficient condition for the following result is

$$
           \boxed{\quad (n^2-1)(e_0-v+1)>(2n+1)(v-1).\quad}       \tag{9}
$$

For instance on the spatial $9^3$ open cube at $n=2$ the two dimensions are $3648$ and $3640$. On a four-dimensional open $3^4$ cube they are $408$ and $400$. Larger $n$ obey the same strict inequality on those patches since $(n^2-1)/(2n+1)$ is increasing. The first example fits in one time slice.

**Test.** We need tightness of $\sqrt b\,\Vert U_p-I\Vert$ on every parent plaquette of this fixed patch, and for growing $\kappa$ we need the covariant spin differences to tend to zero in probability. Both follow on the joint trajectory with $0\le\kappa\le Cb$ by the [uniform first moment estimate](wall-force.md#2-a-comparison-on-one-factor-of-two-interval). In the actual Wilson and sphere law the following limits then hold:

$$
 \begin{split}
 \lim_{M\to\infty}\limsup_{b\to\infty}
        \Pr\{\sqrt b\,\mathcal D(Y)>M\}&=0,\\
 \lim_{\delta\downarrow0}\limsup_{b\to\infty}
        \Pr\{\sqrt b\,\mathcal D(Y)<\delta\}&=0 .
 \end{split}                                                       \tag{10}
$$

The second estimate uses the conditional Gibbs density on the old chord matrices. The assertion allows fixed arbitrary hopping and the pure parent with independent frames.

**A polynomial vanishing on the flat data.** Map each chord matrix to the traceless skew part in orthonormal coordinates. This map to $\mathbb R^D$ has an open image near zero by its derivative at identity. On flat data its components are algebraic functions of $m=(2n+1)(v-1)$ real parameters in rational sphere charts. The phase factor in the section is a root of order $n$ of a rational function. Composing finitely many sections and taking conjugates preserves algebraicity. Thus if $D>m$ a nonzero polynomial in the $D$ outputs vanishes identically on the flat data.

For detail, near a regular choice of the parameters the finitely many algebraic roots generate a finite extension of the rational function field in $m$ variables. In a finite basis the matrices multiplying by the $D$ outputs have rational entries. Clearing a common denominator to power $j$, the monomials of degree at most $j$ lie in a space of dimension $O(j^m)$ over the reals, since the numerators have degrees $O(j)$. There are order $j^D$ monomials. This gives a polynomial relation. One can take the product of relations over all finitely many root choices and charts, using the algebraic branches at generic points. The resulting identity holds at all regular inputs by continuity. Equivalently, on the tree with the section fixed, the regular domain excludes a finite union of proper antipodal constraints. For a chord they require a tree path product to send $e$ to $-e$. Holding other tree variables fixed and varying the last oriented tree edge varies its action on $e$ by a sphere diffeomorphism off the antipode, with the reverse section given by inversion. These constraints have codimension at least two. The regular domain is connected, so an analytic relation obtained near the identity already extends there.

Composing this polynomial with the chord coordinate maps gives a real analytic function $P$ on the connected compact manifold $SU(n)^l$, vanishing on $\mathcal S$ and nonzero somewhere by the open-image property.

**Upper scale.** Keep the actual tree variables fixed and use their flat chord prediction $Y_0$. Every full chord differs from the corresponding tree path by $O_{\rm prob}(b^{-1/2})$. The loop has a fixed filling and the matrix chord distance of a product is bounded by the sum of the chord distances of its factors. Projection to an old chord is smooth away from $Ue=-e$. For growing hopping the tree prediction is close to identity in the tree frame. At bounded hopping the probability of a small antipodal cap tends to zero uniformly with its radius by the fixed-site conditional spin density bound. Here the quantity in the cap is the covariant spin transport along the tree path joining two distinct vertices. The same disintegration also shows the tree prediction is regular almost surely. Therefore $\Vert Y-Y_0\Vert=O_{\rm prob}(b^{-1/2})$ and $Y_0\in\mathcal S$, proving the first limit in (10).

**Lower scale.** Condition on every variable except the old chord matrices. The initial measure on them is product Haar and the hopping term is constant. The change to tree frames uses only old tree links, so it leaves this conditional Haar reference intact. The conditional log density has Hessian bounded in norm by $C b$, since each link meets finitely many plaquettes. Within distance $b^{-1/2}$ of a maximum its drop is bounded by a constant. Consequently the normalized conditional density is at most $C b^{D/2}$.

For any fixed $M$, any center $Y_0$ and small $\epsilon>0$ the Haar measure of the portion of a ball of radius $M\epsilon$ within distance $\delta\epsilon$ of $\mathcal S$ is bounded by $\epsilon^D o_{\delta\downarrow0}(1)$ in the upper limit as $\epsilon\to0$, uniformly in the center. Here is a proof to include singular parts of $\mathcal S$. In translated exponential charts at each center, some Taylor coefficient of $P$ is nonzero, since it is analytic and nonzero somewhere. By compactness, the largest absolute coefficient through order $m_0$ is bounded below by a uniform $c>0$ for some finite $m_0$. Evaluate at $\epsilon x$ for $|x|\le C(M+1)$ and divide by the largest coefficient through that order after rescaling. This divides by at least $c\epsilon^{m_0}$. On any sequence extract a uniformly convergent subsequence with a nonzero polynomial limit, since the Taylor remainder after division is $O(\epsilon)$ and a normalized coefficient has absolute value one. Points in a shrinking rescaled tube must approach zeros of the limit polynomial. Its zero set has Lebesgue measure zero by induction on dimension and the one-variable root bound. The chart Jacobians are bounded. This proves the claimed uniform small-volume estimate by contradiction along sequences.

Now take $\epsilon=b^{-1/2}$ and use the conditional density bound inside this ball about the tree prediction. Its center is measurable in the conditioning. Outside the ball use the upper scale already proved. Let $\delta$ decrease and then $M$ increase. This proves (10).

The test is nonlinear in several local holonomies. It remains insensitive to every exactly flat parent even with independently varying color directions. A typical projected single plaquette need not have this property. Neither conclusion determines the fraction of a long-time stress reading retained by the test.

## 6. A Gaussian calibration on a multi-face patch

There is a more explicit normalization of a related patch reading when $b^{1/3}\ll\kappa\ll\sqrt b$. Use the same old tree frame. For every chord take its tree path with signed complex off-block components $w_i$ on its successive edges, scaled by $\sqrt\kappa$. Let $w$ collect the scaled components from the positive tree edges. The following quadratic map to $\mathfrak{su}(n)^l$ uses the corresponding signs on each path:

$$
     \Psi_c(w)=-\tfrac12\pi_n\sum_{i<j}
                        (w_iw_j^\dagger-w_jw_i^\dagger).
$$

Indeed the logarithm of a single section has zero traceless top block through degree two, by the explicit section formula. For a product of sections the commutators of their off-block first derivatives supply $\Psi_c$. The old logarithm of the exact tree-path projection has this same quadratic term, since its old tangent starts at order two. A reversed section negates the first derivative. The phase tangent commutes with the old algebra and contributes no traceless top block at this order.

Set $\epsilon=\kappa/\sqrt b$ and write $Y_b$ for the list of $\kappa\log h_c$ on the actual chords. Then

$$
           Y_b=\Psi(w_b)+\epsilon Z_b+o_{\rm prob}(\epsilon).
$$

The tree remainder is $O_{\rm prob}(\kappa^{-1/2})=o_{\rm prob}(\epsilon)$. The differential of the chord projection at identity takes the traceless top block. The variables $Z_b$ therefore converge jointly with $w_b$ to the old components of the parent curvatures summed over the oriented fillings of the fundamental cycles. The limit $Z$ is Gaussian independent of $w$, with covariance $\Sigma$ fixed by $\mathcal P$ and the fillings. This covariance is positive definite. A nontrivial linear combination of the fundamental cycles has a nonzero boundary current for its filling, since each cycle uses its own chord. Its filling therefore has nonzero projection onto curls. The tree gradient limit $w$ is nondegenerate as well, because a tree has no compact cycles.

Here it suffices to have $D>2n(v-1)$, a weaker condition than (9) since the leading term depends only on the complex transverse variables. Put $B_b=\Sigma^{-1/2}Y_b$ and $\Phi=\Sigma^{-1/2}\Psi$. Let $P$ be the column of a basis of all polynomials of the least positive degree bound for which a nonzero polynomial vanishes identically on $\Phi$. Existence follows by the same monomial count with the polynomial inputs. This is a finite linear algebra prescription. Take the basis orthonormal for the standard Gaussian inner product in the output variables. Root conjugations preserve the ideal and that inner product.

Write $J$ for the Jacobian of $P$ and let $q$ be the maximum of $\operatorname{rank}J(\Phi(w))$. One has $q\ge1$ because at least one partial derivative of a nonzero polynomial of minimal degree is nonzero, and such a lower-degree derivative cannot also vanish identically on the image. Some $q$-minor is a nonzero polynomial in $w$, so the rank equals $q$ almost surely. For the positive matrix $M_b=J(B_b)J(B_b)^t$, let $M_b^{[q]}$ invert only its $q$ largest eigenvalues and set the rest to zero. Set the statistic to zero if the cutoff has a tie or a retained eigenvalue is zero. Then

$$
     \epsilon^{-2} P(B_b)^t M_b^{[q]}P(B_b)
                     \ \Longrightarrow\ \chi^2_q .               \tag{11}
$$

Taylor expansion gives $\epsilon^{-1}P(B_b)\Rightarrow J(\Phi(w))\Sigma^{-1/2}Z$ jointly with the Jacobian. At the limiting matrix the $q$ positive eigenvalues are separated from zero. The expression is therefore the squared norm of the projection of a standard Gaussian onto a conditionally fixed $q$-dimensional space. This proves (11). All ingredients transform orthogonally under root conjugation, including the relation basis, so the scalar is a function of old links alone.

The smaller interval here comes from truncating the tree map after degree two. Formula (7) for a single face evades that loss by using an exact geometric identity. The all-angle patch estimate (10) retains the fluctuation scale outside the interval but gives no universal limiting distribution.
