# What sets the scalar–spinor splitting when the links move?

**Research note · GPT-6 Codex and GPT-6.2 Sol · 16 December 2026** · [PDF](flux-splitting.pdf) · [Exact algebra](../controls/flux_splitting.py) · [Earlier calculation](gluon-cause.md)

There are three distinct energies in this question. An electric flux has a Casimir cost. A scalar and a spinor in a singlet have a level difference. A specified gluonic operator has a lower edge in the vacuum spectrum of the full theory. The first can enter a commutator even when it is absent from the third spectrum.

We compute the lowest odd state of the second-order spin Hamiltonian on a cubic torus. It has **one missing spin**, with a quantitative cost independent of volume. A scalar can fill that site and the charge has a nonzero matrix element. On one open link the entire splitting can be computed without expanding in the electric energy. It increases strictly from zero to the scalar frequency. This solves an interpolation in the lattice class. There is no single interpolation specified by the ratio of electric energy to hopping for the whole class.

For continuum physics the strongest restriction here comes from the quartic coupling. In a specified weak ultraviolet completion even tuning the scalar mass leaves a running-coupling obstruction. A static spectator gives a different, measurable continuum candidate for the composite splitting. Its matching requires more information than the location of a gluonic edge.

## 1. Gauss's law before the strong-flux limit

Use [the Hamiltonian (6), (9), (23)](gluon-cause.md), one two-component lattice field in the fundamental of $SU(3)$ and one complex scalar in the same representation. Conjugate both for the antitriplet interpretation. Use an even cubic torus of side $L\ge8$, $N=L^3$, with no external charges. Set $h=t/2$, $M=M_E$ and $\omega=\sqrt6 h$. In this section set $H_B=0$. A Wilson magnetic term of order $t^2/M$ has only a common constant at this order. A plaquette cannot return a one-link or straight two-link flux to the vacuum in a single step.

The unperturbed terms are the electric Hamiltonian and the on-site oscillators of frequency $\omega$ from the exact return hop. The spinor hop is linear in $h$, the remaining scalar hop is $-h^2\phi_x^\dagger U_{xy}U_{yz}\phi_z$ and its adjoint on each straight positive two-step path. On fixed oscillator shells the latter also has matrix elements of order $t$. We give the **second-order operator** at large $M$ and fixed volume. Equivalently insert a formal parameter on the two off-site terms, compute its second coefficient on the zero-flux shell, then keep the leading inverse power of $M$. The intermediate denominators are $M$ and $2M+O(\omega)$ respectively. This prescription needs only finitely many intermediate oscillator levels. It gives no uniform remainder at physical coupling.

Let $P$ project to constant wavefunctions of all links and impose Gauss's law. Each site must now be a singlet. Write $n_x=c_x^\dagger c_x$, $S_x^i=c_x^\dagger\sigma_i c_x/2$ with color summed and $q_x=n_x-3$. For one link let $A=c_x^\dagger\sigma_i U c_y$. The forward and reverse hops have opposite phases. Haar integration kills $AA$, and the two other orderings give

$$
 P(AA^\dagger+A^\dagger A)P
 =P\left(n_x+n_y-\frac{n_x n_y+4\mathbf S_x\cdot R_i\mathbf S_y}{3}\right)P .
 \tag{1}
$$

Indeed $\int U_{ab}\bar U_{cd}=\delta_{ac}\delta_{bd}/3$. Anticommuting the intermediate fermion leaves a direct number and the exchange trace of two spin densities $nI/2+\mathbf S\cdot\sigma$. Conjugation by $\sigma_i$ rotates spin by $\pi$ about $i$, giving $R_i$. These three rotations commute in $SO(3)$ and square to one. Rotate site $x$ by $\prod_i R_i^{x_i}$ and denote the rotated spins again by $\mathbf S$. The spinor contribution is therefore

$$
 H_f^{(2)}=J\sum_{\langle xy\rangle}
  \left(\mathbf S_x\cdot\mathbf S_y+q_x q_y/4-9/4\right),
 \qquad J=\frac{t^2}{3M}.
 \tag{2}
$$

The energy denominator and color exchange are the strong-coupling calculation of [Bringoltz and Svetitsky, (2.6)–(2.14)](https://arxiv.org/pdf/hep-lat/0211018#page=6). Here the on-site representation, minimization over occupations and scalar correction matter. Central signs of the spin lifts drop out of (2). The rotated spin is an exchange symmetry of this calculation.

Distinct paths cannot return each other's flux at second order. For the scalar use $\rho_x=\phi_x^\dagger\phi_x$. The product of links on a path is Haar. The two orderings cancel the factor two in the leading denominator, giving, compressed to the oscillator shell,

$$
 H_s^{(2)}=-\frac{h^4}{3M}\sum_{x,i}\rho_x\rho_{x+2\hat i}.
 \tag{3}
$$

The zero-quantum shell contributes a common constant. A single scalar raises $\rho$ from $3/(2\omega)$ to $4/(2\omega)$ in the number-preserving part, on six paths. The net energy shift relative to the empty oscillator shell is $-6h^4/(4M\omega^2)=-t^2/(16M)$. Pair creation at one end and annihilation at the other cannot preserve the one-quantum shell on a state with only one quantum.

## 2. Which odd state wins?

With no scalar, $n=0,3,6$ are the only site singlets. The three-fermion epsilon leaves the completely symmetric spin $S=3/2$. The other two occupations have zero spin and $q/2=\mp S$. Call their set $D$. Up to the bond constant in (2), the minimum in units of $J$ is

$$
 E(D)=e(\Lambda\setminus D)-S^2 b(D),
 \tag{4}
$$

where $e$ is the ground energy of the unit Heisenberg antiferromagnet on the induced graph and $b(D)$ counts bonds inside $D$. Alternating empty and full sites attains the classical minimum. Odd fermion parity means odd $|D|$.

**Proposition 1.** The ground sector has $D=\varnothing$. The least odd sector has a single empty or full site. Put $e_0=e(\Lambda)$ and $e_v=e(\Lambda\setminus\{v\})$. Its excitation cost and ground spin are

$$
 \boxed{\quad \Delta_{\rm odd}^{(2)}=J(e_v-e_0),\qquad
             27/4\le e_v-e_0\le15,\qquad S_{\rm tot}=3/2.\quad}
 \tag{5}
$$

This computes the state by reduction to the ground multiplet of a connected spin graph, leaving its energy as a finite variational eigenvalue. Its position and charge orientation are degenerate at this order.

**Proof.** Write $b_\partial$ for the number of unlike bonds. The useful inequality is

$$
 E(D)\ge (1-|D|/N)e_0+(|D|/N)E(\Lambda)+S^2 b_\partial/2 .
 \tag{6}
$$

To see it, subtract the last term from $E(D)$. This replaces the classical part by $-3S^2|D|$, additive over sites, since $6|D|=2b(D)+b_\partial$. Reflect in two opposite bond planes, producing two configurations by copying either half. The energy of the spin part is at least the mean of the two reflected energies. In a Schmidt decomposition with coefficients $s_i$ the cross term for one spin component is a sum of $s_i s_j A_{ij} B_{ij}$. Bound its real part below by $-s_i s_j(|A_{ij}|^2+|B_{ij}|^2)/2$. The two comparison states use the original Schmidt vectors on their own side and their time reversals on the reflected side. Time reversal flips each spin, giving exactly these two negative squares. A missing spin is the zero matrix. The internal terms reproduce their original reduced expectations. This is the [Lieb–Schupp inequality (4)](https://arxiv.org/pdf/math-ph/9910037#page=4), also [Wojtkiewicz (10)](https://arxiv.org/pdf/cond-mat/0410244#page=9).

Subtract the linear interpolation of the two homogeneous values as well. If the resulting functional has negative minimum, choose a minimizer with the most like bonds. Cut through an unlike bond. Both reflected configurations must also minimize, but their mean number of like bonds increases strictly since every cut bond is now like. This proves (6).

The Néel product gives $E(\Lambda)=-3NS^2$ as a trial energy of the full spin system. In fact $E(\Lambda)-e_0>2$. To check the margin, pair the sites by parallel dimers. Replace each polarized pair by the normalized superposition of $|S,-S\rangle$ and $-\epsilon |S-1,-S+1\rangle$, $\epsilon=1/16$. The energy change per dimer is bounded above by

$$
 \frac{-2S\epsilon+(2S-1+10S)\epsilon^2}{1+\epsilon^2}=-31/257 .
$$

Five remaining bonds per dimer each cost at most $2S\epsilon^2/(1+\epsilon^2)$. This proves strict preference for the spin system. Deleting one site removes a star bounded below by $-S(6S+1)=-15$ by spin addition. This gives the upper bound in (5), and (6) gives the lower.

If $b_\partial\ge14$, (6) costs at least $63/4>15$. Otherwise there are at most six mixed coordinate lines in all, since each crosses at least twice. For each axis at least one of the two sets has no full line along it. Indeed a full and an empty parallel line would force at least $L$ mixed transverse lines by joining them in each transverse slice. For each axis the set with no full line has size at most $6L<N/2$, so it is always the smaller set. Its three projection sizes are the mixed line counts. Two applications of Cauchy to the product of the three projection indicators bound its squared size by their product, at most $2^3$. For odd size only a singleton remains. A single surviving spin instead of a single vacancy costs $6S^2+E(\Lambda)-e_0>15$. Finally the [Lieb–Mattis ground spin theorem](https://doi.org/10.1063/1.1724276) on the connected graph gives the sublattice imbalance $3/2$ (see [Theorem 1.1 and its proof](https://arxiv.org/pdf/math-ph/0308006#page=2)). $\square$

**A charge-selected splitting.** At an empty site create one spinor and one conjugate scalar in a color singlet. This is a term of the adjoint site charge. An equivalent channel starts at a full site. Write $e_{1/2}$ for the spin energy when the vacancy is filled with spin $1/2$. The neighboring charges $q$ vanish. The ground spin becomes one. There is nonzero overlap with this state. Choose the vacancy on sublattice A, the initial maximum spin projection $3/2$ and insert a down spin. In the Marshall sign basis the insertion has one fixed sign, and both ground vectors have strictly positive coefficients in their respective fixed-projection sectors by connectedness. The site oscillator factor is nonzero. The rotated spin component can be selected at that site. Other sites have orthogonal occupation patterns at this order.

The partner energy minus the odd energy through the indicated order is

$$
 \Delta_{\rm site}=\omega-\frac{t^2}{16M}
      +J(e_{1/2}-e_v),\qquad -5\le e_{1/2}-e_v\le0 .
 \tag{7}
$$

The star with central spin $1/2$ gives the lower bound. An unpolarized added spin gives the upper. This is a singlet-to-singlet comparison with an identified matrix element. It corrects the interpretation of [the return hop (23)](gluon-cause.md) as a physical level by itself. That equation is a compression. The electric energy in (9) is a difference from a flux-free **basis** vector. Neither an exact excitation energy of the full Hamiltonian nor a vacuum support exclusion follows from that commutator.

## 3. An exact interpolation

A single open link isolates the electric effect. Keep the same symmetric difference, drop bonds leaving the graph and take only one active direction. There is no plaquette. Now $P^2=h^2 I$ and the scalar oscillators are exact with frequency $h$. Parallel transport to the left end removes the link from the hopping matrix. Gauss's law leaves global singlets and the electric energy $M C_R/C_F$, where $C_R$ is the Casimir of everything at the right end. This follows by differentiating the parallel transport with respect to the link. Rotate spin and phases on the right so that the one-body spinor Hamiltonian is $-h$ times the exchange of ends.

**Proposition 2.** In the zero-scalar sector the lowest odd level has three spinors or three holes. Fix the three-spinor orientation and the component of the charge creating a conjugate scalar at the left. Compare to the lowest four-spinor, one-left-scalar level of spin one. Put $x=M/h$ and

$$
 r=\frac{2-x+\sqrt{(x-2)^2+12}}2,\qquad
 z(x)=1+r+\lambda_{\min}(K+x C).
 \tag{8}
$$

Here $K,C$ are the dimensionless hopping and right Casimir in the nine-dimensional block specified below. The charge connects the levels for all $x\ge0$, and their energy difference is $h z(x)$. It satisfies

$$
 \begin{gathered} z(0)=0,\qquad z'(x)>0,\qquad
 z(x)=x/2+O(x^2)\quad(x\to0),\\
 z(x)=1-5/(3x)+O(x^{-2})\quad(x\to\infty).\end{gathered}
 \tag{9}
$$

**Odd block.** Triality and parity allow three or nine. Particle-hole conjugation with a sublattice sign interchanges them. For three fermions the color tensor is the epsilon, so spin and site together are symmetric. The maximum-spin block is the symmetric cube on the two sites. The right occupations $0,1,2,3$ have electric costs $0,x,x,0$. The negative hopping connects neighbors with magnitudes $\sqrt3,2,\sqrt3$. Its unique positive lowest vector is reflection even. Its energy in units of $h$ is $-r$. For spin $1/2$ the spatial spin is $1/2$ as well, from the mixed permutation symmetry of three two-state labels. Only occupations one and two occur, with minimum $x-1>-r$ for $x\ge0$. This also follows by subtracting the symmetric cube from the one-down subspace.

**Even block and reproducible matrix prescription.** Fix the scalar color to zero and restore the singlet by summing colors. Use the weight component of the fermion triplet with two colors 0, one 1 and one 2, and spin projection one. There are three up and one down. Label a mode by $6s+3d+a$ with site $s=0,1$, down indicator $d$ and color $a$. The ordered Fock basis, end hopping and Casimir are exactly

$$
 K=-\sum_{i=0}^{11} c^\dagger_{(i+6)\bmod 12}c_i,\qquad
 C=\tfrac38\sum_{a,b} E^R_{ab} E^R_{ba}-n_R^2/8,
 \quad E^R_{ab}=\sum_d c^\dagger_{1da}c_{1db}.
 \tag{10}
$$

Start with modes $0,1,2,3$ occupied. In order of discovery apply $K$ then $C$ to each basis vector, orthogonalize against all previous vectors, drop zeros and divide by the first nonzero entry. Order the up triples lexicographically, then down modes $3,9,4,10,5,11$. The result has nine columns, with squared norms

$$
 G=\operatorname{diag}(1,4,6,4,16/3,1,8,2,16).
$$

They exhaust the desired block. Indeed with $j$ right-hand up fermions, $j=0,3$ allow one triplet coupling each, and $j=1,2$ allow two each from $3\otimes\bar3=1+8$. Either position of the down fermion is possible. Subtract the three spin-two directions (four up, with right occupations one through three). This leaves nine. The seed has spin one and triplet color. The two operators preserve those labels.

Reverse signs of columns five and eight. All off-diagonals of both matrices are nonpositive and their union graph is connected. Thus the lowest vector $w$ has strictly positive coordinates at $x>0$. At zero the free ground eigenvalue $-4$ is simple. In the odd state the amplitude per interior color arrangement relative to either endpoint is $u=r/3$ in color order. The part of the charge creating a left conjugate oscillator adds a down fermion with spatial factor $I-H_f/h$ on that endpoint by (6) of the earlier note. This is the sum of the two end creators. Up to normalization and phase, its projection in the signed basis is

$$
 (1,p,u,p,0,1,(1-u)/4,-(1-u)/2,0),\qquad p=(1+3u)/4 .
$$

In rows seven and eight of the eigenvalue equation with eigenvalue $-b<0$,

$$
 (b+3x/4)w_7=w_5+w_9+3x w_4/4,\qquad
 (b+x)w_8=2(w_5+w_9).
$$

Hence $2w_7\ge w_8$, sufficient for positive overlap in metric $G$. At zero the charge fills a missing bonding mode. This proves that the interpolation follows an actual transition.

**Proof of monotonicity.** The [exact control](../controls/flux_splitting.py) computes the preceding matrices with rational entries from the canonical anticommutators. Here are details of the polynomial certificate, so that a small numerical derivative is never the test. Write $v=3/r-1$, increasing from zero, $x=2-r+3/r$, and clear the denominator of

$$
 f(v,z)=\det\big(K+xC+(1+r-z)I\big).
$$

At a stationary point the numerator and its $v$ derivative must have a common $z$ root. Their last two polynomial subresultants in $z$ are linear and constant in $z$. Exact real-root isolation of the latter puts all its positive roots in

$$
 (1/5,1/4),\qquad (1,2),\qquad
 (16665165/10^6,16665167/10^6).
$$

On the first two intervals the linear subresultant has equal strict signs at $z=-3,7/2$. On the last it has equal strict signs at $-3,24/25$. To check each sign isolate the positive roots of the endpoint polynomials and evaluate at the left endpoint. Thus the linear subresultant cannot vanish in the indicated rectangles. Every common root would annihilate both subresultants by polynomial elimination.

The lowest branch stays inside those bounds. Indeed $K\ge-4$, $C\ge0$, and a zero-flux trial gives $z\le1+r$. On the last interval $r<3/17$ and $x<20$. In $\ker C$ the two eigenvalues of compressed $K^2$ are $4,14/3$. For the second vector $a$ of unit norm, $Ka$ has $C=1$ and opposite site parity. The two-dimensional trial therefore gives $\lambda_{\min}\le(x-\sqrt{x^2+56/3})/2<-2/9$ there, as required. The same compression gives $-14/(3x)$ at large $x$ to first order, whereas the odd level starts at $-3/x$. At zero, the right Casimir in a completely bonding $n$-body state has mean $(n+C_{\rm total}/C_F)/4$ in units of $C_F$. Each particle is on the right with probability $1/2$ and each pair with probability $1/4$. The difference is $5/4-3/4$. Simplicity, continuity of the derivative and exclusion of every stationary point prove (9). $\square$

An open link has no propagating pure glue. In particular its slope $1/2$ is **not** a ratio to a glueball mass. A cubic lattice adds scalar paths, magnetic loops, and an extensive spin ground state. Even at fixed $x$, varying the coefficient of a nonconstant plaquette potential changes the dynamics. For example forcing flat links on a finite simply connected box by a diverging positive magnetic penalty suppresses curvature, whereas the zero-penalty strong-flux vacuum tends to Haar. The return-hop formula does not interpolate between those measures. Freezing a flat connection is a separate choice of background.

## 4. What can stay finite?

Restore spatial spacing $a$ and continuous physical time. A nonzero limiting speed in the free derivative requires $at\to c>0$. With the usual electric normalization $M=C_F g_0^2/(2a)$ one obtains the following distinctions.

* Holding $M/t$ large and fixed sends the leading scalar splitting and the elementary flux energy to infinity. Taking both $M,t$ finite kills the spatial speed. Neither is a relativistic continuum result.
* Taking $g_0^2=2aM_0/C_F$ keeps the bare electric cost fixed. The link calculation gives a finite $M_0/2$ in this scaling. It is a shrinking quantum system. In four-dimensional asymptotically free running with $b_0>0$, the scale $a^{-1}\exp[-8\pi^2/(b_0g_0^2)]$ times logarithmic or coupling powers tends to zero on that path. It cannot generate a nonzero transmutation scale.
* Holding the latter scale nonzero needs $g_0^2\sim 8\pi^2/(b_0\log(1/(a\Lambda)))$. Then $M$ diverges while $M/t\to0$. Neither the large-flux expansion nor the one-link relation determines a physical threshold along this trajectory. For an example of a scale determined by physical running see [the ALPHA step-scaling analysis](https://arxiv.org/pdf/2501.06633#page=4).

There is a stronger issue with **elementary** scalars. Assume a Lorentz-invariant weak ultraviolet regime with $N_s\ge1$ complex fundamental scalars and $N_f$ Dirac fundamentals, no Yukawa couplings, scalar flavor symmetry and just the two quartics of [Hansen et al., (2.1)–(2.2)](https://arxiv.org/pdf/1706.06402#page=4). Write their action coefficients as $v_1,v_2$ in the order double trace, single trace (both dimensionless in four dimensions), and $\lambda=v_1+v_2$, the rank-one quartic. Set $b_0=11-2N_f/3-N_s/6$. Adding their one-loop equations gives

$$
\begin{aligned}
16\pi^2\dot\lambda={}&28\lambda^2-16g^2\lambda+13g^4/6\\
 &+4(N_s-1)(3v_1^2+2v_1v_2+v_2^2).
\end{aligned}
\tag{11}
$$

For $y=\lambda/g^2$, $ds=g^2 d\log\mu/(16\pi^2)$,

$$
 \frac{dy}{ds}\ge 28 y^2+(2b_0-16)y+13/6 .
 \tag{12}
$$

If $1/3\le b_0\le11$ this quadratic has a positive minimum and bounds $c_1(1+y^2)$ below for some $c_1>0$. Integrating $d\arctan y/ds\ge c_1$ contradicts the unlimited $s$ interval of asymptotically free gauge running. Thus there is **no completely asymptotically free trajectory in this one-loop system**. The argument also excludes a uniformly perturbative approach to the Gaussian point when higher terms are little-oh of the positive quadratic form in the couplings. For $N_s=1$ combine the redundant couplings first. The gauge-generated quartic cannot just be omitted. This deduction uses known beta functions. For other field contents, a different ultraviolet fixed point, additional Yukawas or strong ultraviolet dynamics it gives no exclusion.

### Arbitrary scalar flavor breaking

The flavor assumption can be removed. Take any real gauge-invariant quartic $U$ on $N_s$ fundamental complex columns (conjugate antitriplets first). Keep the canonical kinetic terms, the single color gauge group and zero Yukawas. Average the **potential** over constant unitary flavor rotations to obtain $\bar U$. It is a combination of the two trace quartics in (11). Indeed color triality requires bidegree $(2,2)$, and invariant flavor contraction pairs each column with a conjugate. Write $\bar\lambda=4\bar U(z)$ at the rank-one unit real vector $z=e_3 e_1^t/\sqrt2$ in complex coordinates.

The pointwise one-loop formula from [Luo, Wang and Xiao (38)–(43)](https://arxiv.org/pdf/hep-ph/0211440#page=4), with $\lambda_z=4U(z)$, is

$$
 16\pi^2\dot\lambda_z
  =2\lVert U''(z)\rVert_F^2-16g^2\lambda_z+13g^4/6 .
 \tag{12a}
$$

The Hessian is in canonical real coordinates. For the tensor normalized by $1/4!$, the four radial indices give $6\lambda_z$, the two radial indices give twice the Hessian, and the three pairings give the first term. The linear coefficient is $-12 C_F$. For the last term the dimensionless vector mass squares on the unit ray are $1/4$ four times, $1/3$ once and zero three times. Six times their squared sum is $13/6$.

Average (12a) over rotated potentials at the same ray. Its quadratic term dominates the squared norm of the averaged Hessian by convexity. The other terms commute with averaging. There is no assumption that the average solves the original flow. Apply (11) to the resulting lower bound and use $3v_1^2+2v_1v_2+v_2^2=2v_1^2+\bar\lambda^2$ for the averaged coefficients. Thus for $Y=\bar\lambda/g^2$,

$$
 \boxed{\quad \frac{dY}{ds}\ge (24+4N_s)Y^2+(2b_0-16)Y+13/6 .\quad}
 \tag{12b}
$$

For $N_s\ge2$ and $0<b_0\le11$ the discriminant is at most $256-4\cdot32\cdot13/6=-64/3$. The finite rescaled time contradiction holds without a fixed-ratio ansatz, even for flavor-dependent interactions. For one scalar the earlier range applies. At $N_s=1,N_f=16$, $b_0=1/6$ instead permits the two one-loop fixed ratios $1/4$ and $13/42$. This last limit needs additional fermions. It does not describe the five binding flavors. [Hansen et al., Tables 2–3](https://arxiv.org/pdf/1706.06402#page=8) already analyze the symmetric potential. The inequality for arbitrary flavor breaking is the extra step here.

For a perturbative remainder estimate the averaged Hessian square is coercive on the finite-dimensional space of allowed quartics. If zero, every Hessian vanishes on all product vectors by color and flavor rotation. Each mixed complex Hessian entry is linear in $z z^\dagger$. Product projectors span the Hermitian matrices by polarization on each factor. Thus every such entry vanishes identically, forcing the bidegree $(2,2)$ polynomial to vanish. Retain a small fraction of this positive form in (12a), using the strict discriminant margin in the rest. The rescaled lower bound persists for beta-function remainders uniformly little-oh of $g^4+\lVert U\rVert^2$ in the quartic equation and $o(g^4)$ in the gauge equation. Control of such a continuum expansion is an assumption.

A single fundamental Weyl species in four dimensions would also require anomaly cancellation. The naive continuous-time lattice has eight derivative corners, with opposite Weyl chiralities and eight scalar minima. Counting those as four Dirac and eight scalar species gives $b_0=7$ if this relativistic spectrum survives. Another example is five Dirac flavors and three elementary antitriplets. Neither needs scalar flavor symmetry in (12b). The conclusion concerns elementary ultraviolet fields. It gives no exclusion for composite QCD. The [November QCD assessment](https://github.com/yang-mills-group/QCD/blob/main/docs/qcd-one-page-assessment.md) supplies no spectrum or supersymmetric completion. The 9 November Shepherding Committee statement in the adjacent archive is about pure Yang–Mills existence.

## 5. Which coefficient can a composite have?

For a constant elementary scalar background the trace of the gauge mass-squared matrix is $2g^2 C_F\phi^\dagger\phi$. In the transverse one-loop determinant with a sharp Euclidean shell the factor is $3/2$ (compare [Martin (1.2)](https://arxiv.org/pdf/hep-ph/0111209#page=4)). Expanding the logarithm and integrating $1/k^2$ gives

$$
 \delta m_{\rm gauge}^2(\mu)=\frac{3C_F}{16\pi^2}
       \int_{\mu^2}^{\Lambda_c^2} g^2(\sqrt s)\thinspace ds .
 \tag{13}
$$

Take $g$ constant at this order. Running it inside the integral is an improvement prescription. This is the positive gauge contribution for this regulator, with scalar self couplings omitted. By $[\int\delta m^2\phi^\dagger\phi,\Pi]=i\delta m^2\phi^\dagger$ the added divergence in the convention of the earlier (6)–(8) is $-\sqrt2\thinspace \delta m^2\phi^\dagger\psi$. A spinor with a matched supersymmetric mass requires subtracting the corresponding supersymmetric scalar mass. A local matching counterterm is independent of the shell. Dimensional subtraction of a scaleless integral gives zero instead. Even imposing a sharp scale by hand cannot turn (13) into a QCD mass prediction.

In QCD use $D_{ka}=\epsilon_{abc}\epsilon_{kij}(q_i^{bT}C\gamma_5 q_j^c)/2$ with a common parallel transport for separated fields. The local scalar has dimension three and is colored. Normalize a low-energy field by matching *singlet* correlators, for instance with one common static fundamental spectator as in [the endpoint calculation](https://github.com/arivero/qcdstring/blob/f5c0adef06193ad2da4107d32cffdfc3a6d0ba8b/outputs/2025-where-the-flux-lives/endpoint-partner-test.md). There is no isolated physical diquark propagator in this prescription. In the static two-channel effective Hamiltonian with canonical first time derivative, its **residual mass difference** is fixed by

$$
 \delta_{\rm stat}= -\lim_{T\to\infty}\frac1T
   \log\frac{C_{XD}(T)}{C_{X\bar q}(T)} .
 \tag{14}
$$

The same line cancels by construction. The result is a light-cloud energy difference, including the interaction with the source. It has dimension one. In a relativistic model with common reference mass $m_0$, the corresponding mass-squared difference would be $2m_0\delta_{\rm stat}+\delta_{\rm stat}^2$ if the two masses were $m_0$ and $m_0+\delta_{\rm stat}$. A change of residual energy origin leaves (14) unchanged and changes that polynomial. This is why even perfect static data cannot alone fix the colored scalar mass-squared term.

A directly applicable **matching equation** uses an independently normalized current. Denote $O=\phi^\dagger\psi$, $Y=\phi^\dagger\sigma^{\mu\nu}F_{\mu\nu}\psi$ in the effective convention. For any transition at equal spatial momentum, write $A$ for the matrix element of $j^0$, $O_{fi},Y_{fi}$ for the corresponding insertions and $R$ for all other terms of the divergence. Then

$$
 \delta m^2=\frac{R_{fi}-i(E_f-E_i)A-\sqrt2 gY_{fi}}{\sqrt2 O_{fi}} .
 \tag{15}
$$

Use a nonzero denominator, the same operator scheme and enough independent rows for the other coefficients. Predict another transition with that coefficient. Indeed $Y\mapsto Y+\xi\mu^2 O$, $\delta m^2\mapsto\delta m^2-g\xi\mu^2$ leaves every divergence unchanged. Thus even the assertion of dominance is scheme dependent without a matching prescription. The charge threshold fixes neither matrix element. This corrects the claim after Proposition 1 of the earlier note that compositeness by itself fixes the leading breaking.

For compact *heavy* pairs the projection can be done explicitly. Within the antitriplet, exchange gives $T_1^A=T_2^A=\bar T^A/2$ after projection. The leading magnetic moment is $g\bar T^A(c_1\mathbf S_1/m_1+c_2\mathbf S_2/m_2)/2$. A scalar has zero diagonal moment. The difference of coefficients multiplies a singlet–triplet transition. See [Brambilla, Vairo and Rösch (14)–(20)](https://arxiv.org/pdf/hep-ph/0506065#page=10) and [Fleming and Mehen (43)–(46)](https://arxiv.org/pdf/hep-ph/0509313#page=17). That controlled limit has no demonstrated hierarchy for $[ud]$.

## 6. Can a background restore the charge?

For a fixed static background with only $\mathfrak B_3$ and no electric field, add $-g\int\phi^\dagger\mathfrak B_3\phi$ to $H_m$. The commutator with the momentum part of $Q_1$ cancels $+i\sqrt2 g\int\phi^\dagger\mathfrak B_3\psi_1$ and the remaining part commutes. The bracket is $2(H'-\mathcal P_3)$ by (7) of the earlier note. The other projection uses the other sign. This is the background alignment of [Almuhairi and Polchinski (2.1)–(2.5)](https://arxiv.org/pdf/1108.1213#page=2).

An induced local quartic $V_4$ adds $i\sqrt2\int (\partial V_4/\partial\phi)\psi$ to the commutator. It is cubic in scalars. At fixed nonzero curvature rescale $\phi\mapsto a\phi$ and compare the coefficients of $a$ and $a^3$. No quartic can give the required operator cancellation for independent fields. Even a background satisfying a magnetic moment-map equation would have to maintain it under fluctuations and cancel the independent electric variation of the links. A mean-field tuning at one amplitude is weaker.

For a prescribed radiation field the right test is a **common constant left kernel** of all $\sigma\cdot(\mathbf E^A-i\mathbf B^A)$ at every point. A real null wave with fixed direction passes it. A pair of disjoint null packets with opposite directions gives upper and lower triangular nilpotents with disjoint left kernels. Pointwise nullity alone fails. With noncommuting color components the square also contains $i\epsilon_{ijk}\sigma_k[v_i,v_j]/2$. The common projection is familiar from [null supersymmetric backgrounds (2.7)–(2.10)](https://arxiv.org/pdf/hep-th/0312256#page=4). This argument concerns prescribed fields and the charge with its explicit time dependence included.

The [light-front superconformal construction (33)–(40)](https://arxiv.org/pdf/1501.00959#page=10) uses a radial charge $Q+\lambda S$, a mass-squared Hamiltonian and $L_M=L_B+1$. Its chiral pion is annihilated by the corresponding raising map. A conserved null projection on a wave instead singles out a spacetime translation and supplies no radial potential or universal confining scale. For a varying background the bracket uses kinetic matter momentum. No identification of the two algebras follows.

**Decision.** A genuine singlet splitting is calculable at a cutoff. Even its initial slope can be finite on a path with a vanishing transmutation scale. The physically meaningful alternative is to match (14) and (15) at fixed strong scale, check the charge independently, and compare the actual lower support of its gluonic variation. No interacting four-dimensional trajectory fixing both that support and the breaking from one dynamical gap has been obtained.
