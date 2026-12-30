# Exact subgroup refills on the returning Wilson law

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation. The objective is a physically normalized loss of a gauge-invariant prediction when an actual part of a history is replaced with its exterior fixed. Use the same returning coupling and the ordinary Haar probability on the links of pure $SU(N)$. The principal comparison is with a **whole conditional refill**. How much variance that refill itself sees depends on the physical experiment.

**Main result.** For a genuine four-dimensional slab at fixed physical widths and fixed return size, $m=\log_3(1/a)+O_R(1)$ simultaneous traceless rotations per $SU(3)$ link suffice to lose at least half the conditional variance of every gauge-invariant reading, with no change of the exterior or the action on the physical links. Equations (10), (28)–(29) and (36)–(37) give the kernel and overlap. The rotations are drawn from their joint interacting law. On a slit of one native step the corresponding uniform scale is $m=\log_3 M+O(1)$ for $M$ free links, sharp in the sense of (31)–(35). An alternative adaptive raw $U(N-1)$ draw reaches half the conditional variance without subdivision, but its nontrivial label likelihood and determinant phase matter. The lower tests on the physical targets are (23),(25),(27). The missing estimate concerns the earlier pair of temporal sections in (26).

## 1. The raw conditional block and the physical normalization

Let $G=SU(N)$, $N\ge2$, $b=\beta/N$ and

$$
       S(U)=\sum_p (N-\Re\operatorname{Tr}U_p).
$$

On the original four-torus let $D$ consist of all private links of a finite union of disjoint open temporal slabs. Each length is fixed in physical units, say $T_i>0$, with admissible mesh rounding. Retain the complete tangential links on the temporal boundary layers. Normal bonds into a slab are private. A spectator spatial wall may also be retained with all its tangential links, including its time links. Spatially bounded rectangular pieces work with the same plaquette convention as [the actual one-arm refill](orientation-refill.md). Require that no plaquette meets two different private components. Write $Z$ for any specified spatial walls and $E$ for the entire retained exterior including them. The case of a disjoint pair of slabs around $-h,h$, retaining both earlier sections, will be distinguished from a larger box overlapping those earlier sections.

Put $M=|D|$, $dg=\prod_{e\in D}dg_e$ and use only plaquettes meeting $D$ in $S_D(g;E)$. At fixed exterior the density and its normalization are

$$
      w_E(g)=e^{-bS_D(g;E)},\qquad
      Z_E=\int w_E(g)\,dg,\qquad
      q_E(g)=w_E(g)/Z_E .                                        \tag{1}
$$

They factor over the private components. In an ordinary temporal slab each one-step factor between spatial configurations $x,y$, with temporal links $v$, is proportional to

$$
  e^{-\frac b2(S_{\rm mag}(x)+S_{\rm mag}(y))}
  \exp\left[-b\sum_{z,j}
      \big(N-\Re\operatorname{Tr}
          (x_{z,j}v_{z+e_j}y_{z,j}^{-1}v_z^{-1})\big)\right].
$$

Integrate the private $v$'s with Haar, retaining all prescribed wall values. Multiply the factors down the slab. The two outside magnetic half weights are fixed in the conditioning. This is the literal Wilson action with the endpoint gauge projections supplied by the actual integrations. An independent draw from (1) is an exact conditional bridge. There is no assumption of time homogeneity after imposing a particular wall.

For a scalar or vector target $F(g,E)$ write $P_F=\mathbb E|F|^2>0$, or use the corresponding squared norm of an already centered target. Compare any stationary replacement $g\to g'$ with its exterior unchanged by

$$
    \mathcal L(F)=\frac{\mathbb E|F(g',E)-F(g,E)|^2}{2P_F},
    \qquad
    \mathcal L_{\rm full}(F)=
            \frac{\mathbb E_E\operatorname{Var}_{q_E} F}{P_F}.    \tag{2}
$$

For the full draw (2) follows by independence given $E$. Retain the **original** law of $E$, in particular the wall weights times the square of the unnormalized half-integral in [joint-slit-loss §1](joint-slit-loss.md). The number of links may diverge. For a finite number of fixed physical slabs at fixed returning size it is $O_R(a^{-4})$. All group identities are finite-cutoff statements. Take the mesh limit first at fixed returning period and then the large-period limit on the same extraction. Vary preparation depth last. No physical input for $SU(3)$ is assumed for another rank merely from the group construction.

## 2. A raw eigenline refill with a factor one half

Fix $E$. Take two independent draws $g,g'$ from $q_E$. At each private link set $S_e=g'_e g_e^{-1}$ and select uniformly one of its eigenlines $l_e$, using independent choices. The spectrum is simple almost surely by Haar absolute continuity. The stabilizer $H_l$ of a complex line is $S(U(1)\times U(N-1))$, isomorphic to $U(N-1)$. Both draws have the same left cosets $c_e=H_{l_e}g_e=H_{l_e}g'_e$. Let $B=(l_e,c_e)_{e\in D}$. This label has a swap-invariant law given the unordered pair, since inversion preserves eigenlines. It is also gauge covariant, with each line at its initial vertex.

Use the marginal of **one** original draw conditional on $B,E$ to redraw the other, now independently. This gives

$$
 \boxed{\quad
       \tfrac12\operatorname{Var}_{q_E} F
       \ \le\ \mathbb E_{B|E}\operatorname{Var}(F\mid B,E)
       \ \le\ \operatorname{Var}_{q_E}F .\quad}                   \tag{3}
$$

Indeed the two original conditional marginals agree. For this original coupling subtract their common conditional mean. The mean of their squared difference is at most four times the conditional variance by Cauchy. Unconditionally at fixed $E$ it is twice $\operatorname{Var}_{q_E}F$. This proves the first inequality. The second follows by projection. Thus on the **raw** links a simultaneous adaptive $U(N-1)$ block loses at least half the full conditional variance, with the *same* constant for every number of components, every $b$, and every exterior. The two draws given the label in the proof need not be independent. Independence is used only in the new conditional refill and in the original pair before conditioning on the label.

The independent pair proves the disintegration. The following formula specifies the label kernel directly from the current input.

On the centered subspace of $L^2(q_E)$ the raw transition is a positive self-adjoint operator of norm at most $1/2$. Indeed its quadratic form on $F$ is the squared norm of the prediction from $B,E$, and (3) bounds this by half the original variance. New marks at each sweep use the same kernel. Thus after $s$ sweeps the physical fractional change relative to a full refill is at least $1-2^{-s}$, including $3/4$ after two. The line law in (5) has a density, so successive choices at each link are nonparallel almost surely. This statement includes the phase variation. Restricting every sweep to its traceless kernel has a different result, as §4 shows.

## 3. Exact conditional label law and second moments

At a prescribed line $l$, write $h\in H_l$ as $\operatorname{diag}(z,A)$ in its orthogonal splitting, where $A\in U(N-1)$, $z=(\det A)^{-1}$. Put

$$
           J_l(h)=\frac1N|\det(zI_{N-1}-A)|^2 .                 \tag{4}
$$

For Haar $S$ marked by a uniform eigenline, the law is the uniform line measure times $J_l(h)\,dh$ on the stabilizer. To see the normalization, diagonalize $S$ with the marked angle first. Infinitesimal conjugations in an $i,j$ plane give the Jacobian $|z_i-z_j|^2$ for its two real off-diagonal directions. The full determinant-one torus density has the squared Vandermonde divided by $N!$; this normalization follows on expanding the two alternants and integrating all the angle characters, since differences of permutations of the same exponents can be constant only when zero. Marking one uniform eigenline retains this symmetric convention with that angle first. Haar on $U(N-1)$ keeps the squared Vandermonde of the remaining angles divided by $(N-1)!$. Their ratio is (4). The eigenframes have the corresponding invariant measure by conjugation symmetry.

Take product uniform line and quotient measures $dB$, and a measurable coset representative $r_B$ per link. For $h=(h_e)\in\prod_e H_{l_e}$ abbreviate

$$
  W_B(h)=w_E(hr_B),\qquad J_B(v)=\prod_e J_{l_e}(v_e),
  \quad T_B(h)=\int J_B(h'h^{-1})W_B(h')\,dh',
  \qquad D_B=\int W_B(h)T_B(h)\,dh .
$$

Disintegrate $dg\,dg'$ first into $dg\,dS$, then into the marked lines, the cosets of $g$ and the two subgroup coordinates $h,h'$. The pair has conditional density, relative to $dB\,dh\,dh'$,

$$
      Z_E^{-2} W_B(h) W_B(h') J_B(h'h^{-1}) .
$$

Consequently, conditional on $E$,

$$
       dP(B)=D_B\,dB/Z_E^2,\qquad
       dP(h\mid B)= W_B(h)T_B(h)\,dh/D_B .                       \tag{5}
$$

From a current $g$, draw the lines with density $T_B(h)/Z_E$ against product uniform lines, using its own cosets and coordinates, then redraw by (5). Integrating the line density gives one by the marked Haar identity. The extra $T_B$ is essential. A fixed-axis heat bath with density proportional just to $W_B$ has a different experiment.

For $F_B(h)=F(hr_B,E)$ put $M_B(F)=\int W_B T_B F_B\,dh$. Then

$$
 Z_E^2\,\mathbb E_{B|E}\operatorname{Var}(F\mid B,E)
     =\int \left[M_B(|F|^2)-\frac{|M_B(F)|^2}{D_B}\right]dB
     \ \ge\ \frac14\int W_B(h)W_B(h')J_B(h'h^{-1})
               |F_B(h)-F_B(h')|^2\,dh\,dh'\,dB .                 \tag{6}
$$

The right side uses unnormalized marked integrals, with no small singular-value denominator and no inverse of a product of pointwise Jacobians. It is a useful second-moment test when a lower estimate is available on specified paired readings. Merely evaluating the entire right side is equivalent to a full independent-pair comparison. Section 6 below gives a subgroup construction that avoids even the biased label posterior.

### Resolving the determinant into a second color plane

Choose any additional line $m\subset l^\perp$. Define $D_{l,m}(z)$ to have eigenvalues $z,z^{-1}$ on $l,m$ and to act by identity on their complement. It is a diagonal rotation in $SU(2)_{l,m}$. Every $h\in H_l$ is uniquely

$$
       h=D_{l,m}(z)\,(1_l\oplus C),
           \qquad C\in SU(l^\perp).
$$

The Haar reference is $d\theta/(2\pi)\,dC$, $z=e^{i\theta}$. Left multiplication by $D_{l,m}$ supplies the quotient and the other factor supplies the kernel. In $SU(3)$ this gives two nonparallel embedded two-color planes on the **same raw link**. They need not commute. With $A=D_m(z^{-1})C$ the complementary block and $V=e^{i\theta/2}A\in SU(2)$, (4) becomes

$$
       J_l(h)=\tfrac13\big(2\cos(3\theta/2)-\operatorname{tr}V\big)^2 .
$$

Indeed $\det(zI-A)=z^2-z^{1/2}\operatorname{tr}V+z^{-1}$. Changing the square-root branch reverses both terms in the real difference. The Haar average over $C$ at fixed angle is $1+\tfrac23\cos(3\theta)$ by the unit second moment and zero first moment of the $SU(2)$ trace. This is the marked Jacobian **before** the Wilson weight. Changing $C$ alone fixes the line vector, and changing only $z$ at fixed $C$ is a rotation in the second plane. Redrawing both jointly by (5) keeps the actual conditional likelihood. One can choose $m$ independently of the complementary block, allowing distinct rotation bases.

## 4. Which part can move at fixed determinant phase?

For each factor $H_l$ in (5), take $z$ as in (4). Haar on $H_l$ disintegrates into uniform $z$ and Haar on the fiber of $A$ with $\det A=z^{-1}$. Work on the whole product and write $\mathbf z=(z_e)_e$. At this stage the density on the fibers is $W_B T_B$, with the true posterior. The variance in (3) splits exactly into

$$
  \mathcal V_{\rm tr}
     = \mathbb E_{B,\mathbf z|E}\operatorname{Var}(F\mid B,\mathbf z,E),
   \qquad
  \mathcal V_{\rm ph}
     = \mathbb E_{B|E}\operatorname{Var}\big(
          \mathbb E[F\mid B,\mathbf z,E]\mid B,E\big).             \tag{7}
$$

Their sum is the middle term of (3). The first term redraws only $SU(N-1)$ on each raw link, fixing its selected vector including phase. The second is a variation of the conditional mean over the quotient angles, and does not describe a rotation with all lower coordinates fixed. At least one term is at least $\operatorname{Var}_{q_E}F/4$. To compute each term without spectral assumptions take the three moments of $1,F,|F|^2$ in (6) at fixed $\mathbf z$, subtract the square of the first moment of $F$ divided by the mass, and integrate the resulting variance numerator over $\mathbf z,B$. This gives $Z_E^2\mathcal V_{\rm tr}$. The remaining part of the left side in (6) gives $Z_E^2\mathcal V_{\rm ph}$.

For orientation consider one Haar link in $SU(3)$. In the irrep with highest-weight labels $p,q$ the $SU(2)$-fixed subspace has dimension one. In $U(3)$ partition notation the row $(p+q,q,0)$ branches to all interlacing rows of length two, and only $(q,q)$ is a singlet after restriction to $SU(2)$. The determinant-one stabilizer of the line acts on it through the character $z^{p-q}$, by the remaining weight $p$ on the distinguished line and the determinant to the power $q$ on its complement. Hence $U(2)$ retains that direction only for $p=q$. In general rank $N\ge3$, an $SU(N-1)$ singlet at a fixed line requires an interlacing row with all entries equal. In partition form the top row must be $(p+q,q,\ldots,q,0)$; again the remaining phase is $z^{p-q}$. These follow by the usual interlacing character identity, also recalled in §6. The singlets at fixed line are functions of one transported vector, or of its line if the phase is erased too. Joint functions of arbitrarily many such records can be gauge invariant. Subgroup singlet and gauge singlet express different invariances.

At Haar density, averaging the orientation makes the projection onto each fixed-line singlet space a scalar equal to its dimension divided by that of the irrep. For one $SU(3)$ link every nonconstant component therefore loses at least $2/3$ in the traceless draw. This follows by irreducibility and trace, since the nontrivial dimensions are at least three. In (5) the label likelihood and the conditional density depend on the interactions. The same scalar argument would be invalid.

### A genuine Wilson phase obstruction to any uniform raw comparison

For one free $SU(3)$ link $g$ prescribe the six oriented three-link detours $V_i$ to be three copies of $\omega I$ and three of $\omega^2 I$, $\omega=e^{2\pi i/3}$. This is an allowed exterior on a large torus since the six paths use disjoint links. The exact conditional law is

$$
     q_b(g)\ \propto\ \exp[-3b\,\Re\operatorname{Tr} g].
$$

Its large-$b$ mass concentrates equally at $\omega I,\omega^2 I$. In fact for eigenangles $\alpha,\beta,-\alpha-\beta$ the real trace is $2\cos v\cos u+2\cos^2 v-1$ with $v=(\alpha+\beta)/2,\ u=(\alpha-\beta)/2$. Its minimum $-3/2$ occurs only at the two indicated centers, by minimizing over $\cos u$ then $|\cos v|$. Complex conjugation exchanges them. The gauge-invariant plaquette $F=\Re\operatorname{Tr}(g V_1^\dagger)$, with $V_1=\omega I$, has limiting values $3,-3/2$. Its conditional variance stays positive.

Fix disjoint small neighborhoods of those centers. No single raw traceless block on one line, even with adaptively chosen orientation, can go from one neighborhood to the other. The relative matrix in such a block has eigenvalue one, while either inter-neighborhood relative matrix is close to a nontrivial center. The conditional probability of the complement is exponentially small for fixed neighborhoods by compactness and the strict action gap. A stationary sequence of a fixed or polynomial-in-$b$ number of such moves has vanishing probability to visit that complement by a union bound, even for nonparallel choices. Let the neighborhoods shrink after the large-$b$ limit. The bounded squared change of $F$ then tends to zero. This applies to (7), so the entire nonvanishing comparison there can be carried by the phase term. The example is at prescribed exceptional exteriors. It proves no obstruction on typical walls weighted by a physical stress row.

## 5. One exact refinement of the links

For each free link use $m$ serial group factors $A_1,\ldots,A_m$ and set $g=A_1\cdots A_m$. The action on each plaquette uses this product or its inverse at the original position, keeping the original $b$. Equivalently, given the raw link, draw independent Haar intermediate frames $C_i$, $1\le i<m$, and set

$$
    C_0=I,\qquad C_m=g,\qquad A_i=C_{i-1}^{-1} C_i .             \tag{8}
$$

Haar invariance gives $\prod_i dA_i=dg\prod_{i<m}dC_i$. All newly introduced frame integrations have mass one. There is no new physical lattice spacing, plaquette, or independent field in the action. Independent frames may be refreshed at every refill.

Take $m=N-1$ and the original independent physical pair in §2. For each link choose a uniform ordering of its relative eigenlines with projectors $P_1,\ldots,P_N$, and denote its eigenvalues by $\lambda_i$. Set

$$
     s_i=I+(\lambda_i-1)P_i+
                   (\lambda_i^{-1}-1)P_N,\qquad i<N .
$$

These are commuting $SU(2)$ rotations on the planes $(i,N)$, with product $g'g^{-1}$. Use (8) on the first draw and put

$$
      A'_i=C_{i-1}^{-1}s_i C_{i-1} A_i,\qquad
      C'_i=s_1\cdots s_i C_i .                                   \tag{9}
$$

The second set of intermediate frames is also independent Haar given the original pair and the spectral marks. At factor $i$ use the $SU(2)$ of the plane $C_{i-1}^{-1}(P_i+P_N)C_{i-1}$, fixing its complement pointwise. The second draw gives exactly the same plane, since the earlier rotations preserve both eigenlines. Inverting the relative matrix replaces the $s_i$ by their inverses. Thus these subgroup labels together with the left cosets of the respective $A_i$'s are common to the two draws and swap symmetric. Formula (3) applies again to the physical $F$, with this new label and the actual lifted conditional law. For $SU(3)$ just two serial $SU(2)$ factors work. A pair of commuting rotations implementing the relative center $\omega I$ gives a concrete transition forbidden by the unrefined test of §4.

This is a simultaneous traceless comparison on the lifted links. It can still register the original stabilizer phase in the **product**. Neither intermediate partial product is asserted to be distributed as a physical refill. Also the labels chosen by (9) have a posterior of their own. The next comparison permits the same fixed $SU(2)$ at every factor and uses just the literal action on the product.

## 6. A fixed traceless subgroup with uniform overlap

Use the lift (8) with $m$ to be specified. Fix the same standard coordinate $H=SU(2)\subset SU(N)$ for every factor of every link. Given a physical input $g$, draw its independent intermediate frames, retain
$\mathcal B=\{H A_{e,i}\}_{e,i}$, and redraw all the left $H$ coordinates **jointly**. Given representatives $A_{e,i}$ of the retained cosets, the density of the new $h_{e,i}$ relative to product Haar on $H$ is exactly proportional to

$$
       w_E\!\left(\left(\prod_{i=1}^{m} h_{e,i} A_{e,i}
                                       \right)_{e\in D}\right).    \tag{10}
$$

In particular there is no eigenline selection factor, no change of coupling, and no use of a pure $SU(2)$ plaquette law for the induced interaction. Equivalently act directly on each raw link by $g'_e=h_{e,1}\tilde h_{e,2}\cdots\tilde h_{e,m}g_e$, using $\tilde h_{e,i}=C_{e,i-1}h_{e,i}C_{e,i-1}^{-1}$ and the independently chosen frames from (8). Draw the rotations together with weight $w_E(g')$. The lifted formulation proves stationarity of this random choice of nonparallel planes. The steps are independent between conditionally independent private slabs. The following comparison applies also when they are treated as a single joint block.

For any $0<\delta,\eta<1$, one can take $m=O_N(1+\log(M/(\delta\eta)))$ so that the resulting physical transition kernel $\mathcal K_E$ obeys, for **every** exterior and physical input,

$$
   \boxed{\quad \mathcal K_E(g,dg')\ \ge\
             (1-\eta)(1-\delta)e^{-\delta}\,q_E(g')\,dg' .\quad}  \tag{11}
$$

For example $\delta=\eta=1/8$ gives a coefficient greater than $1/2$. The operation is reversible for $q_E$, since both copies given the cosets are conditionally independent in the lifted Gibbs law. In particular with $\gamma=(1-\eta)(1-\delta)e^{-\delta}$,

$$
             \gamma\,\mathcal L_{\rm full}(F)
                     \le\mathcal L_{\rm sub}(F)
                     \le\mathcal L_{\rm full}(F).                \tag{12}
$$

The first inequality follows by integration in (11); the second is conditional variance with extra information. The estimate is simultaneous over all targets, including wall-dependent nonlinear collective functions. Its lower constant does not come from multiplying one loss fraction per native link.

### The Haar product visible on one fiber

At fixed $\mathcal B$ first omit the Wilson weight in (10). On one link its new product relative to the old one is

$$
       g'g^{-1}=\prod_{i=1}^{m} C_{i-1}h_i C_{i-1}^{-1}.
$$

Thus its law is a convolution of Haar probabilities on $m$ conjugates of $H$, the first fixed. Under the initial draw of frames, conditional on any starting $g$, the remaining $m-1$ conjugates are independent Haar conjugates. Denote the convolution density by $k$ when it exists. For an irreducible complex representation $\lambda$, put $d_\lambda=\dim V_\lambda$ and $r_\lambda=\dim V_\lambda^H/d_\lambda$. The Fourier transform of one subgroup probability is the orthogonal projection onto the corresponding fixed subspace. By conjugation invariance its average over frames is $r_\lambda I$. Consequently

$$
       \mathbb E\|\widehat k(\lambda)\|_{\rm HS}^2
                    \le d_\lambda r_\lambda^{\,m-1}.             \tag{13}
$$

Indeed multiplying a fixed matrix by the next independent random projection on the right multiplies its expected squared Hilbert–Schmidt norm by $r_\lambda$. Only the first deterministic projection has been bounded by its full rank. Peter–Weyl inversion and matrix Cauchy therefore give

$$
       \mathbb E\|k-1\|_\infty
           \le\sum_{\lambda\ne1} d_\lambda^2 r_\lambda^{(m-1)/2}.
                                                                    \tag{14}
$$

When the series is finite, it proves the existence of the continuous density used here. Namely the expected sum of the uniform Fourier majorants is finite; almost surely the uniformly convergent sum has the same coefficient integrals as the convolution probability, which determine it by density of matrix coefficients.

### Explicit rank-dependent constants

In a nontrivial irreducible representation, the common fixed space of the $N-1$ adjacent coordinate $SU(2)$'s is zero. They generate $SU(N)$ by plane elimination and diagonal rotations. Their fixed spaces have equal dimensions. The codimension inequality gives $r_\lambda\le\rho_N=1-1/(N-1)$ for $N\ge3$.

For convergence of (14) one also needs decay in the highest weight. Write $\lambda_1\ge\cdots\ge\lambda_N=0$ in partition notation, $w=\lambda_1$. The bound

$$
          r_\lambda\le\frac{4^{N-2}}{w+N-1}                      \tag{15}
$$

follows by successive restriction. Here are details. In the character expansion for the $U(N)$ lift, restriction to $U(N-1)$ gives the interlacing rows $\lambda_i\ge\mu_i\ge\lambda_{i+1}$ once each, with the omitted eigenvalue raised to $|\lambda|-|\mu|$. This is the Schur character identity obtained by removing the boxes labeled $N$ in a semistandard tableau, which form a horizontal strip. The $SU(2)$ is inside the retained block. Thus $r_\lambda$ is the average of $r_\mu$ with weights $d_\mu/d_\lambda$. The width of a row is unchanged on subtracting its final part. At rank two the fixed fraction is one at width zero and zero otherwise.

For the induction let $a=\lambda_1-\lambda_2$, $c=\lambda_{N-1}-\lambda_N$, $b_0=\lambda_2-\lambda_{N-1}$, so $w=a+b_0+c$. Vary just the extreme entry of $\mu$ allowed the longer interval, all other entries held fixed. Measure its displacement $j$ outwards from the inner endpoint. In the Weyl dimension product the extreme pair contributes a constant times $D=\mu_1-\mu_{N-1}+N-2$. All remaining factors involving that entry are nondecreasing in $j$, with all other factors constant. Thus the conditional average of $1/D$ is the reciprocal of the average of $D$ with this one factor removed. It is at most

$$
   \big[b_0+N-2+\tfrac12\max(a,c)\big]^{-1}
                       \le\frac4{w+N-1}.
$$

The average displacement under nondecreasing weights is at least half the interval. This proves (15), including rows with repeated parts.

At width $w$ there are at most $(w+1)^{N-2}$ rows, and $d_\lambda\le(w+1)^{N(N-1)/2}$ by the same dimension formula. For nontrivial rows, (15) then gives

$$
       \sum_{\lambda\ne1} d_\lambda^2 r_\lambda^{N^2}
              \le C_N:=4^{(N-2)N^2}
$$

using $\sum_{w\ge1}(1+w)^{-2}\le1$. Hence for $m\ge1+2N^2$, the right side of (14) is at most $C_N\rho_N^{(m-1-2N^2)/2}$. For $SU(3)$ the sharper one-singlet formula in §4 gives $r_\lambda=1/d_\lambda\le1/3$ for nontrivial rows. Since $d_{p,q}=(p+1)(q+1)(p+q+2)/2\ge(p+1)(q+1)$, we can use

$$
          \mathbb E\|k-1\|_\infty\le
             \tfrac54\,3^{-(m-11)/2},\qquad m\ge11 .             \tag{16}
$$

Indeed $\sum_{p+q>0}d_{p,q}^{-3}\le(1+\int_1^\infty x^{-3}dx)^2-1=5/4$. At $N=2$ no lift is necessary.

### The joint block

For $N=3$ take

$$
      m\ \ge\ 11+
       \frac{2\log(5M/(4\delta\eta))}{\log3}
$$

rounded up, and at higher rank choose the analogous bound from (14)–(15). For any starting raw configuration, with probability at least $1-\eta$ over its independent frames,

$$
                         \sum_e\|k_e-1\|_\infty\le\delta .
$$

This is Markov's inequality. On that event the conditional Haar pushforward on the $M$ physical products has joint density between $1-\delta$ and $e^\delta$, by the product bounds. These extrema do not depend on the representative of the cosets, since the product $g'$ under the unweighted orbit draw is intrinsic to those cosets and the relative density only changes by a translation. Reweighting by $w_E(g')$ and dividing by its own conditional integral yields (11). The same proof can instead be applied component by component with the same bound on the number of links in one slab, using conditional tensorization for (12).

The factor count in (16) can grow logarithmically in the inverse mesh. These are auxiliary integrations on one and the same raw link. They do not consume additional physical time. The joint law of all the $SU(2)$ variables in (10) can have long-range conditional dependence. The mixing time of successive single-factor heat baths remains unknown.

## 7. A recursive independent draw and an unnormalized lower test

There is a complementary exact construction with a bounded number of factors at fixed rank. Here the factors themselves live in $SU(2)$ and have specified nonuniform reference measures. It is useful for opening a marked group integral without first supplying the full conditional variance.

For $k\ge2$ take rotations on $(1,j)$, successively for $j=k,k-1,\ldots,2$, with matrix

$$
      R_j=\begin{pmatrix}a_j&-\bar b_j\\ b_j&\bar a_j\end{pmatrix},
      \qquad |a_j|^2+|b_j|^2=1 .
$$

Use the independent reference densities $(j-1)|a_j|^{2(j-2)}$ against probability Haar on each $SU(2)$. The two phases are uniform and $|b_j|^2$ has density $(j-1)(1-t)^{j-2}dt$ on $[0,1]$. Acting on the first basis vector, these rotations successively put that fraction of the remaining squared norm into coordinate $j$. The resulting coordinates have uniform simplex law for their squared moduli, by the elementary successive beta splitting of that simplex. The phases are independent uniform, since each $b_j$ has a fresh phase and the product of the $a_j$ has uniform phase. The first column is therefore uniform on the complex unit sphere. Given this column, multiplication on the right by an independent stabilizer $SU(k-1)$ fills the fiber with its Haar probability. Thus

$$
        R_2 R_3\cdots R_k\,\operatorname{diag}(1,G_{k-1})
                          \quad\text{is Haar on } SU(k)          \tag{17}
$$

when $G_{k-1}$ is Haar on $SU(k-1)$. This proves the recursion by induction. At $k=2$ the reference is ordinary Haar. To pass through $U(k)$, draw its determinant $z$ uniformly and multiply an $SU(k)$ matrix by $\operatorname{diag}(z,1,\ldots,1)$. In the embedding into $SU(k+1)$, compensate by $z^{-1}$ on the distinguished line. This operation is itself the diagonal circle of a traceless two-plane rotation in the larger group. One may alternatively use the line quotient and then the determinant as in §§2–4.

Let $d\nu$ be the product of the reference factors of (17) on all active links and $g(r)$ their products. Drawing with density $w_E(g(r))/Z_E$ gives exactly (1). For a literal sequential specification, order the $N(N-1)/2$ groups of factors, each group containing the chosen rotation on all active links. With $Z_i(r_{\le i})=\int w_E(g(r))d\nu_{>i}$, the next factor has density $Z_i/Z_{i-1}$ against its reference measure. The telescope proves the independent draw. The induced factors are generally coupled over the whole slab. Replacing a marginal integral by a bare lower-rank Wilson weight would drop its dependence on the remaining integration.

### A measured quadratic test

There are two convenient versions. First draw the fixed cosets $\mathcal B$ of §6 in product Haar **before** the Wilson weight. Let $d\mathcal B$ denote their product quotient probability. Write $g_{\mathcal B}(h)$ for the products of the factors in (10), and put

$$
       N_{\mathcal B}(F)=
          \int w_E(g_{\mathcal B}(h))F(g_{\mathcal B}(h),E)\,dh ,
       \qquad M_{\mathcal B}=N_{\mathcal B}(1).
$$

Then $\int M_{\mathcal B}\,d\mathcal B=Z_E$. The action-integral identity for the actual stationary move is

$$
  P_F\mathcal L_{\rm sub}(F)
      =\mathbb E_E\frac1{Z_E}
        \int\left[N_{\mathcal B}(|F|^2)
                  -\frac{|N_{\mathcal B}(F)|^2}{M_{\mathcal B}}\right]
                                           d\mathcal B .          \tag{18}
$$

At given $E,\mathcal B$ an arbitrary test $G(h,E,\mathcal B)$ can be used in the same moments, including a nontrivial $SU(2)$ matrix coefficient of an individual factor or a function of many factors. Cauchy gives the direct positive price

$$
 P_F\mathcal L_{\rm sub}(F)
 \ \ge\ \mathbb E_E\frac1{Z_E}
 \int
 \frac{|M_{\mathcal B}N_{\mathcal B}(\bar G F)-
           N_{\mathcal B}(\bar G) N_{\mathcal B}(F)|^2}
      {M_{\mathcal B}\big(M_{\mathcal B}N_{\mathcal B}(|G|^2)-
                        |N_{\mathcal B}(G)|^2\big)}
                                   \,d\mathcal B .                \tag{19}
$$

Use zero when the denominator vanishes. This tests a covariance against an explicit trial with no target variance as input. For the unrefined adaptive label use exactly (19) with $N_{\mathcal B}=M_B$ as a moment functional of (6), $M_{\mathcal B}=D_B$, $Z_E$ outside replaced by $Z_E^2$, and the corresponding label measure $dB$. For the fixed-phase version use those moments at fixed angles before integrating over the angles, as in (7).

Second, for the recursive independent draw one may charge a particular angular reveal directly. At the $i$-th group of factors let $N_i(F)=\int w_E(g(r))F(g(r),E)d\nu_{>i}$. The conditional estimates are $N_i(F)/Z_i$. Their successive squared changes have unnormalized numerators

$$
      \int d\nu_{\le i}\,
             \frac{|N_i(F) Z_{i-1}-N_{i-1}(F) Z_i|^2}
                  {Z_i Z_{i-1}^2} .                             \tag{20}
$$

Their sum divided by $Z_E$ is the full conditional variance by martingale orthogonality. At least one of the $N(N-1)/2$ terms pays its reciprocal fraction after averaging over exteriors. A nonzero measured term is a lower test by itself. This is a reveal with the unresolved levels integrated out. A redraw keeping all later rotations fixed would use different conditional measures.

## 8. A lower estimate on a genuine temporal slab

Use the matched, centered stress-difference packet of [the moving prediction (9)–(11)](../charge-through-seam.md), with base physical delay $h_0>0$. Denote its time-zero prediction at preparation depth $j h_0$ by $f_j$, ordinary squared norm $e_j>0$, on the compact section range of [the replica calculation §14](slit-replicas.md). The associated spectral law and the one-slice composition give

$$
       e_j=\int e^{-2j h_0 E'}\,d\pi_{h_0}(E'),\qquad
       \|\mathbb E[f_j\mid X_{-k h_0}]\|^2=e_{j+k} .              \tag{21}
$$

Here $E'$ is physical energy, and $X_t$ denotes the complete spatial section of the original Wilson probability. The preparation index $j$ is distinct from the color rank and is fixed before the physical limits.

Refill the open region $(-k h_0,S)$ with $k$ a fixed positive integer and $S>0$, retaining every outside variable. The nearest negative-time plane is exactly the one in (21). The conditional predictor from the exterior uses both raw boundary layers. Under [local prediction §§1,6](../local-prediction.md) its norm approaches that from the first alone as $S\to\infty$ **after** the physical limits. Indeed approximate $f_j$ in ordinary norm by a bounded compact positive-time reading, which is possible by [the exterior construction (34)](slit-replicas.md). At fixed approximation and large $S$ that reading is strictly inside the slab and separated from its first layer. Use the short-bridge comparison on that reading, then contract the approximation errors. This argument uses a single ordinary stress section in the full spatial box. It does not impose additional perpendicular walls.

Consequently, for any fixed $j,k$ and $\varepsilon>0$, one finite $S$ in physical units suffices on the tails for

$$
 \begin{split}
   \mathcal L_{\rm sub}(f_j)
       &\ \ge\ \gamma(1-e_{j+k}/e_j-\varepsilon),\\
   \mathcal L_{\rm sub}(f_j)
       &\ \le\ 1-e_{j+k}/e_j .
 \end{split}                                                     \tag{22}
$$

The limits in (22) are respectively lower and upper along the admitted extraction. The upper bound follows from the inclusion of the first layer in the retained information. Use $\gamma=1/2$ for (3) or (9), or the coefficient of (11) for the fixed traceless draw. The same choice of $S$ works for a fixed finite list of placements, and arbitrary translates of the same slab by ordinary stationarity. Disjoint copies on the returning torus can be drawn together. For a function of one such section, the retained exterior contains its own two boundary layers and all other interiors are conditionally independent of it. For a nonlinear function of all the slab interiors use (12) directly. Normalizing a sum by a sum of individual variances would need a separate orthogonality argument.

In particular (22) admits a lower test **without supplying the target conditional variance**. Under the energy-density spectral hypothesis in [the moving prediction (11)](../charge-through-seam.md) put

$$
       B_j=42\int_0^1\!\!\int_0^1(j+1+u+v)^{-8}\,du\,dv .
$$

The cited one-step estimate and telescoping give $e_{j+k}/e_j\le B_{j+k}/B_j$. Hence for a sufficiently large but fixed slab at each placement

$$
   \boxed{\quad \mathcal L_{\rm sub}(f_j)\ \ge\
           \gamma\left[1-\left(\frac{j+3}{j+k+3}\right)^8
                                         -\varepsilon\right].\quad} \tag{23}
$$

The ratio inside the integral is largest at $u=v=1$. This estimate is positive for each fixed depth and sufficiently small tolerance. Taking $k\ge c(j+3)$ gives a depth-independent fraction $\gamma[1-(1+c)^{-8}-\varepsilon]$ with an increasing physical clearance. At a fixed $k$ its scale is only $1/j$.

On a zero-edge branch the right side of the **upper** bound in (22) tends to zero at every fixed $k$, for every remote clearance $S$, by spectral concentration at the edge. Thus, for the purpose of the gap, the uniform group-orbit overlap in (11) is distinct from a positive fraction of the raw signal at one fixed temporal separation. Neither changing subgroup nor increasing the number of auxiliary frames can remove this physical distinction.

## 9. Normalized determinant at the actual conditional walls

Use $F_i$, $a_i=F_i-\mathbb E[F_i\mid Z]$, $u_i=\mathbb E[a_i\mid Z,X_{-h},X_h]$ on the first private arm of [the YM pair calculation §9](conditional-pair-angular.md). In this section the $X$'s denote private temporal sections. Write

$$
  u=(u_1,u_2)^{\mathsf T},\quad
  D_h=\tfrac12(u_1\otimes u_2-u_2\otimes u_1),\quad
  G_Z=\mathbb E[uu^{\mathsf T}\mid Z],\quad
  p_h(Z)=\tfrac12\det G_Z,\quad P_h=\mathbb E_Zp_h(Z)>0 .
$$

Refill in the first arm only. Keep $Z$, its raw exterior $E$, and the opposite arm. Let $\Sigma_Z$ be the mean conditional covariance matrix of $u$ at the retained information of the move, averaged given $Z$. Use either (5), (9), (10), or just the full exterior. For the lifted moves the initial target uses the actual products. The opposite-arm integral gives

$$
       \mathcal L(D_h)
          =\frac{\mathbb E_Z\operatorname{tr}
                       [\operatorname{adj}(G_Z)\Sigma_Z]}{4P_h}.
                                                                    \tag{24}
$$

Indeed the rotated vector $(u_2,-u_1)$ of the second arm has second-moment matrix $\operatorname{adj}(G_Z)$. This formula remains defined at singular walls. For each fixed $Z$ and each linear combination of rows the conditional comparison holds, so

$$
        \Sigma_Z^{\rm sub}\succeq\gamma\,\Sigma_Z^{\rm full}
                                                        \quad\text{a.s.}
$$

In the orthonormal two-row basis of [orientation refill (3)](orientation-refill.md) this gives the same one-arm trace factor and a factor $\gamma^2$ for the determinant of the lost Gram. All subsequent averaging is with $p_h(Z)\,dP_Z/P_h$ in that basis. This applies to arbitrary modulation of both rows by the walls.

For the full private box in [the YM pair calculation (24)–(29)](conditional-pair-angular.md), let $P_*$ denote the squared norm of the **unprojected** skew product of $a_1,a_2$ as in that calculation, $M_{N_W}$ its source moment budget, and $I_D$ the extra exterior information at fixed near plane. Combining (24) with its (28) gives

$$
  \boxed{\quad
   \mathcal L_{\rm sub}(D_h)
       \ge\gamma \sqrt{\frac{P_h}{P_*}}\,
          \left(1-\frac{C M_{N_W}^{\,2} I_D^{1/8}}
                              {\sqrt{P_h}}\right)_+^{3/2} .\quad} \tag{25}
$$

This is a nonzero one-arm estimate at each fixed Ward choice with the stated source hypotheses and sufficiently large finite box. The coefficient from the group decomposition can be made arbitrarily close to one by (11). The right-hand side uses the source determinant and the true measured one, with no input of the unknown refill variance. With the hypotheses of [orientation refill (6)](orientation-refill.md) the two-row lost determinant of that experiment is at least $\gamma^2\Delta$. The source regions can be inside these boxes. Earlier temporal layers are not required to remain fixed in (25).

### Keeping an earlier pair

Take instead the two open intervals $(-S,-h')$, $(h',S)$, $0<h'<h<S$, in the first private history. Keep its two complete spatial walls and all raw data in the complement. This is a disjoint temporal experiment of the type in §1. It is also possible to narrow the intervals without touching the old pair. For the nested predictions of [ward pairs (41)](ward-pairs.md) the ordinary projection argument of [the YM calculation (1)–(2)](conditional-pair-angular.md) gives

$$
       \gamma\,\mathcal L_{\rm full}(D_h)
          \le\mathcal L_{\rm sub}(D_h)
          \le\mathcal L_{\rm full}(D_h)
          \le 1-P_{h'}/P_h .                                    \tag{26}
$$

For a direct lower test in (26), at a retained label let $M=N_{\mathcal B}(1)$, $g_0$ be any scalar trial on the free subgroup coordinates, $a=N_{\mathcal B}(g_0)$, and $r=M N_{\mathcal B}(u\,g_0)-N_{\mathcal B}(u)a$ for real readings. Use the integral of

$$
           \frac{r^{\mathsf T}\operatorname{adj}(G_Z) r}
                {M\left[M N_{\mathcal B}(g_0^2)-a^2\right]}
                                                                    \tag{27}
$$

against $d\mathcal B/Z_E$ and the true exteriors, divided by $4P_h$, with zero used at vanishing denominator. It is a lower bound on $\mathcal L_{\rm sub}(D_h)$ by (19) and (24). For the unrefined eigenline law make the replacement of moments specified following (19). Formula (27) tests actual unnormalized overlaps of the two supplied rows, with the full other arm already integrated. A useful trial must control these overlaps at the **old-pair-preserving** geometry. The compact-box proof of (25) does not give that. The small physical loss in (26) could persist because both rows are already predicted by the retained information, even though no extra angular direction is hidden from the collective subgroup draw.

## 10. A sharper factor count from the conditional overlap

The uniform-density argument in §6 can be improved by integrating the common label directly. The resulting factor count is sharp to leading order for a uniform comparison including the conditioned slit in §11.

For a **single** active link, let $B$ denote the list of the $m$ left cosets, drawn under independent Haar factors. Its reference law is $dB$. Let $k_B(g)$ be the conditional density of the product given the cosets, before applying the Wilson weight. The product integrated without conditioning is Haar. The likelihood of the cosets given that product $g$ is $k_B(g)$ against $dB$.

For a compact embedded subgroup $H$ put $r_\lambda=\dim V_\lambda^H/d_\lambda$ as in §6. Then

$$
    \int |k_B(g)-1|^2\,dB
       =\tau_m:=\sum_{\lambda\ne1} d_\lambda^2\,r_\lambda^m,
                          \qquad\text{for every }g.              \tag{28}
$$

For the proof first integrate in $g$ as well. Use (13) with the actual rank $d_\lambda r_\lambda$ for the first projection. Orthogonality of matrix coefficients gives the right side by Plancherel. Finiteness of the series already gives existence of the conditional density in $L^2$, by the same coefficient identification as in (14) now with square summation. Right translation of the last sublink sends the product to its right translate and preserves the reference coset law. This makes the integral constant. For a version at every fixed input use the Haar prefix frames (8) to define the conditional label kernel. It is equivariant under this right action for every $g$, and its $L^2$ likelihood at any one good input transfers to every other input. The same choice gives the comparison below as a bound of transition measures from each $g$.

For a block of $M$ links set $k_{\mathcal B}(g)=\prod_e k_{B_e}(g_e)$, and let $z_{\mathcal B}=\int q_E(v)k_{\mathcal B}(v)\,dv$. By Bayes' formula the movement of the unmodified action (10) satisfies

$$
 \begin{split}
   \frac{\mathcal K_E(g,dg')}{q_E(g')\,dg'}
     &=\int\frac{k_{\mathcal B}(g)k_{\mathcal B}(g')}
                         {z_{\mathcal B}}\,d\mathcal B\\
     &\ge\left(\int\sqrt{k_{\mathcal B}(g)k_{\mathcal B}(g')}\,
                                                    d\mathcal B\right)^2
      \ \ge\ (1-2\tau_m)_+^{\,2M}.                               \tag{29}
 \end{split}
$$

The first inequality is Cauchy with $\int z_{\mathcal B}\,d\mathcal B=1$. For one link the affinity is one minus half the squared distance between the square roots of the two likelihoods. Since $|\sqrt k-1|\le |k-1|$, (28) bounds this distance by $2\sqrt{\tau_m}$. The affinities multiply even for an interacting $q_E$, since this last calculation is on **reference** labels. The posterior denominators in the first line do not multiply across dependent raw links and have already been handled.

### The worst retained fraction for a coordinate subgroup

For $H=SU(k)$ on a coordinate $k$-plane with $2\le k<N$, the exact value is

$$
                 \sup_{\lambda\ne1} r_\lambda=1-k/N .            \tag{30}
$$

Induct upwards from rank $k$. In the restriction to $SU(N-1)$ there is at most one trivial copy by the interlacing argument of §4. Every other summand has $H$-fixed fraction at most $1-k/(N-1)$ by induction. A nontrivial irrep has $d_\lambda\ge N$, since its derivative is injective on the simple Lie algebra and has traceless skew-Hermitian values. Thus

$$
     r_\lambda
          \le 1-\frac{k}{N-1}+\frac{k}{(N-1)d_\lambda}
          \le 1-\frac{k}{N}.
$$

The fundamental representation attains equality. For $H=U(N-1)$ in the line stabilizer convention, the nontrivial fixed-line weights have $p=q\ge1$ in §4 and fixed multiplicity one. The dimension increases with $p$ by the Weyl product, so the maximum is $1/(N^2-1)$, attained by the adjoint representation.

The worst retained fractions relevant to the first rank changes are

| Ambient group | Retained coset of | Largest nonconstant fixed fraction | An attaining representation |
|---|---|---:|---|
| $SU(3)$ | $SU(2)$ | $1/3$ | fundamental |
| $SU(3)$ | $U(2)$ | $1/8$ | adjoint |
| $SU(4)$ | $SU(2)$ | $1/2$ | fundamental |
| $SU(4)$ | $SU(3)$ | $1/4$ | fundamental |
| $SU(4)$ | $U(3)$ | $1/15$ | adjoint |

These are group-theoretic inputs to the reference overlap. The physical response still uses the normalized conditional moments of the original rank. The table does not compare the masses of theories at different $N$.

In particular for $SU(2)\subset SU(3)$ we have

$$
      \tau_m\le \tfrac54\,3^{-(m-5)}\quad(m\ge5),\qquad
      \boxed{\quad m\ge5+\left\lceil\log_3(10M)\right\rceil
                    \ \Longrightarrow\ \gamma\ge\tfrac12 .\quad} \tag{31}
$$

Use the sum of $d_\lambda^{-3}$ in §6, then
$(1-2\tau_m)^{2M}\ge1-4M\tau_m$. More generally take
$\rho=\sup_{\lambda\ne1}r_\lambda<1$. The estimate (15) also applies to the larger subgroups containing the same $SU(2)$. Thus $\tau_m\le C_N\rho^{m-N^2}$ for $m\ge N^2$, giving $m=\log_{1/\rho} M+O_N(1)$ for any specified constant strictly between zero and one. For disjoint conditionally independent components one can use the largest component size in (31) to obtain the **variance** bound (12) simultaneously. Given the exterior, the conditional label operator of a component is a positive self-adjoint contraction, its mean-zero norm at most $1-\gamma$ by (12). In the product the nonconstant sector has at least one centered component. The product operator therefore has the same upper norm there. A joint transition minorization as in (29) instead uses the whole count.

## 11. A center-neutral slit observable saturating the factor scale

The following is an actual conditional Wilson example for a **one-native-step** temporal slit. It tests uniformity in the exterior and must be kept separate from typical exteriors and from the fixed-physical-width slabs of §8. Let the spatial three-torus have even side $n$, $M=n^3$. Free just the temporal crossings $V_x$ between two consecutive spatial layers. Take the other links to be a pure gauge with frames $a_x\in SU(N)$ on the lower layer and the identity at every other site. In these coordinates $V_x=a_x W_x$, and the crossing action is exactly

$$
       d\mu_b(W)=Z_b^{-1}\exp\left[-\frac b2
                    \sum_{x\sim y}\|W_x-W_y\|_{\rm F}^2\right]
                                \prod_x dW_x .                  \tag{32}
$$

Each unoriented bond appears once. The periodic holonomy through $x$ is conjugate to $W_x$. There is no small-temperature approximation of the action here.

### A volume-independent alignment estimate

One has

$$
       \frac1M\sum_x \mathbb E_b\|W_x-\bar W\|_{\rm F}^2
                         \le C_N/b,\qquad
                  \bar W=M^{-1}\sum_x W_x.                      \tag{33}
$$

For completeness introduce an arbitrary real matrix-coordinate field $u_x$, and in (32) replace $W_x-W_y$ by $W_x-W_y-u_x+u_y$. Its partition function is maximal at constant $u$. Indeed a maximizing field exists modulo constants by compactness of the spins and coercivity of the finite connected graph Laplacian there. Reflection across a pair of opposite bond-midplanes and Cauchy bound the square of a partition function by the product of those with the two halves separately reflected. The crossing kernel is positive definite in $W_x-u_x$ and $W_y-u_y$, since it is a Euclidean Gaussian of their difference. All internal bonds are on their respective sides. Among maximizers take one with the fewest unequal neighboring field values. If an unequal bond is on a reflecting seam, both reflected fields are again maximizers. The sum of their unequal-bond counts drops below twice the minimum, since the reflected seams themselves have equal values. This proves the assertion. This is the ordinary Gaussian domination argument for reflection-positive spins, applied to the actual conditioned crossing law.

Differentiating in a scalar multiple of $u$ at zero gives

$$
     \mathbb E_b\big|\langle W,(-\Delta)u\rangle\big|^2
                           \le b^{-1}\langle u,(-\Delta)u\rangle .
$$

The pairing is real and the first moment vanishes by the common group symmetry. Sum over an orthonormal real nonconstant eigenbasis and the $2N^2$ real matrix components. The normalized sum of inverse eigenvalues $1/[4\sum_{j=1}^3\sin^2(\pi k_j/n)]$ is bounded independently of $n$. In the centered Brillouin cube use $C n^2/|k|^2$ and $O(j^2)$ points in radial shell $j$. This proves (33). Translation symmetry gives the bound at each site. Each $W_x$ has Haar law by common left multiplication.

### What the retained cosets disclose

Let $\pi$ be a fixed nontrivial irrep attaining (30) or the adjoint maximum following it, $d=\dim\pi$, $P_H=\int_H\pi(h)dh$, $\rho=\operatorname{tr}(P_H)/d>0$. Use (8) on each $V_x$ with the fixed $H$ of §6. The retained label determines the matrix

$$
              Y_x=\prod_{i=1}^{m} P_H\pi(A_{x,i})
$$

because $P_H\pi(h)=P_H$ for $h\in H$. Conditional on $V_x$ the independent frames give

$$
   \mathbb E[Y_x\mid V_x]=\rho^{m-1}P_H\pi(V_x),\qquad
   \mathbb E[\|Y_x\|_{\rm F}^2\mid V_x]=d\rho^m .                 \tag{34}
$$

Insert the partial products $C_i$ as in §6, and average the independently conjugated projections. The $Y_x$ are independent across sites conditional on the physical links. Choose the fixed exterior frames so

$$
    \left\|M^{-1}\sum_x\pi(a_x)^*P_H\pi(a_x)-\rho I\right\|_{\rm F}^2
                                    \le d/M .
$$

Such a deterministic choice follows by averaging independent Haar frames and using Schur orthogonality. For the standard $SU(2)\subset SU(3)$ in the fundamental representation one can equally cycle through the three coordinate lines with balanced counts. The frames are constants of the prescribed conditioning, so they may be used in the test. The estimator

$$
             \widehat V=(M\rho^m)^{-1}
                       \sum_x\pi(a_x)^*Y_x
$$

has squared estimation error for $\pi(W_{x_0})$, at any fixed site $x_0$, bounded by

$$
     \mathbb E\|\widehat V-\pi(W_{x_0})\|_{\rm F}^2
                \le C_{\pi}\big(b^{-1}+(M\rho^m)^{-1}\big).     \tag{35}
$$

Indeed conditional noise costs $d/(M\rho^m)$. By (34) the conditional mean uses the averaged conjugate projections divided by $\rho$. Replacing $\pi(W_x)$ there by $\pi(W_{x_0})$ costs $C_\pi/b$ in mean square by (33), Cauchy and Lipschitz continuity of a fixed representation on the compact group. The chosen frame imbalance then costs $O_\pi(1/M)$.

Use the center-neutral gauge-invariant observable

$$
      F=|\chi_\pi(\operatorname{Hol}_{x_0})|^2-1 .
$$

Its mean is zero by irreducibility and its variance is strictly positive and independent of $b,M$, since the character modulus is nonconstant under Haar. In the fundamental case $F$ is the adjoint character of the temporal Polyakov loop. Project $\widehat V$ to the Frobenius ball of radius $\sqrt d$ before taking its squared trace modulus. This is a bounded Lipschitz detector, so (35) is also an upper bound up to a fixed factor on the posterior variance of $F$ given all cosets. If $b\to\infty$ and $M\rho^m\to\infty$, the subgroup loss fraction goes to zero although the full refill has fraction one. In $SU(3)$ with the standard $SU(2)$, this occurs whenever $\log_3 M-m\to\infty$.

The failure comes from the same invariant subspace of a nontrivial representation at many positions. The projected rows together recover the unknown common color matrix. A nontrivial **center-neutral** observable can therefore survive even if each individual link retains little. Combined with (31), this identifies the leading $\log_3 M$ threshold for an estimate required uniformly on these conditional Wilson experiments. The chosen pure-gauge exterior is special. Positivity on the finite lattice also permits small open neighborhoods of it by continuity of the bounded trial error. Neither the probability of such neighborhoods nor any physical Ward weight on them has a claimed lower bound. The averaged Wilson stress remains a separate question.

## 12. Free gauge vertices in slabs of fixed physical thickness

The one-step slit pins both endpoints of every free bond. Genuine slabs of positive physical width also have free interior vertices, improving the overlap estimate. We combine the label product in (28) with the gauge support test in [joint-slit-loss §4](joint-slit-loss.md).

Call a vertex free if its gauge change acts only on the active links and fixes the prescribed exterior. Use any such set of vertices and call all others pins. Assume the measured function is invariant under these free gauges. This holds for the conditional stress rows by the covariance of the original conditional law, including in a private half, with tangential boundary links fixed. At a gauge-dependent selection of active links one must use only the residual gauge symmetries preserving the selection. Let $\mathcal G$ be product Haar on the free vertex gauges. Define

$$
       K_{\mathcal B}(g)=\int \prod_e k_{B_e}
                   \big((s\cdot g)_e\big)\,d\mathcal G(s).
$$

The stationary joint law of the two physical draws in (29) can use $K_{\mathcal B}$ on both sides when tested on gauge-invariant data. Indeed $q_E$ and the target are invariant and the two integrations over $g,g'$ allow separate gauge changes. The normalization $z_{\mathcal B}$ is unchanged. For a per-input bound on the orbit transition one may first apply an independent free gauge change. No extra randomization is needed for the averaged squared change of an invariant target.

Take the original simple graph of active bonds, with no wire identifications. Work on the large native tori, where there are no triangles or parallel edges. Let $V$ count its incident vertices, $B$ its pins, $N_1$ its pin-to-pin edges, and

$$
             N_2=\sum_{v\ {\rm free}}\binom{d_{\rm pin}(v)}2 ,
$$

where $d_{\rm pin}(v)$ is the number of incident edges leading directly to a pin. Set $z=64\tau_m$, with $\tau_m$ of (28). For $z<1$ we obtain

$$
       \int |K_{\mathcal B}(g)-1|^2\,d\mathcal B
          \le \exp\left[\frac{N_1 z+N_2 z^2+B z^3+V z^4}{1-z}\right]-1 .
                                                                    \tag{36}
$$

To prove (36), expand each factor as $1+(k_{B_e}-1)$. Terms on distinct sets of edges are orthogonal after integration over the product reference labels, even after gauge averaging. A label occurring only once has centered mean zero by the Haar disintegration. By Jensen and (28) the squared norm of the term on $l$ edges is at most $\tau_m^l$. Any support with a vertex of degree one at a free site integrates to zero over the gauge there, since $k_{B_e}$ has Haar mean one. Thus each nonempty connected component is a pin-to-pin edge, a two-edge path through a free vertex or through a pin, a three-edge component touching a pin, or a component with at least four edges. A two-edge path through a pin with both leaves pinned consists of pin-to-pin edges. One may bound these latter paths directly by $64N_1$, since a fixed edge has at most 14 incident remaining edges. A connected component without pins has no leaves and must contain a cycle, of length at least four.

For length $l$ and a specified starting vertex there are at most $8^{2l}$ connected supports by recording a tour of the doubled edges. A three-edge component needing a pin can start there; for length at least four allow any incident vertex. Summing the connected weights gives at most the exponent in (36), including the two-edge terms. Bounding the sum over compatible sets of components by the exponential of the sum of their weights proves (36). The proof pays for all supports together and does not require the estimator to factor across spatial patches.

For example put

$$
       D_{\rm eff}=\max(1,N_1,\sqrt{N_2},B^{1/3},V^{1/4}).
$$

If $z\le1/(64D_{\rm eff})$, the exponent in (36) is at most $4/63$, and the right side is below $1/8$. The squared-affinity argument of (29), now on the **whole** averaged label, gives $\gamma\ge9/16$ in (12). For $SU(3)$ it suffices to take

$$
       \boxed{\quad m\ge 5+\left\lceil
                       \log_3(5120 D_{\rm eff})\right\rceil .\quad} \tag{37}
$$

For a fixed finite collection of disjoint temporal slabs with nonzero physical widths, $N_1=N_2=0$ on the fine tails in the absence of lateral walls. In a rectangular private piece no active edge joins two pins once all widths exceed two steps. The only possible two-edge paths between pins run at a codimension-two corner, giving $N_2=O_R(a^{-2})$. In either case $B=O_R(a^{-3})$ and $V=O_R(a^{-4})$. In fixed physical units this yields

$$
                    m=\log_3(1/a)+O_R(1)
$$

as a **sufficient** choice for the gauge-invariant block, a factor four smaller in the leading logarithm than the unrestricted link count in (31). This is an upper comparison on the cost of the same conditional update. It does not show that the coefficient of $\log_3(1/a)$ is necessary for these slabs. On the one-step slit all $M$ edges contribute already at $N_1$, consistent with §11.

## 13. The induced action at the next rank

It is useful to see why the conditional group integrals above alone do not transplant a gap between ranks. In a one-level left-coset disintegration write an active link as $h_e r_e$. In the trace of an oriented Wilson plaquette move the representatives into the intervals between consecutive variable factors. Change to a basis at each variable in which its retained line is the first coordinate, absorbing all the changes of basis and any exterior factors into fixed matrices $C_j\in SU(N)$. With the inversions included in the variable blocks the trace is

$$
       \operatorname{Tr}\prod_{j=1}^k
               \left[\operatorname{diag}(z_j,A_j) C_j\right],
      \qquad A_j\in U(N-1),\quad z_j\det A_j=1 .                 \tag{38}
$$

Here $k\le4$ for the single-level disintegration. Negative directions originally have the reversed order $r_e^{-1}h_e^{-1}$, which is precisely why the fixed matrices are collected between the variable ones. In (10) the same procedure has more factors, with a fixed complementary block for a standard $SU(2)$.

Write 0 for the line, 1 for its complement and $H_j^0=z_j,\ H_j^1=A_j$. The trace in (38) is exactly

$$
    \sum_{\sigma_1,\ldots,\sigma_k\in\{0,1\}}
          \operatorname{Tr}_{\sigma_1}
             \prod_{j=1}^k H_j^{\sigma_j}
                                C_j^{\sigma_j\sigma_{j+1}},
       \qquad \sigma_{k+1}=\sigma_1 .                            \tag{39}
$$

The two constant strings carry the line and complementary transports. A nonconstant string has at least two off-block factors. For $C=\left(\begin{smallmatrix}c&r\\s&D\end{smallmatrix}\right)$ unitary, $\|r\|=\|s\|=\sqrt{1-|c|^2}$, and $D$ has all but one singular value one, the last being $|c|$, by $D^*D=I-r^*r$. Thus the complementary string is not generally unitary transport. Even when the $C_j$ are block diagonal, fixing the $z_j$ leaves determinant phases in the lower-rank interaction. For the adaptive eigenline kernel the second integrated factor $T_B$ of (5) remains as well.

One can estimate the effect of small off-diagonal blocks. Replace $C_j$ by the unitary block diagonal matrix from the polar factors of $c_j,D_j$, choosing compatible phases on null spaces. Its determinant is one since $\det D_j=\bar c_j$ when $c_j\ne0$. Put $t_j^2=1-|c_j|^2$. The trace error per plaquette is bounded by $C_N\sum_j t_j^2$ for $k\le4$. Indeed the polar replacement in either constant string costs at most $1-|c_j|\le t_j^2$ per factor in trace norm. Each of the remaining finitely many strings costs at most $N t_i t_j$ at two of its transitions. Hence a log-weight comparison on a whole region would pay $C_N b\sum_{p,j}t_{p,j}^2$ before normalization. The original theory supplies no small uniform value for that sum. Equations (11) and (29) keep all these interactions.

For comparison a **single** variable in the fixed $SU(2)$ draw (10) has a particularly simple exact conditional law. Each incident plaquette contains that factor once. After cyclic reordering and inverting a negative occurrence inside a real trace, its dependence is $\Re\operatorname{tr}_2(h C)$ plus a constant. Sum the $2\times2$ blocks into $C$. Writing $h=u_0 I+i\sum_{a=1}^3 u_a\sigma_a$ with the Pauli matrices, the exponent is linear in $u\in S^3$, with coefficients $b\Re\operatorname{tr}C,\ b\Re\operatorname{tr}(i\sigma_a C)$. Haar is uniform on the sphere. Thus the individual conditional integrations are genuine quaternionic rotations. Multiplying their separate conditional draws without the needed joint equilibration has no established bound (12).

## 14. Single-level alternatives and the role of the pins

There is a useful exact qualitative statement for a **single** fixed subgroup on each raw link. Suppose that every active link has a free endpoint, as in a full slab of at least two native steps. Orient it out of a free endpoint, using inversion if needed. If $F$ is invariant under every free vertex gauge, its one-level subgroup loss under product Haar is at least $1-\rho$ times its Haar variance, where $\rho$ is the worst fixed fraction in (30) or the line-stabilizer value there.

Indeed decompose into the orthogonal tensor blocks of irreducible matrix coefficients on the links. Each block is itself gauge invariant since the block projections commute with vertex gauges. On a nonconstant block choose any nontrivial edge. The projection onto all left cosets has norm on that vector bounded above by projection on this one edge. Conjugate its left averaging group by the free vertex gauge. Since the vector is invariant, the squared projected norm does not change. Averaging the conjugates gives exactly $r_\lambda$ times the squared norm by Schur orthogonality at that edge. Sum the blocks. No nonconstant gauge-invariant function can be exactly fixed, since the finite Wilson measure and Haar have the same null sets. In particular for the original density, writing $n_p$ for the number of incident plaquettes, the squared change at fixed $E$ divided by two is at least

$$
       (1-\rho)e^{-2 b N n_p}\operatorname{Var}_{q_E} F.         \tag{40}
$$

Use the infimum of squared errors over coset functions and compare the maximum and minimum densities, and similarly for the full variance. This price is useless on large blocks. The free-endpoint assumption fails on the one-step slit of §11. Even on that slit, random conjugation of the subgroup independently at each link gives the Haar comparison after averaging but still allows the deterioration of (40) for a non-Haar physical action.

### A different experiment with only a one-link density price

For comparison order the active links and write $q_i$ for the actual conditional density of the next link given the exterior and its predecessors. At each step choose an independent uniform conjugate of $H$, then sample first the left coset and second the subgroup coordinate with its conditional law. The two draws can use independent uniforms $C_i,R_i$ through measurable transports, using the same chosen conjugate for the two stages. The coset distribution depends on the raw predecessors. Each $q_i$ has ratio of maximum to minimum at most $e^{12 b N}$, since a change of that link affects at most six plaquettes and the pointwise ratio survives integrating all later links. In the compact measured channels of [orientation refill §7](orientation-refill.md) replace this number by the actual bound $e^{2b_*}$ for the one-letter last noise.

Retain the coset **uniforms** and the chosen conjugates, and redraw all the subgroup uniforms independently. The conditional two-draw change of any target pays at least

$$
               (1-\rho)e^{-12bN}\operatorname{Var}_{q_E} F       \tag{41}
$$

in the normalization of half the squared difference. To verify it, let $g_i$ be the conditional mean of $F$ through the first $i$ raw links and $g_0$ the mean given the exterior. In the uniform-coordinate experiment these are also the means through the first $i$ pairs of uniforms. Each difference $g_i-g_{i-1}$ splits into its coset and within-coset parts. By the one-link Haar comparison averaged over the fresh conjugate and the density ratio, the latter part has squared norm at least the displayed fraction times $\|g_i-g_{i-1}\|^2$. These within-coset parts are mutually orthogonal and orthogonal to the retained data, since each averages to zero over its own subgroup uniform even after supplying all later **uniforms**. Sum by martingale orthogonality. When the measured list is used as input instead of the raw links, independently draw the raw posterior given the list in each copy. Its residual variance is then included with factor one. Downstream raw cosets generally change under this construction. The simultaneous fixed-coset result (29) uses the different serial integration of §6 and has no one-link Boltzmann price.

## 15. In physical slabs the remaining labels lose their information

There is a stronger statement on averaging over the actual, unmodified Wilson exterior. Keep a fixed finite collection of slabs of positive physical thickness or such rectangular private pieces, with the geometry in §12. Let $b\to\infty$ along the returning mesh limit. Take

$$
       \rho^m\le C_R a,\qquad
       \rho=\sup_{\lambda\ne1} r_\lambda <1                       \tag{42}
$$

in fixed physical units, for example $m=\lceil\log_3(1/a)\rceil$ in the $SU(3)$ traceless case. The constant may be any fixed finite value at each return size. For every gauge-invariant bounded target,

$$
 \boxed{\quad
  0\le P_F\big(\mathcal L_{\rm full}(F)-\mathcal L_{\rm sub}(F)\big)
       \le C_R\|F\|_\infty^2
                 \sqrt{\frac{1+\log b}{b}+a}\ .
       \quad}                                                     \tag{43}
$$

The upper constant may depend on the fixed geometry, rank and constant in (42), but there is no restriction on the number of unmeasured links used by $F$. In particular the difference tends to zero for every family approximable in ordinary $L^2$ by bounded readings at each fixed packet. At a fixed positive normalization one then has **the full conditional loss in the physical limits**, with just the indicated simultaneous $SU(2)$ rotations. This statement concerns the averaged comparison and does not upgrade the uniform per-exterior coefficient (37) to one.

### Regularity of the one-link likelihood

For $m$ sufficiently large depending only on the rank, the reference likelihood of §10 obeys

$$
      \int |k_B(g)-k_B(g')|^2\,dB
                \le C_N\tau_m\|g-g'\|_{\rm F}^2 .                \tag{44}
$$

Indeed the kernel $\int k_B(g)k_B(g')\,dB$ is the Haar one-link posterior transition in (29) with no Wilson weight. Its relative rotation has first factor Haar on $H$, then $m-1$ independent Haar conjugates as in §6. Thus its Fourier matrices are $r_\lambda^{m-1}P_\lambda$, where $P_\lambda$ projects onto $V_\lambda^H$. The real deficit from the diagonal on each irreducible block is bounded by

$$
       C d_\lambda^2 r_\lambda^m
                      \|I-\lambda(g'g^{-1})\|_{\rm op}^2.
$$

This follows by taking the real trace against $P_\lambda$ and using $2I-U-U^*=(I-U)^*(I-U)$. A polynomial highest-weight lift of width $w$ occurs in a tensor power of at most $Nw$ fundamental factors. Equivalently take a highest vector in the product of the exterior powers for its columns. Thus its operator difference is at most $Nw\|g-g'\|_{\rm F}$ by telescoping the tensor power. In the sum with $w^2$ retain a fixed exponent larger than $N^2+2$ on $r_\lambda$ for convergence by (15), and bound the rest by powers of $\rho$. Since $\tau_m\ge\rho^m$ by attainment in (30) or the adjoint case, this proves (44).

### The only leading connected supports

Use the expansion of $K_{\mathcal B}$ in §12 and denote its connected term on a support $A$ by $T_A(g)$, including the free gauge average. In the geometry at fixed positive physical widths, all but the following supports have total weight $\sum_A\tau_m^{|A|}=O_R(a)$:

1. A four-edge plaquette with no pins.
2. A three-edge bypass of a pinned tangential link of one face.
3. A two-edge path between two pinned faces at a corner, with its complementary two edges in the exterior.

In fact unpinned components of length at least five cost $O_R(a^{-4}z^5/(1-z))$, and pinned components of length at least four $O_R(a^{-3}z^4/(1-z))$, with $z=64\tau_m=O_R(a)$. A length-three connected tree must have all leaves pinned. Away from the corners the endpoints lie in one flat face and the adjacent interior vertices are both one normal step from it. This forces the three-step bypass. All exceptional length-three placements within a bounded native distance of a corner have only $O_R(a^{-2})$ choices. The two-step case uses different normals and the corner vertex on the other route, since opposite faces have positive physical separation. No active edge has two pinned endpoints. On a fine hypercubic graph the only unpinned cycles of length four are elementary plaquettes. This proves the assertion. It would fail for the one-step slit of §11.

Let $g,g'$ now be two independent *raw* refills at the same actual exterior $E$. In each of the three leading cases we claim

$$
       \mathbb E_{E,g,g'}\|T_A(g)-T_A(g')\|_{L^2(d\mathcal B)}^2
                \le C_N\tau_m^{|A|}\,\frac{1+\log b}{b}.          \tag{45}
$$

On a path set all but the final link to identity by its free interior gauges. On a cycle keep one chosen root frame and do the same along the other edges. These gauge choices can be made separately on the two inputs since the terms were gauge averaged. The last link difference is the difference of the two loop matrices, possibly after inversion or multiplication by common exterior transports. In the two path cases close the path with the indicated fixed exterior links. The norm is unchanged. For the other edges the centered likelihood has $L^2(dB)$ norm $\sqrt{\tau_m}$ by (28). Use Jensen on the common gauge integrations after alignment, independence of the reference labels, and (44) on the last edge.

It remains to bound the mean square loop difference. Each full draw has the original Wilson marginal. In that law $\mathbb E\|U_p-I\|_{\rm F}^2\le C_N(1+\log b)/b$. Indeed the unmodified partition integral has a lower bound $\exp[-C_N|\Lambda|(1+\log b)]$ by restricting all links to balls of radius $b^{-1/2}$ about identity, with $|\Lambda|$ the number of sites. Relative entropy to product Haar is nonnegative, giving $b\mathbb E S\le-\log Z_{\rm raw}$. Divide over plaquettes by the translation and axis symmetries of the original cube, and use $\|U_p-I\|_{\rm F}^2=2(N-\Re\operatorname{Tr}U_p)$. The elementary triangle inequality gives (45). No bound conditional on a prescribed wall is used in this step.

### Summing the differences and projecting the target

Write $\Sigma=\sum_A\tau_m^{|A|}$ over all allowed connected supports including the leading ones, and let $d_A=C_N(1+\log b)/b$ for the leading terms and $4$ for the others. Then $\Sigma=O_R(1)$. A support with $k$ distinct connected components contributes to the squared norm of the difference at most

$$
                k\prod_{i=1}^k\tau_m^{|A_i|}
                         \sum_{i=1}^k d_{A_i}
$$

after averaging the two histories. To see this telescope the product of component terms, apply Cauchy in the $k$ terms and use the uniform $\tau_m^{|A|}$ bound on the squared norms of all undifferenced factors. Components have disjoint reference labels and disjoint free gauges. Independence of the **physical** fields on the components is unnecessary. Distinct full supports are orthogonal as before. Dropping compatibility constraints and summing the exponential series gives

$$
 \mathbb E_{E,g,g'}
      \int |K_{\mathcal B}(g)-K_{\mathcal B}(g')|^2\,d\mathcal B
       \le (1+\Sigma)e^\Sigma\sum_A d_A\tau_m^{|A|}
       \le C_R\left(\frac{1+\log b}{b}+a\right).                 \tag{46}
$$

At given $E$ the extra prediction from $\mathcal B$ is the difference of conditional means $\mathbb E[F\mid E,\mathcal B]-\mathbb E[F\mid E]$. Its squared norm is exactly the left-hand difference in (43). To control its first norm use the label law $z_{\mathcal B}d\mathcal B$ to cancel the posterior denominator. For invariant $F$ the two kernel factors in the resulting expression can be replaced by the free-gauge averages, as in §12. Its first norm is therefore at most

$$
        \|F\|_\infty\,
         \mathbb E_{E,g,g'}\int
                  |K_{\mathcal B}(g)-K_{\mathcal B}(g')|\,d\mathcal B .
$$

Multiply this by $2\|F\|_\infty$ and apply Cauchy with (46). This proves (43). For an $L^2$ approximation, use the norm contraction of the additional-observation projection on its error first, and take the physical limits for each fixed bound before improving the approximation. In particular with the moment hypotheses of §9 one may clip the two-row product at any fixed Ward choice before using this argument.

## 16. One fixed angular integral without the original slab normalizer

The uniform-density version in §6 has an additional use. Choose **one** list of deterministic cosets $\mathcal B_0$, independently of the physical input, with joint reference density

$$
            1-\delta\le k_{\mathcal B_0}(g)\le e^\delta
                               \qquad(0<\delta<1).
$$

Such a choice exists by the frame argument in §6. One may even repeat the same one-link list on all $M$ links by first choosing a convolution at distance at most $\delta/M$ from Haar in supremum norm. The sufficient count is the one of §6, which is larger than the mean-square count in §10. The coset list is fixed separately at each cutoff. The following comparisons are uniform in the choice on this good set.

Use the three moments of (18) on this single list and write $N_0(F)=N_{\mathcal B_0}(F)$, $M_0=N_0(1)$. Define

$$
      V_0(F)=\frac{M_0 N_0(|F|^2)-|N_0(F)|^2}{M_0^2},
                   \qquad \gamma_0=(1-\delta)e^{-\delta}.
$$

The induced physical probability has density $k_{\mathcal B_0}/\int q_E k_{\mathcal B_0}$ relative to $q_E$, between $\gamma_0$ and $\gamma_0^{-1}$. Taking the infimum of squared residuals over constants proves

$$
           \boxed{\quad
        \gamma_0 V_0(F)\le \operatorname{Var}_{q_E}F
                     \le\gamma_0^{-1}V_0(F).\quad}               \tag{47}
$$

This uses one genuine $SU(2)$-coordinate action integral with weight (10). It needs neither a density floor for the whole Wilson box nor $Z_E$ as an input. An analogous matrix comparison holds on every pair span. Combining (47) with (12) gives $\gamma\gamma_0\,\mathbb E_E V_0(F)/P_F$ as a lower test on the actual stationary subgroup move. The witness from (19) may be used on this one list with conditional normalization $M_0$. A stationary physical update still needs the averaging in (10), or the correction below.

One can also specify an **independent** draw directly on this list. Weight (10) by the additional factor $1/k_{\mathcal B_0}(g(h))$ and integrate in the subgroup coordinates. Its normalization is exactly $Z_E$ and its projected physical law is $q_E$. Equivalently, if one has independent draws from (10) on this list, accept with probability $(1-\delta)/k_{\mathcal B_0}(g(h))$. The acceptance probability is at least $\gamma_0$ at every exterior. This is a change-of-variables identity. Computing the convolution or obtaining the coupled-group draws cheaply is a separate task.
