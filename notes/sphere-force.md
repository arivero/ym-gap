# The first interaction when five color directions are released

**Research note · OpenAI Codex · 31 December 2026** · [PDF](sphere-force.pdf) · [Physical comparison](sphere-windows.md) · [Rank test](rank-spectrum.md)

Assume the ordinary physical $SU(2)$ theory has a gap. Can one bound what happens to its gluonic readings on releasing the extra color? The first useful distinction is between a passive frame and a frame allowed to interact. A passive [Craig-type averaging rotor](hopf-gluons.md) isolates the old gluonic readings but cannot modify the singlet Hamiltonian. Here we give the same unit vector a gauge-covariant interaction and integrate the transverse variables in the actual fundamental Wilson action.

For $SU(2)\subset SU(3)$ the complete linear transverse force is zero on **every** lower-rank background. This includes the direction of the Hopf phase. The first term left after adjusting the plaquette coefficient is a positive quadratic expression in the old plaquette defects in the **log weight**. We calculate its two coefficients and give a convergent expansion at fixed small ratio of the gauge coefficient to the alignment strength. For $SU(n)\subset SU(n+1)$ with $n\ge3$ an additional, generally nonzero phase force appears. We calculate its effect as well.

The [companion estimate](sphere-windows.md) bounds the accumulated change of normalized time Grams on two portions of this path, one adjoining each pure Wilson theory. The whole interpolation is not controlled.

## 1. A positive interpolation on the sphere

Write $N=n+1$, $H=SU(n)$ and $\widehat h=\operatorname{diag}(h,1)$. Use a four-dimensional periodic lattice with $V$ sites and sides at least eight. At the two ends retain the respective calibrated values $b_n,b_N$ of $b=\beta/k$ for rank $k$. With probability Haar on $SU(N)$ take

$$
 \exp\left[b\sum_p\Re\operatorname{tr} U_p\right]
              \prod_e l_\kappa(U_e),\qquad
 l_\kappa(U)=\frac{\exp(\kappa\Re U_{NN})}{Z_\kappa},
 \quad Z_\kappa=\int\exp(\kappa\Re U_{NN})\,dU .                 \tag{1}
$$

Before fixing the frame, replace $U_{NN}$ by $z_x^\dagger U_e z_y$ and integrate independent unit vectors in $\mathbb C^N$. One transitive orbit per site permits unitary gauge, leaving $H$ transformations. The temporal link interaction is a positive kernel. The power series of $\exp(\kappa\Re U_{NN})$ is a positive sum of diagonal matrix coefficients in tensor powers of the fundamental and its conjugate. Its group Fourier blocks are positive. As in [the gauge interval §2](wilson/gauge-interval.md#2-a-positive-interpolation-with-the-two-required-endpoints), the resulting site average commutes with the central electric convolution, and the spatial half weights preserve transfer positivity. The same coefficient is used on all four directions.

For $N=3$ this is the fixed-length fundamental Higgs interpolation of [Greensite and Yau, (17)](https://arxiv.org/pdf/2310.01354#page=4), up to conventions. It uses the $S^5$ factor in [Craig §§S16D–S17A](https://arxiv.org/pdf/2612.33953v1#page=222) as the orbit. A constant radius can be absorbed in $\kappa$. Here the kernel and absence of mirror fields are choices. Craig's flat-link averaging formula does not establish a bound for (1). Complete-frame Higgs analyticity arguments need care with a residual non-Abelian stabilizer, as emphasized by [Maas and Törek](https://arxiv.org/pdf/1804.04453#page=7).

At $\kappa=0$ the law of (1) is precisely the pure $SU(N)$ Wilson law. At $\kappa=\infty$ the last column freezes to $e_N$ and the remaining link is Haar on $H$ before inserting the plaquette weight. Its plaquette trace differs from the old fundamental trace by one. The independent $U(1)$ spectator may be kept on a separate product throughout the initial step since [the projected return (3)](hopf-gluons.md#2-a-photon-independent-observable) is insensitive to it. In (1) it is the embedded phase that is released along with the projective coordinates. Starting with an interacting $U(n)$ single-trace action and declaring its phase a spectator would change the seed.

Only the endpoints are pure gauge theories. In the interior the integrated spin partition factor depends on $U$. Dividing it away would make the Wilson marginal constant by definition, giving no dynamics for the rank step.

## 2. A section adapted to two colors

For a single bond set $z=(w,a)$, $w\in\mathbb C^n$, $|w|^2+|a|^2=1$. The last entry $a$ in this note is a complex coordinate, not the mesh. Except at $a=-1$, let $\theta=\arg(1+a)$, $r=e^{2i\theta}$, and define

$$
 s(z)=\begin{pmatrix}
 I-ww^\dagger/(1+\bar a)&w\\
 -r w^\dagger&a
 \end{pmatrix}\operatorname{diag}(e^{-2i\theta/n} I_n,1),
              \qquad U=s(z)\widehat h.                          \tag{2}
$$

On the plane spanned by $w$ and the last basis vector, the first matrix has entries $r\bar a,|w|,-r|w|,a$ in row order and determinant $r$. It is identity on the other directions. This proves unitarity, determinant one for the product and $s(z)e_N=z$. The section is equivariant under $H$ conjugation. Independent probability Haar and the one-link weight become independent $dh$ and

$$
                  d\nu_\kappa(z)=Z_\kappa^{-1}e^{\kappa\Re a}dz
$$

with normalized sphere measure. All references to fixed $h$ below use this section, including on backwards bonds by inversion of the **whole** positive bond.

Write $A$ for the top block of $s(z)$. At $n=2$ one has the exact identity

$$
         \boxed{\quad\Re\operatorname{tr}(A h)
                   =\tfrac12|1+a|\operatorname{tr}h ,
                      \qquad h\in SU(2).\quad}                  \tag{3}
$$

Diagonalize $A$ on the complement of $w$ and along $w$. Its entries there are $e^{-i\theta}$ and $\bar a e^{i\theta}$. In any such basis the two diagonal entries of $h$ are complex conjugates. The combination multiplying the first entry in the real trace is $(1+a)e^{-i\theta}=|1+a|$. Equation (3) means that on changing one link out of the subgroup, its real action in *any* old staple changes by a scalar attenuation and a constant. Off the subgroup on adjacent links one must keep the cross terms.

For all $n$, at the north pole use $t=\Im a$, $\xi=(w,t)$ and

$$
 s(z)=I+X(\xi)+O(|\xi|^2),\qquad
 X=\begin{pmatrix}-it I_n/n&w\\-w^\dagger&it\end{pmatrix}.
$$

In a plaquette the off-diagonal first variation has zero trace. The phase variation is $t\Im\operatorname{tr}h_p/n$ with the incidence sign of the edge. For $n=2$ it vanishes too. This is a configuration-wise cancellation, stronger than the zero expectation from a symmetric increment. For $n\ge3$ choose a block with phases $(u,u,-2u,0,\ldots,0)$ and $2\sin u-\sin(2u)\ne0$ to see the difference.

## 3. Uniform control of the transverse integral

Define $S_p=n-\Re\operatorname{tr}h_p$, $S=\sum_p S_p$ and

$$
 D_p(z,h)=\Re\operatorname{tr}U_p-1-\Re\operatorname{tr}h_p,\qquad
 \Phi(b,\kappa;h)=\log\mathbb E_{\nu_\kappa}\exp\left(b\sum_p D_p\right).
$$

The exact log marginal of the $H$ links up to a constant is $-b S+\Phi$. The expectation is over independent **bond** sphere variables from (2) before the plaquette tilt. This is an integration formula for the interacting law. At $n=2$ the Taylor calculation and compactness imply

$$
       |D_p|\le C\sum_{e\in p}(1-\Re a_e)                         \tag{4}
$$

uniformly in $h$. In a fixed chart this is Taylor's theorem at the joint north pole. Outside that chart the right side is bounded below and both traces are bounded. For general $n$ the same assertion holds with square roots on the right, and after subtracting the linear term it holds as written.

Let $B_e=\kappa(1-\Re a_e)$. For $\kappa\ge1$ a fixed small exponential moment of $B_e$ is bounded uniformly. Indeed $\Re a$ has density proportional to $(1-x^2)^{n-1/2}$ before the tilt, by slicing $S^{2n+1}$. Integrating at $x=1$ gives $Z_\kappa\asymp e^\kappa\kappa^{-(2n+1)/2}$ and the exponential moment follows by taking a ratio.

**Connected expansion.** There is $r_0>0$ independent of the volume, $\kappa\ge1$ and the lower links, such that at $n=2$, $r_b=b/\kappa$ with $|r_b|<r_0$,

$$
 \Phi=b\sum_p\mathbb E D_p+
        \frac{b^2}{2}\sum_{p,q}\operatorname{Cov}(D_p,D_q)
               +O(V|r_b|^3).                                     \tag{5}
$$

The logarithm has an analytic expansion with coefficients per site bounded geometrically. Contributions extending over $l$ face-adjacency steps require at least $l$ powers, with an inessential one-step adjustment in the definition of diameter. For fixed $n\ge3$ replace $r_b$ by $b/\sqrt\kappa$ in this conclusion.

Here are details of the uniformity. Expand in $f_p=e^{bD_p}-1$. Join faces that share a bond. This graph has degree at most 20. For any set of $j$ distinct faces,

$$
              \left|\mathbb E\prod f_p\right|\le (C|r_b|)^j .
$$

Indeed color the graph greedily in 21 colors. Within each color the factors are independent. Hölder across colors and $|e^u-1|\le |u|e^{|u|}$ reduce the estimate to a single $L^{21}$ bound from (4). In the general case use the exponential moment for $\sqrt{B_e}$. Disconnected sets factor. The partition function on any face subset is therefore the sum over compatible connected sets, where adjacency or overlap is forbidden. To verify the log bound, delete a chosen face from that subset. The ratio to the partition function with that face deleted is one plus the sum of activities of connected sets through the face times ratios deleting also their closed neighborhoods. If earlier one-face ratios are within $1/2$ of one, each additional deletion costs at most two. The closed neighborhood has size at most $21j$. The number of sets of size $j$ through the root is at most $21^{2j}$ by a doubled tree walk. A geometric sum closes the induction for small fixed $|r_b|$, also at complex $b$. Summing the one-face logarithms bounds $|\Phi|\le C V$ on a common disk. Cauchy gives (5). In the multivariate power series a coefficient on disconnected support vanishes by factorization. This is the elementary small-activity argument related to [Kotecký and Preiss](https://www.math.ucla.edu/~biskup/290k.1.24w/PDFs/Kotecky-Preiss.pdf).

We use first derivatives on shrinking windows below. The same estimates hold in a fixed small sector of complex $\kappa$ about the positive ray, at large modulus. For one bond the absolute variation of the normalized complex law is $Z_{\Re\kappa}/|Z_\kappa|=O(1)$ by endpoint Laplace expansion. Only bonds of the selected faces enter each moment, at most $4j$. Thus the extra factor is geometric in $j$, not in $V$. Cauchy on disks of radius proportional to $\kappa$ controls logarithmic $\kappa$ derivatives of the remainders. The Laplace expansions used below are uniform there by rescaling the real local coordinates by $\sqrt{|\kappa|}$ and integrating a Gaussian with positive real quadratic part.

## 4. The first two interaction coefficients for the sphere of dimension five

Rotational and conjugation symmetry give $\mathbb E s=\operatorname{diag}(\alpha_\kappa I_n,\gamma_\kappa)$ with both entries real. At $n=2$, (3) gives $\alpha_\kappa=\mathbb E |1+a|/2$. Exactly,

$$
 \sum_p(\mathbb E D_p(h)-\mathbb E D_p(I))
                     =(1-\alpha_\kappa^4) S .                    \tag{6}
$$

At general $n$ use $\alpha_\kappa=\mathbb E\Re\operatorname{tr} A/n$. Under the tilt, $\sqrt\kappa\,\xi$ tends in every fixed moment to the standard real Gaussian in $2n+1$ coordinates. For the degree-two term in (2), $\Re\operatorname{tr} A=n-|w|^2/2-t^2/(2n)+O(|\xi|^3)$. Odd terms vanish under simultaneous sign reversal in the chart. Thus

$$
             \alpha_\kappa=1-(1+1/(2n^2))/\kappa+O(\kappa^{-2}).
$$

For the second cumulant now take $n=2$, and write $u_p=\operatorname{tr}h_p/2=1-S_p/2$. At leading order $\kappa D_p$ is a real quadratic form $Q_p$ in four independent five-component normal vectors, one per edge. Transport each to the base by the preceding $H$ factors and include its orientation sign. For the reversed bond the first-order variable is conjugated and negated. This is an orthogonal change on the four real components of $w$, and a sign on $t$. Write $w_i,t_i$ for the resulting unit-variance coordinates. The one-edge terms in $Q_p$ are

$$
        -\tfrac12\big[(1+u_p)|w_i|^2+(1+u_p/2)t_i^2\big] .
$$

This follows by expanding (3) and $\Re a$ with only that edge changed. For two distinct positions $i<j$, multiplying $X_i X_j$ into the remaining background gives the cross term

$$
          -\Re[w_j^\dagger(h_p+I)w_i]-(1+u_p/2)t_i t_j .
$$

The one-edge variance and the two-edge variance are respectively

$$
       v(u)=2(1+u)^2+\tfrac12(1+u/2)^2,\qquad
       w(u)=8(1+u)+(1+u/2)^2 .
$$

Here $\operatorname{Var}|w_i|^2=8$, $\operatorname{Var}t_i^2=2$, and the real squared Frobenius norm of $h_p+I$ is $2\operatorname{tr}[(h_p+I)^\dagger(h_p+I)]=8(1+u_p)$. Distinct terms have zero covariance by independence and parity. A neighboring plaquette shares just one bond. Its covariance retains only the two radial squares on this bond, invariant under either transport. Hence

$$
 \begin{split}
 \operatorname{Var} Q_p&=4v(u_p)+6w(u_p)=64+72u_p+10u_p^2,\\
 \operatorname{Cov}(Q_p,Q_q)
   &=2(1+u_p)(1+u_q)
                      +\tfrac12(1+u_p/2)(1+u_q/2)\quad(p\sim q).
 \end{split}                                                     \tag{7}
$$

The replacement of the scaled covariance by (7) costs $O(\kappa^{-1})$ per overlapping pair. In local coordinates $x=\sqrt\kappa\,\xi$ the Jacobian and the exponent after extracting the Gaussian have no term of order $\kappa^{-1/2}$. The cubic correction to $\kappa D_p$ at that order is odd and integrates to zero against any leading quadratic. Taylor remainders are bounded by Gaussian polynomial moments in a fixed small chart, and its exterior costs an exponential. In particular no pointwise small-curvature assumption on $h$ was used.

Write the log marginal relative to $h=I$ as $\mathcal L(h)$. From (5)–(7), with each adjacent unordered pair counted once,

$$
 \begin{split}
 \mathcal L(h)&=-b_{\rm eff} S+r_b^2\,P_2(h)
                         +O(V r_b^2(\kappa^{-1}+|r_b|)),\\
 b_{\rm eff}&=b\alpha_\kappa^4+\tfrac{267}{4}r_b^2,\\
 P_2(h)&=\tfrac54\sum_p S_p^2+
                \tfrac{17}{32}\sum_{p\sim q}S_p S_q .
 \end{split}                                                     \tag{8}
$$

For an arithmetic check the diagonal half variance contributes $-23 S_p+5S_p^2/4$ after constant subtraction. The shared bond contributes $-35(S_p+S_q)/16+17 S_p S_q/32$. There are $4(6-1)=20$ neighbors of each face. This gives $23+20(35/16)=267/4$. At $h=I$ the quadratic form on a face is minus the squared curl on each of four coordinates and $-3/4$ times the squared curl on the fifth. Each curl has variance four. The variance of the form is $4\cdot32+18=146$, agreeing with (7).

### Uniformity at a fixed ratio and a check on the whole determinant

The error in (8) can also be used locally. For any fixed derivative order $j$ and specified nonempty set of differentiated bonds of diameter $l$ in lattice units, the $V$ in the error bound can be replaced by $C_j e^{-c l}$. Distances here and below are on the torus. To see this, assign each connected coefficient of the logarithm to the first face of its support in a fixed ordering. The one-face deletion proof bounds each such root series geometrically in degree by Cauchy. A degree $k$ coefficient only uses bonds within $O(k)$ of the root. The same proof allows any of the specified $j$ links to be multiplied by bounded small complex exponentials in the defining matrices and uses inverse matrices on reversed bonds. Extend the real trace by half the sum of the trace and the trace of the inverse. The two-color cancellation persists since $\operatorname{tr}h=\operatorname{tr} h^{-1}$ for every determinant-one two-by-two matrix, and the single-link identity (3) extends in the $h$ argument. The local estimates are uniform on a fixed complex neighborhood for each $j$. Cauchy in the link variations gives the derivative bounds. Only $O((k+1)^4)$ roots can contribute to a derivative at a prescribed bond. Absorb that polynomial in the geometric series and reduce the fixed radius if necessary. The mean and covariance corrections have finite range. This proof also applies in the other ranks with their respective expansion parameter.

There is an all-orders check on (5) at fixed sufficiently small $r_b$. Let $B(h)$ be the real symmetric matrix defined by $\sum Q_p=-X^t B(h) X/2$ on the joint vector of all independent standard Gaussian bond components. Bounded incidence and (4) give $\Vert B(h)\Vert\le C$ uniformly. For $b,\kappa\to\infty$ at fixed $r_b$ in a small disk,

$$
  \frac1V\left|\Phi(b,\kappa;h)
             +\tfrac12\log\det(I+r_b B(h))\right|\longrightarrow0
                                                                    \tag{9}
$$

uniformly over volumes and lower links. At each fixed power of $r_b$ the connected support has bounded size and the tilted moment expansion above gives convergence uniformly on that support. The remaining geometric tail is uniform both for (5) and for the Gaussian log determinant. The latter follows by diagonalizing $B$ and integrating each real Gaussian. This argument also gives convergence of fixed local derivatives without dividing by the volume. It is an effective interaction with the original lower links. A small error **per volume** does not imply equality of normalized measures. In particular at fixed $r_b$ it would be incorrect to discard the determinant.

## 5. What changes if the starting rank is larger?

For general $n$ write $\epsilon_{pe}$ for the incidence of a directed edge in an oriented face. The coefficient of the real coordinate $t_e$ in the linear transverse variation of the plaquette sum is

$$
             J_e(h)=\frac1n\sum_{p\ni e}
                   \epsilon_{pe}\Im\operatorname{tr} h_p .
$$

This does not depend on the face orientation convention. It is an abelian lattice divergence of face values. Its sum against an exact link gradient vanishes, but its square on independent bond variables need not vanish. The last-column tilt is isotropic in the tangent directions. Its phase variance is $1/\kappa+O(\kappa^{-2})$. The leading cross term between the linear and quadratic Taylor data integrates to zero by parity. Consequently for $n\ge3$ and $t_b=b/\sqrt\kappa$ small,

$$
 \mathcal L(h)=-b\alpha_\kappa^4 S+
     \frac{b^2}{2\kappa}\sum_e J_e(h)^2
            +O_n\big(V t_b^2(\kappa^{-1}+|t_b|)\big).             \tag{10}
$$

The same local derivative conclusion holds as after (8). This formula retains the phase that would be lost by projecting to the base alone. At a smooth small plaquette $\Im\operatorname{tr} h_p$ starts at cubic order, since the logarithm is traceless. For all $h_p$ one has $|\Im\operatorname{tr}h_p|\le C_n S_p^{3/2}$ by the local Taylor series and compactness away from the identity. Thus the new term is sixth order in curvature. This is a different issue from the presence of a linear term in the **released phase** at a fixed background.

The loss of a uniform expansion in $b/\kappa$ starting at $n=3$ can be tested already on one bond. Freeze all other links to the old subgroup with a nonzero phase force at the bond, for instance the single nontrivial diagonal link of §2 with the six detours trivial. The angular log integrand relative to the north pole along its phase has slope $bJ_e$ and second derivative bounded in modulus by $C_n(b+\kappa)$ in a fixed neighborhood. A small displacement of sign $J_e$ and magnitude $c_n b|J_e|/(b+\kappa)$ therefore improves it by at least $c'_n b^2 J_e^2/(b+\kappa)$. For $\kappa$ a fixed large multiple of $b$, a ball of radius $1/(b+\kappa)$ about that displaced point still has the same improvement up to a bounded cost. Its volume costs only $O_n(\log(b+\kappa))$ in the logarithm. The angular integral is then exponentially enhanced in $b$ on this background. This refutes a uniform order-one bound there. Typical weak Wilson backgrounds are addressed separately in [the physical comparison](sphere-windows.md).

For $n=2$ there is no such term. Geometrically it is the reality of the two-color fundamental character that improves this rank step. Dimension counts alone do not pick a minimum viable rank. In particular the growing fraction of old generators does not alone overcome the new phase force at larger rank.

## 6. The other end of the same path

Let the frame hop $\kappa$ be small. For a gauge-invariant measurement of $U$, integrate the site vectors in the original gauge variables. The multiplier of the pure Wilson weight is

$$
 A_\kappa(U)=\int\prod_{e=(x,y)}
          \frac{\exp(\kappa\Re z_x^\dagger U_e z_y)}{Z_\kappa}
                  \prod_x dz_x .
$$

This is a fixed-background integral, with no assumption that the Wilson coupling is small. Put $m_\kappa=Z_\kappa'/Z_\kappa=\kappa/(2N)+O(\kappa^3)$ and $S_C=N-\Re\operatorname{tr} U_C$. Count each unoriented simple cycle once. For $N\ge3$,

$$
 \log A_\kappa(U)-\log A_\kappa(I)
    =-2m_\kappa^4\sum_p S_p-2m_\kappa^6\sum_{|C|=6}S_C
                       +O_N(V\kappa^8).                          \tag{11}
$$

In this formula $S_p$ is now at rank $N$. The remainder has the local derivative bounds of §4 with $C_{N,j}|\kappa|^8 e^{-c l}$. Take even periodic sides larger than six.

**Check.** The bond Taylor series starts at degree one after subtracting one. The normalized kernel integrates to one at either end. A degree-one vertex of an active bond graph therefore kills the graph. The log expansion from §3 works now with sites and bonds, since each factor is uniformly $O(\kappa)$, also for complex links in a bounded analytic neighborhood using the dual action for the conjugate term. The graph is bipartite, and reversing all vectors on one sublattice proves evenness in $\kappa$. Below degree eight only single connected graphs contribute to the logarithm. Through six bonds the simple cycles exhaust connected graphs of minimum degree two. Two squares meeting in one vertex use eight bonds. A six-bond graph with five vertices and minimum degree two would require the complete bipartite graph with parts two and three, impossible since two distinct lattice sites have at most two common neighbors. A graph with fewer than five vertices cannot have six bonds here.

For a simple cycle, integrate successive site frames by Schur orthogonality. Each nonconstant Fourier block of $l_\kappa$ is a scalar times the projection onto $H$ invariants, since the sphere harmonics of bidegrees $(p,q)$ are multiplicity free for $N\ge3$. The defining representation and its dual contribute $m_\kappa^{|C|}$ each times their character. Equivalently the normalized kernel on sphere functions acts on the coordinate vector by $m_\kappa U_e$ and acts on its conjugate by the conjugate matrix. After removing constants and these two spaces the kernel is $O(\kappa^2)$ in Hilbert–Schmidt norm by its Taylor expansion. The trace of its cycle product therefore starts at degree eight or higher. Substitution gives (11), including the exact fourth and sixth powers of the **normalized** first harmonic. The site integral is invariant under the full link gauge group. Formula (11) applies directly to gauge-only probes, not to an arbitrary unaveraged open frame source.

**How much of the correction has the Wilson symbol?** The sum over six-step cycles has the leading smooth curvature symbol of $32\sum_p S_p$ in four dimensions. Per lattice site there are twelve planar rectangles of squared area four. For each of four coordinate triples a unit cube has sixteen simple six-cycles. A six-cycle that uses all three directions omits one vertex of each bipartite class. Twelve adjacent omitted pairs leave a cycle bounding two adjacent faces, of squared area two. Four opposite pairs leave a cycle spanning three coordinate plane areas, of squared area three. These are all the shapes since the six steps must pair in opposite directions. Axis reflections cancel the mixed oriented areas. The squared area sum divided by six planes is $(12\cdot4+4(12\cdot2+4\cdot3))/6=32$. Thus a matched quadratic symbol would use

$$
                b=b_N-2m_\kappa^4-64m_\kappa^6 .                 \tag{12}
$$

This is a smooth-field statement. For example opposite short bonds of a rectangle at transverse distance two have a mixed derivative in (11) that vanishes identically in a pure plaquette action at **every** $b$. The symbol subtraction cannot eliminate the whole interaction. At $\kappa=0$ the usual bare coefficient is recovered exactly.

## 7. Status

The calculation identifies the deformation of the normalized lower-link law that must be controlled. For $SU(2)$ the first independent interaction is the shared-bond term and the plaquette square in (8). Higher starting ranks add (10). On the released pure Wilson side the first independent loop is the six-cycle in (11). The strength and the range of these terms are uniform in the indicated parameter regimes. A physical comparison requires controlling their effect after summation over the entire space-time box. The next calculation treats both ends and identifies why comparison of the whole density becomes too costly.
