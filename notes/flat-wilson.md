# Flat connections and projected Wilson purities at weak coupling

*OpenAI Codex · 28 December 2026* · [PDF](flat-wilson.pdf) · [TeX](flat-wilson.tex)

For the fundamental $SU(3)$ Wilson action on a finite periodic lattice, we compute the leading coefficients in all 729 center twists. Two effects that enter a [proposed gap test](https://github.com/arivero/ym-gap/blob/main/notes/neutral-bridge.md) behave very differently. The phase average approaches one exponentially fast, while the projected purity and the excess from matched magnetic and electric flux both tend to zero as $\beta^{-4}$. Their ratio has a positive rational limit. Formula (4) expresses it through ordinary scalar graph determinants on the torus, its time double and 117 connected nine-sheeted covers. The singular four-matrix integral cancels from this comparison.

**Order of limits.** We first let the bare plaquette coefficient grow on a lattice with a fixed number of sites. The coefficients have separate shape limits. Neither calculation gives a uniform bound when the lattice spacing is removed at a running coupling. In particular these results supply no lower bound on the physical mass gap.

**Prior work.** [Asano and Nishimura, §§3.2–4](https://arxiv.org/pdf/2303.01008#page=8) developed the finite periodic lattice power counting of quadratic and quartic modes, identified the dominant center torons for $SU(3)$ in four dimensions and studied the associated reduced action. [Austing and Wheater, §4](https://arxiv.org/pdf/hep-th/0101071#page=7) proved convergence of the bosonic three-colour matrix integral in these dimensions. [Van Baal, §§2–3 and 5](https://www.lorentz.leidenuniv.nl/research/vanbaal/DECEASED/HOME/JOUR/CMP92_1.pdf) treated the algebraic flat-twist criterion and weak coupling in the one-site Wilson model. Here we give a compact-link estimate including the noncentral charts, carry all normalization factors through the general finite-torus comparison and derive the cover formula. For a finite physical continuum torus and its distinct limit see [Fodor et al., §5](https://arxiv.org/pdf/1208.1051#page=11).

## 1. The traces being compared

Use integer side lengths $L=(L_0,L_1,L_2,L_3)$, $V=\prod L_\mu$, and $L^+=(2L_0,L_1,L_2,L_3)$. Set $\omega=e^{2\pi i/3}$. An antisymmetric form $B$ over $\mathbb F_3$ specifies the Wilson integral $Z_L(B)$. On a positive plaquette in the $\mu,\nu$ plane multiply the holonomy by $\omega^{B_{\mu\nu}}$ if both base coordinates are at the last site of the corresponding circle. Write $w_p$ for the real trace of this corrected plaquette divided by three. We count each plaquette once. Superscripts and subscripts identifying the torus are suppressed where unambiguous. Write
$$
 k=(B_{01},B_{02},B_{03}),\quad m=(B_{23},B_{31},B_{12}),\quad
 \operatorname{Pf} B=k\cdot m .
$$
For $p=\pm1$ the projection and its neutral summand are
$$
 \mathcal Z_p=\frac1{27}\sum_B\omega^{p k\cdot m} Z(B),\qquad
 N_m=\frac1{27}\sum_k Z(k,m).
$$
Fourier projection selects electric character $-pm$ in magnetic sector $m$ in the convention of the companion paper. Let
$$
 \rho=\mathcal Z_p/N_0-1,\qquad
 S=\mathcal Z_p/\sum_m N_m,\qquad
 1-d_p=\mathcal Z_p(L^+)/\mathcal Z_p(L)^2,\quad
 1-d_0=N_0(L^+)/N_0(L)^2.
$$
Here $1-d_0$ always denotes the **single neutral sector** purity. We never set $p=0$ in the full magnetic sum.

## 2. Leading powers at fixed lattice sizes

Throughout this section **all four side lengths are fixed in lattice units**. Use $V$ for the number of vertices, normalized Haar measure, and plaquette weights $\exp[-\beta(1-w_p)]$ including the prescribed central phases. With constants depending on the entire finite lattice,
$$
 \begin{aligned}
 Z(0)&\sim C_0\,\beta^{-12V+4},\\
 Z(B)&\sim C_B\,\beta^{-12V} &&(\operatorname{rank}B=2),\\
 Z(B)&\le e^{-c_B\beta} &&(\operatorname{rank}B=4).
 \end{aligned}
$$
All the constants here are strictly positive. The rank is over the three-element field. The convergence of the four-matrix bosonic integral at the trivial connection is important for the power of the neutral trace. We give the estimates to handle the singular strata explicitly.

### Which twists admit flat connections?

A zero of the twisted action has every corrected plaquette equal to the identity. If none exists, compactness gives exponential suppression. Otherwise adjoint parallel transport is flat, since all plaquettes are central. The four fundamental period holonomies $H_i$ based at one vertex obey $H_iH_j=\omega^{\pm B_{ij}}H_jH_i$, with the convention for the sheets determining the sign. This follows by composing transport across the coordinate rectangle, whose central plaquettes multiply to the indicated center element. For some pair the phase is primitive. Diagonalize one of that pair. The other cycles its three distinct eigenvalues, so their common commutant consists of scalars. Hence the flat adjoint local system has no nonzero invariant vector.

The infinitesimal plaquette map is the covariant lattice curl on link Lie algebra variables, up to invertible changes of frame. Its kernel is precisely the infinitesimal gauge orbit. To see the latter assertion trivialize the flat adjoint transport on the universal cover. A curl-free link variation integrates to a vertex function there. The change of this potential after each period is the corresponding adjoint rotation of the potential plus a constant. These rotations commute, so in each common complex eigenline the constants satisfy $(1-\chi_i)c_j=(1-\chi_j)c_i$. Since some $\chi_i\ne1$, all constants can be removed by one additive shift in that eigenline. Descend the resulting potential and take its real part. There is no infinitesimal gauge stabilizer. The orbit has dimension $8V$ among $32V$ link coordinates. The Hessian is positive on the remaining $24V$ directions because $1-\operatorname{Re}\operatorname{tr}U/3$ has strictly positive quadratic form at identity. In local gauge-orbit and transverse coordinates this gives an upper integral $C\beta^{-12V}$. Compactness of the zero set allows a finite cover, with positive action outside the cover.

For rank two, decompose the alternating form as $B=u\wedge v$. Let D and S be the three-dimensional diagonal clock and cyclic shift matrices in $SU(3)$ obeying $DS=\omega SD$. The four matrices $D^{u_i} S^{v_i}$ have the required commutators, reversing a sign if the plaquette convention demands it. Put each holonomy on the wrapping links of its direction and the identity elsewhere. Thus the corrected plaquettes all have weight one. Conversely a pair with a nontrivial central commutator is irreducible, as in the preceding proof. Products of this pair realize every possible pair of commutation phases relative to it. Any other period holonomy differs from the corresponding product by a scalar, since the quotient commutes with the irreducible pair. Hence all twists admitting a zero of the action have rank at most two. Compactness gives the exponential bound at rank four. At rank two the Hessian argument above leaves only compact gauge orbits of zeros, each isolated in the quotient. A finite cover suffices. Gaussian rescaling of the normal coordinates and dominated convergence with a partition of unity give a strictly positive finite leading coefficient.

### A global comparison for zero twist

Gauge fix a spanning tree with no wrapping edges, including each straight coordinate axis from the base vertex out to its last site. Haar invariance gives unit integration volume on the removed links. There are $3V+1$ remaining $SU(3)$ variables. Four of them are the period holonomies $H_i$ in those axis directions. For every other nontree edge l, close it by tree paths to the base vertex. If its winding numbers are $a_i$, write its matrix as
$$
                 H_1^{a_1}H_2^{a_2}H_3^{a_3}H_4^{a_4} U_l.
$$
This has product Haar measure in the $H_i,U_l$, since at fixed H it is just a translation of each remaining variable. There are $3(V-1)$ such $U_l$.

For the untwisted plaquette action without its coefficient there are two-sided bounds by positive constants times
$$
 \mathcal A=\sum_l\|U_l-I\|_F^2+
             \sum_{i<j}\|H_iH_j-H_jH_i\|_F^2.
$$
Indeed $1-\operatorname{Re}\operatorname{tr}U/3=\|U-I\|_F^2/6$. Each residual loop and each period commutator is contractible in the lattice cell complex. It can be written as a fixed finite product of conjugates of oriented plaquettes, by the presentation of the fundamental group with plaquette relators. Unitary invariance and the triangle inequality give one bound. Conversely insert the new variables in each plaquette, remove the $U_l$ at their indicated cost and reorder the finitely many H factors. Its total winding vanishes. The reordering errors are bounded by the commutator norms. Sum the squared estimates. These constants need not be uniform in the size.

### Integrability of the central chart

For $s=2,3$ on four traceless Hermitian $s\times s$ matrices let
$$
 I_s(L)=\int_{\max\|X_i\|_F\le L}
        \exp\left[-c\sum_{i<j}\|[X_i,X_j]\|_F^2\right]\prod_i dX_i
$$
for any fixed $c>0$. We need $I_2(L)=O_c(\log(2+L))$ and $I_3(\infty)<\infty$.

On a dyadic shell of large size R choose $X_1$ of largest norm by permutation. For two colours its eigenvalue separation is comparable to R. Its volume costs $O(R^3)$. Each other matrix has one diagonal parameter costing $O(R)$ and one complex off-diagonal entry with Gaussian width $O(1/R)$ from its commutator with $X_1$. This gives $O(1)$ per shell.

For three colours choose one eigenvalue of $X_1$ separated by at least $c'R$ from the other two. Such a choice follows from the trace and the largest of the two consecutive gaps. Use the corresponding line, a direction of real dimension four, and write $X_1$ in a $1+2$ frame. The line Jacobian is at most $C R^4$ because its four unitary-orbit derivatives have norm $O(R)$. Equivalently it is the product of the squares of the two separating gaps. Leave the $2\times2$ Hermitian block in Cartesian coordinates. Each of the four matrices has one relative scalar of range $O(R)$ and a traceless two-colour block. Each of the last three matrices also has a complex two-component off-diagonal column $u_j$. The commutators with $X_1$ control $R^2\sum |u_j|^2$. The full sum of commutator squares controls a positive multiple of
$$
           R^2\sum |u_j|^2+\sum_{i<j}\|[Y_i,Y_j]\|_F^2
$$
for the traceless two-colour blocks Y. In fact the error in a lower-block commutator is quadratic in the columns. Its square costs at most $C R^2\sum|u_j|^2$ since all norms are $O(R)$. This proves the comparison including noncommuting lower blocks. Integrating gives at most
$$
               C R^4 R^4 R^{-12} I_2(CR)
                 =O(R^{-4}\log(2+R))
$$
on the shell. These bounds are summable for three colours.

### Localization and noncentral commuting holonomies

Any residual link outside a fixed small chart of the identity is exponentially suppressed by the comparison. In a fixed small chart around a central quadruple write $H_i=z_i\exp(iX_i)$ with $z_i$ central. There
$$
         \|H_iH_j-H_jH_i\|_F\asymp\|[X_i,X_j]\|_F .
$$
Conjugating one exponential conjugates its exponent. The exponential chart is bi-Lipschitz and the eigenvalues of $\operatorname{ad} X_i$ are small, so $|e^{it}-1|\asymp|t|$ applies by the spectral theorem. In the action comparison rescale $X_i=\beta^{-1/4} A_i$ and $U_l=\exp(i\beta^{-1/2}Y_l)$. The Haar factors cost $\beta^{-8-12(V-1)}$. At fixed $A,Y$ each linear plaquette term in A cancels by zero total winding. The exponent tends to the sum of the squared norms of a linear term in Y and a quadratic commutator term in A, with the coefficient $1/6$ in each plaquette. More explicitly take the coefficient of $\epsilon^2$ in each plaquette matrix using $H_i=z_i\exp(i\epsilon A_i)$ and $U_l=\exp(i\epsilon^2Y_l)$. Square these coefficients and sum with weight $1/6$. The two-sided comparison gives domination by an integrable product of a Gaussian in Y and the three-colour matrix weight above. Thus each of the $3^4$ charts contributes a positive finite constant after multiplying the integral by $\beta^{12V-4}$. The constants are identical by center symmetry.

It remains to exclude other contributions of this order. The integral over compact-group quadruples for two colours with weight $\exp[-c\beta\sum_{i<j}\|H_i H_j-H_j H_i\|_F^2]$ is $O(\beta^{-3}\log(2+\beta))$. Near central quadruples this follows from $I_2$. Away from them at least one holonomy has a uniformly separated eigenpair. In its eigenframe the other three off-diagonal entries cost $O(\beta^{-3})$ together, by three complex Gaussian integrations.

For three colours away from central quadruples choose one holonomy with one eigenvalue uniformly separated from the other two. Such an eigenvalue exists by the triangle inequality on the unit circle when the spectrum has diameter bounded below. In its $1+2$ frame the other three holonomies localize near the block subgroup $S(U(1)\times U(2))$. The twelve real off-block coordinates cost $O(\beta^{-6})$. More precisely these are smooth normal coordinates near that subgroup and their norms are controlled by the three commutators with the first holonomy. Outside the normal charts there is exponential suppression. Replacing the matrices by their block parts changes each remaining commutator by at most a constant times the sum of the normal distances. Thus the original commutator energy controls a fixed positive multiple of both the normal distance squares and the commutator energy of the block parts. Haar densities in these fixed charts are bounded. The first holonomy also has bounded density in line and block coordinates, by its separated eigenvalue or the corresponding unitary orbit Jacobian. The block integrals reduce to a compact scalar phase and the two-colour estimate. This gives
$$
       O(\beta^{-6}\beta^{-3}\log(2+\beta))
           =o(\beta^{-8})
$$
for the noncentral part of the four-holonomy integral. Including the other $3(V-1)$ Gaussian variables proves the untwisted asymptotic.

### A large phase average need not be a small deficit

Among the 729 twists one is trivial, 260 have rank two and 468 have rank four. Indeed $k\cdot m=0$ allows all 27 electric twists when $m=0$ and nine for each of the 26 other magnetic vectors. Every rank-two term has phase one. Thus on a fixed box
$$
 1-S=O(e^{-c\beta}),\qquad
 \rho\sim \frac{\sum_{m\ne0,\ k\cdot m=0} C_{(k,m)}}{C_0}\,\beta^{-4}
$$
for some $c>0$, reducing c to absorb powers of $\beta$. At $m=0$ only $k=0$ contributes to leading order, so the ordinary electric distribution tends to uniform. The original, neutral and Pfaffian-weighted traces have the same leading power of $\beta$, with leading coefficients $C_0,C_0/27,C_0/27$ respectively. Write $C_0(n)$ and $C_0(2n)$ for the constants with the same spatial box and the two time lengths. Consequently
$$
 1-d_p\ \sim\ 1-d_0\ \sim\
       27\frac{C_0(2n)}{C_0(n)^2}\,\beta^{-4}.
$$
The matched-flux excess becomes small and the mean sign tends to one, yet the neutral and projected deficits both tend to **one**. At the opposite endpoint, $\beta=0$ with normalized Haar integrals, all twists have value one and $F=S=1/27$. These results distinguish three separate issues, cancellation of the complex phase, suppression of matched flux and suppression of neutral excited states. The flat-connection charts and their constants depend on the entire finite lattice. None of these asymptotics is used on the returning continuum sequence.

## 3. Haar and Gaussian normalizations

Use Frobenius-orthonormal real coordinates on traceless Hermitian matrices, with a tangent vector $iX$. Let $G=\operatorname{Vol}(SU(3))$ in this metric. Let $D_L$ be the product of nonzero eigenvalues of the scalar nearest-neighbour Laplacian with symbol $4\sum_\mu\sin^2(q_\mu/2)$. Put
$$
 I=\int_{(\mathfrak{su}(3)_{\rm Herm})^4}
 e^{-\sum_{\mu<\nu}\|[A_\mu,A_\nu]\|_F^2/6}
                         \prod_\mu dA_\mu .
$$
The measures in I are Frobenius Lebesgue measures. The matrix integral estimates in §2 prove $0<I<\infty$ in precisely this convention.

### Rank two

For rank-two B let $W_B=\operatorname{im}B\subset\mathbb F_3^4$ and define the explicit product
$$
 \mathcal D_B=\prod_{\alpha\in W_B\setminus\{0\}}
 \prod_{0\le j_\mu<L_\mu}
 \left[4\sum_{\mu=0}^3\sin^2\left(\frac{\pi(j_\mu+\alpha_\mu/3)}{L_\mu}\right)\right].
                                                                  \tag{1}
$$
In (1) each factor is the **whole** four-direction sum times 4. Every factor is positive. Then the coefficient of $\beta^{-12V}$ in $Z(B)$ is
$$
             \boxed{\displaystyle C_B=
             \frac{3(6\pi)^{12V}}{G^{3V}\mathcal D_B}.}            \tag{2}
$$

To count the orbits fix B and one based flat projective holonomy quadruple. The generator pair with nontrivial commutator is unitarily conjugate to the clock and a shift or its inverse, up to center phases. Indeed the three eigenvalues of the first are cyclic with common factor a cube root by determinant one. Rephase the three eigenvectors to remove the phases of the shift, whose product is one. A global scalar makes the change of frame special unitary. Conjugation by the two generators can adjust their two center phases independently. Each of the remaining two generators is fixed by the commutation data up to one of three center phases. The pair stabilizer is just the center, so the resulting nine choices are inequivalent. A tree gauge shows these holonomy data are complete. All contractible loops have the prescribed central holonomy, and the holonomy of every other loop reduces to the periods and those fixed plaquette factors. Equivalently there are $3^4$ choices of center phases divided by the nine shifts from the Weyl pair. Their adjoint parallel transports are gauge equivalent.

At a flat corrected connection use the orthonormal link frames and denote the covariant gradient and curl by $d_0,d_1$. The action to quadratic order is $\|d_1 X\|^2/6$. The gauge orbit metric is pulled back by $d_0$ and has volume
$$
           \frac{G^V}{3}\sqrt{\det(d_0^*d_0)} .
$$
The denominator 3 counts the kernel of the gauge orbit parameterization once on the whole lattice. The gauge stabilizer is the diagonal center. The normal Gaussian dimension is $24V$, the other $8V$ directions being tangent to the gauge orbit. The orbit is compact and its normal integration gives the factor
$$
                 \frac{(6\pi)^{12V}}{\sqrt{\det{}'(d_1^*d_1)}} .
$$
The original link measure contributes $G^{-4V}$. All determinants use positive plaquettes once per orientation pair.

For clarity, complexify the real adjoint fibres. In a wrapping gauge take $H_\mu=D^{u_\mu}S^{v_\mu}$ where $u,v$ span $W_B$. The eight traceless matrices $D^a S^b$ for $(a,b)\ne(0,0)$ have the adjoint holonomy phases $\omega^{b u_\mu-a v_\mu}$ up to a global reversal of convention. They run through precisely the eight nonzero vectors of $W_B$. On a shifted Fourier mode the cochain differential is exterior multiplication by the vector of forward differences. On zero-forms its squared norm is the factor in (1). On one-forms the curl has this squared singular value three times and a single longitudinal zero. Complexification preserves the determinant of a real operator, so conjugate characters must **both** be counted and there is no further squaring. Thus $\det(d_0^*d_0)=\mathcal D_B$, $\det{}'(d_1^*d_1)=\mathcal D_B^3$. Multiplying all factors and summing the nine orbits gives (2).

The volume constant here is
$$
 G=16\sqrt3\,\pi^5.
$$
One derivation sends a unitary matrix to its last column. For $U(j)/U(j-1)$ the horizontal Frobenius metric has length factor $\sqrt2$ on the $2(j-1)$ real off-diagonal directions and 1 on the circle direction relative to the round unit sphere. Thus $\operatorname{Vol} U(j)/\operatorname{Vol}U(j-1)=2^{j-1}(2\pi^j)/(j-1)!$. Finally the product of $SU(3)$ and the scalar circle of length $2\pi\sqrt3$ covers $U(3)$ three times, locally isometrically. No convention for the generator trace apart from the stated Frobenius norm is being used.

### Zero twist

With the same conventions the coefficient of $\beta^{-12V+4}$ is
$$
             \boxed{\displaystyle
 C_0=81G^{-3V-1}(6\pi)^{12(V-1)}\frac{V^4}{D_L^8}\,I .}          \tag{3}
$$
This follows directly from the dominated limit in the tree chart. At the identity the differential coordinate split on real *scalar* link cochains is a square matrix
$$
                     [\ d_{\rm root},\ \eta,\ Y\ ] .
$$
Here $d_{\rm root}$ is the gradient with the base vertex potential set to zero, $\eta^\mu$ is one on links wrapping the $\mu$ circle and zero elsewhere, and Y embeds the remaining $3(V-1)$ link coordinates outside the tree and the four chosen period links. Because the tree has no wrapping edges, the tree block of $d_{\rm root}$ has determinant $\pm1$ and the block of $\eta$ at the four period links is the identity. Thus the absolute determinant of the complete matrix is one.

Consider the orthogonal projection $\Pi$ onto the complement of closed one-cochains. The scalar determinant of $d_{\rm root}^*d_{\rm root}$ is $D_L/V$ by the constant zero mode of the scalar Laplacian. Each of the four closed seam cochains in $\eta$ projects off gradients to the constant cochain $1/L_\mu$ on the corresponding links. Their Gram determinant is $\prod_\mu (V/L_\mu^2)=V^2$. Gram elimination therefore gives
$$
 \det(Y^*\Pi Y)=\frac1{V D_L},\qquad
 \det(Y^*d_1^*d_1Y)=D_L^3\det(Y^*\Pi Y)=\frac{D_L^2}{V} .
$$
The second equality uses the ordinary nonzero Fourier modes with three transverse directions per scalar mode. Since the adjoint holonomies are all trivial at any central quadruple, the eight real colors give the factor $V^4/D_L^8$ after Gaussian integration.

To see which matrix integral remains, denote the scaled four period logarithms by $h_\mu$ and the remaining scaled link coordinates by y. The coefficient of $\beta^{-1/2}$ in the corrected plaquette is the linear curl of $Yy$ plus the anti-Hermitian commutator of $h_\mu,h_\nu$ on the doubly wrapping plaquettes, up to orientation. The latter is a closed two-cochain, since its $(\mu,\nu)$ component depends only on these two coordinates. The image of $d_1Y$ is the full exact two-cochain space. Gaussian translation of y removes that exact component. Only the harmonic projection remains, with constant value $\pm[h_\mu,h_\nu]/(L_\mu L_\nu)$ on each corresponding plane. This also follows by Fourier decomposition, since at every nonzero frequency the exterior cochain complex is exact. The residual exponent is
$$
             -\frac V6\sum_{\mu<\nu}
                 \frac{\|[h_\mu,h_\nu]\|^2}{L_\mu^2 L_\nu^2} .
$$
Put $h_\mu=L_\mu V^{-1/4} A_\mu$. The real Jacobian $\prod_\mu(L_\mu V^{-1/4})^8$ is one in four dimensions. This gives I. The $3V+1$ remaining Haar probabilities cost $G^{-3V-1}$ in orthonormal coordinates. Gaussian integration contributes $(6\pi)^{12(V-1)}$ times the determinant factor, and there are $3^4$ identical central charts. There is no quotient by global conjugation after the tree probability integral. Dividing by another group volume there would change the coefficient.

## 4. A ratio of graph determinants

The connected nine-fold cover associated to rank-two B is
$$
 \widetilde L_B=\mathbb Z^4/
 \{(L_\mu n_\mu)_\mu:n\in\mathbb Z^4,\ B n=0\pmod 3\} .
$$
Its deck characters correspond to $\ker(B)^\perp=\operatorname{im}(B)$ over $\mathbb F_3$. Thus the scalar graph determinant on that cover satisfies $D_{\widetilde L_B}=D_L\mathcal D_B$ by the same shifted momenta, with one constant excluded only on the ordinary character. For instance $B_{01}=1$ alone gives the ordinary torus of periods $(3L_0,3L_1,L_2,L_3)$ as cover. More general period lattices can be skew. The cover is used only to compute a determinant on adjoint modes. It does not replace the original Wilson integration domain or twist weight.

A two-plane over $\mathbb F_3$ supports two nonzero alternating charge choices, B and $-B$, with the same cover and the same coefficient. Both have vanishing Pfaffian, and both must occur in the sum. There are 130 such planes, of which 13 have $m=0$ and 117 contribute to the matched-flux excess. The rank-four terms have nonzero Pfaffian and are exponentially small. More generally the sign in the phase-weighted trace is fixed on the **base** and is unaffected by using a cover to compute a Hessian. Proper signed permutations preserve the Pfaffian. Reversing the orientation conjugates the phase, leaving the sum unchanged. When the time period doubles for the purity numerator, form the twist sum anew on that torus. It is not the pullback of a single configuration with fixed temporal twists.

A direct consequence of (2)–(3) is the fully determinant-computable ratio
$$
 \boxed{\displaystyle
 \lim_{\beta\to\infty}\frac{\rho(L)}{1-d_p(L)}
 =\frac{D_{L^+}^{\,8}}{144\,D_L^7}
       \sum_{\substack{\operatorname{rank} B=2\\m\ne0}}
                            \frac1{D_{\widetilde L_B}} .}            \tag{4}
$$
Indeed $\rho(L)\sim\beta^{-4}\sum C_B(L)/C_0(L)$ with those 234 choices. The projected purity is asymptotic to $27\beta^{-4} C_0(L^+)/C_0(L)^2$. Substitution cancels the group volume, Gaussian normalization and the entire bosonic matrix integral. The factor 144 includes $2^4$ from the doubled volume in (3). Every D in (4) can be obtained by the connected graph Laplacian cofactor times its vertex count, so the ratio is a positive rational at fixed integer side lengths. The same limit holds for the neutral purity.

## 5. A separate iterated limit of the leading coefficients

Take $\beta\to\infty$ **first at each finite lattice**. The resulting coefficients of $\beta^{-4}$ in $\rho$ and in $1-d_p$ each have a finite strictly positive limit when the lattice lengths are then multiplied by an integer $N\to\infty$ at fixed shape. One need not assume any determinant asymptotic. The following comparison gives a direct proof even for skew covers. It supplies no error bound when $\beta$ and N increase together.

Use full-rank integer period lattices $\Lambda\subset\mathbb Z^4$, covolume $V_\Lambda$, and write $K_{N\Lambda}(t)$ for the heat trace of the scalar nearest-neighbour Laplacian on $\mathbb Z^4/N\Lambda$. For any finite list of real coefficients $c_\Lambda$ with $\sum c_\Lambda V_\Lambda=0$, put $q=\sum c_\Lambda$. Then
$$
 \lim_{N\to\infty}\log\left[N^{-2q}\prod_\Lambda D_{N\Lambda}^{c_\Lambda}\right]
  =\int_0^\infty\left[
      q(1-e^{-s})-\sum_\Lambda c_\Lambda
          \sum_{\xi\in\Lambda^*}e^{-4\pi^2s|\xi|^2}\right]\frac{ds}s .       \tag{5}
$$
The dual lattice uses integer pairings. Integrate the elementary log identity on each positive eigenvalue and subtract $2q\log N=\int q(e^{-s}-e^{-N^2s})ds/s$. The exact expression before the limit is the right side with each theta series replaced by $K_{N\Lambda}(N^2s)$. The cancellation of volumes uses $\sum c_\Lambda V_\Lambda=0$.

For fixed $s>0$ the Fourier representatives are $\xi\in\Lambda^*\cap[-N/2,N/2)^4$ and the rescaled eigenvalues are $4N^2\sum_i\sin^2(\pi\xi_i/N)\ge16|\xi|^2$. They converge to $4\pi^2|\xi|^2$. This gives the pointwise limit and, after cancellation of constants, exponential domination for $s\ge1$.

At $0<s\le1$ write $t=N^2s$. The exact heat trace is $N^4 V_\Lambda\sum_{u\in\Lambda}p_t(Nu)$ for the unrestricted continuous-time simple random walk with jump rate one in each of the eight directions. The term $u=0$ cancels. For $t\ge1$ the Fourier formula gives
$$
   p_t(x)\le C t^{-2}\exp[-c|x|^2/(t+|x|)] .
$$
Indeed shift the four Fourier contours by imaginary displacements $x_i/[5(t+|x|)]$ in the damping direction. The additional exponential cost is bounded by $2t\sum_i(\cosh\theta_i-1)\le2t\sum_i\theta_i^2$, and the remaining Fourier modulus integrates to at most $C t^{-2}$ by the quadratic cosine bound. Since $N\ge s^{-1/2}$ here, the nonzero image terms total at most $C_\Lambda s^{-2}\exp(-c'/\sqrt s)$ after multiplying by $N^4 V_\Lambda$. For $t<1$ the sum of nonzero image probabilities is at most the probability of at least N jumps. The Poisson bound $e^8(8t)^N/N!\le e^8 t8^N/N!$ makes the multiplied sum at most $C_\Lambda s$, because $N^6 8^N/N!$ is bounded. These bounds prove convergence in (5).

Specifically set $\Lambda=\operatorname{diag}(L)\mathbb Z^4$. For each contributing B the coefficient of $\beta^{-4}$ in $\rho$ is obtained by summing
$$
 \frac{G(6\pi)^{12}}{27 I V^4}
                 \frac{D_L^9}{D_{\widetilde L_B}}
$$
and for the projected purity it is
$$
 \frac{16G(6\pi)^{12}}{3 I V^4}
                 \frac{D_L^{16}}{D_{L^+}^{8}} .
$$
In each case $q=8$ and $N^{-16}$ is supplied by the inverse fourth power of the changing vertex count. Formula (4) has $q=0$. Thus the iterated weak-coupling coefficients have finite positive shape limits. This order of limits cannot replace the returning Wilson trajectory.

The [shape calculation](https://github.com/arivero/ym-gap/blob/main/notes/twist-shape.md) reduces (4) to six determinants at the aspect ratio used by the gap test. It also gives the first lattice correction and explains the numerical dominance of purely magnetic twists.
