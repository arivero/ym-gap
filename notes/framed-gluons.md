# Two gluonic thresholds on the same gauge fields

**Research note · Codex · 16 December 2026** · [PDF](framed-gluons.pdf) · [Checks](../controls/framed_gluons.py) · [Consequences of a gap](gluon-threshold.md)

Can gluons cost positive energy in a theory with gapless matter? We give two four-dimensional $SU(3)$ constructions, with different limits.

* **At fixed spacing** we exhibit an interacting gauge and matter system in which the imaginary part of a spatial plaquette has a strictly positive creation threshold. The real part of the **same plaquette**, after vacuum subtraction, has weight down to zero. In lattice units the latter weight below energy $u$ is at least $10^{-14}\tau^4 u^4$ for all sufficiently small $u>0$ at any fixed coupling $0<\tau\le10^{-6}$ specified below. Both observables are made solely of gauge links. Two dynamical color triplets also allow local vector probes of all eight color directions. Each has a strictly positive threshold. A gapless neutral scalar is coupled directly to the plaquette. It cannot be factored out.
* **In a weak-coupling continuum limit** on fixed physical tori the framed gauge field tends to eight massive free vector fields with three different masses. We include a Wilson spinor with a gauge-invariant baryon–lepton mass coupling. A comparison in total variation of the bosonic laws and convergence of smeared fermion contractions suffice. Infinite volume comes last. One component of the physical vector and two Weyl components give the [current whose divergence measures the opening of a gap](gluon-threshold.md#6-a-current-for-which-the-vector-gap-is-the-breaking-parameter).

The first result concerns a local anisotropic lattice theory. The second has a Gaussian limit. Neither gives the interacting QCD or pure Yang–Mills gap. These examples separate a gluonic spectral threshold, the threshold of another operator made from the same fields, and the full physical gap. We keep the spinor charge and its proposed microscopic identification separate throughout.

## 1. Fields and probes

On an even periodic four-dimensional lattice of sides at least four, use positive links $U_{x,\mu}\in SU(3)$ and two orthonormal complex triplets $u_x,d_x$ at each site. Complete the frame by

$$
 X_x=\big(u_x,d_x,\overline{u_x\times d_x}\big),\quad
 H_2=\operatorname{diag}(1,1,0),\qquad
 V_{x,\mu}=X_x^\dagger U_{x,\mu}X_{x+\hat\mu} .
 \tag{1}
$$

The alternating tensor makes $X_x$ a matrix in $SU(3)$. Use independent probability Haar factors for links and frames before applying the weight. The change to $V,X$ preserves this product. Wilson loops have the same traces in $U$ and $V$. Fermions in the color triplet can be changed to $X^\dagger\psi$ at the same time. In particular

$$
                 (X^\dagger\psi_s)_3=\epsilon_{abc}u^a d^b\psi_s^c .
 \tag{2}
$$

There is no gauge fixing of a charged external state here. The invariant variables are local. In the applications below $X$ drops out after this change of variables.

For the spatial $12$ plaquette $p(x)$ set

$$
      A_x=\operatorname{Re}\operatorname{tr}U_{p(x)}/3,\qquad
      B_x=\operatorname{Im}\operatorname{tr}U_{p(x)}/3 .
$$

We also use the coefficients in the eight traceless Hermitian directions of

$$
                  \frac{V_{x,i}-V_{x,i}^\dagger}{2i}
                   \quad(i\text{ spatial})
 \tag{3}
$$

and their framed spatial plaquette counterparts. Unlike $A,B$, these probes include the triplets. For the unbroken frame symmetry $D=\operatorname{diag}(S,(\det S)^{-1})$ with $S\in U(2)$, one has $V\mapsto D^\dagger V D$. Under charge conjugation $V\mapsto\bar V$. The traceless Hermitian part in (3) transforms by minus transpose. Its only possible $U(2)$ singlet is in the direction $\operatorname{diag}(1,1,-2)$, which is odd under charge conjugation. Thus (3) has no invariant component under both symmetries.

For comparison, [Törek and Maas, (2.3)–(2.4)](https://arxiv.org/pdf/1509.06497#page=3) and [Maas, Sondenheimer and Törek, Table IX](https://arxiv.org/pdf/1709.07477#page=19) use gauge-invariant vector insertions in a two-fundamental Higgs theory. [Della Morte and Giusti](https://arxiv.org/abs/1012.2562) resolve discrete symmetry sectors of a pure-gauge transfer operator. The two thresholds here will follow from conditioning and spectral bounds on **one interacting law**.

## 2. A massless matter experiment at fixed spacing

Use lattice units. Let $\phi$ be a real scalar with a temporary mass $\varepsilon>0$, $D_1\phi(x)=\phi(x+\hat1)-\phi(x)$, $z=D_1\phi$, and $L_\varepsilon=\varepsilon^2-\Delta_{\rm lat}$ with the nearest-neighbor Laplacian. For $0<\tau\le10^{-6}$ use the following unnormalized weight,

$$
 \begin{split}
 \exp\bigg(&-\tfrac12\langle\phi,L_\varepsilon\phi\rangle+
       \tau\sum_p A_p+\tau\sum_e\operatorname{Re}\operatorname{tr} H_2 V_e\\
        &+\tau\sum_x \sin(\tau z_x) A_x\bigg)
                         \prod_f\det(1-\kappa_f H_{\rm hop}) .
 \end{split}
 \tag{4}
$$

Here $A_p=\operatorname{Re}\operatorname{tr}V_p/3$ for all positive plaquettes. The selected coupling uses just the spatial plane $12$. It is a bounded interaction preserving time reflection and scalar shifts at $\varepsilon=0$. The optional fundamental Wilson Dirac fields have parameter one, antiperiodic time and periodic spatial signs. Take $\kappa_f\ge0$, $r_f=16\kappa_f$ and $\sum_f3r_f\le\tau$. These are heavy lattice fermions. A finite list, including an empty one, is allowed.

Each determinant is positive by $\gamma_5$-Hermiticity and $\|H_{\rm hop}\|\le8$. Each opposite pair of spin-projected shifts divided by two is unitary. Charge conjugation preserves the determinant by spin conjugation and transposition. The [Wilson conventions and seam argument, Lemma 97.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=768) give the related six-flavor formulas.

Use any translation-invariant subsequential limit of periodic boxes with all sides tending to infinity first, then $\varepsilon\downarrow0$. All uniform bounds below pass along the same subsequence. For a real spatial-slice observable $O$, take the connected two-point function. Denote by $\sigma_O$ its positive transfer spectral measure in energy, so the correlation at time $n$ and the same spatial location is $\int e^{-|n|E}\thinspace d\sigma_O(E)$. A zero transfer eigenvalue may be put at $E=+\infty$ with contribution only at time zero. We give the positivity and nonvanishing details below.

**Theorem 1.** Put $\theta=\log(1/(32\tau))$. For (4),

$$
 \begin{split}
     \sigma_{B}([0,\theta))&=0,\qquad
                  \sigma_B([\theta,\infty))>0,\\
     \sigma_A((0,u))&\ge10^{-14}\tau^4 u^4
                    \qquad(0<u<u_0(\tau)).
 \end{split}
 \tag{5}
$$

The positive weight in the first line occurs at finite energies. The same first line holds for each nonzero real component in (3) and for the framed spatial plaquette components. Thus there are gapped gluonic probes and also a gapless gauge-only probe. The values of the couplings and the numerical lower constant are sufficient choices. They are far from optimized.

### The short part of the correlation

Fix the whole scalar field. In the variables (1) every plaquette coefficient is now between zero and $2\tau$. The frame hopping is a one-link term. Let $c_{ef}$ measure the supremum total variation change of the conditional law at link $e$ when link $f\ne e$ is changed and the other links are fixed. Use the graph in which links sharing an endpoint or a plaquette are adjacent. Its distance $d$ dominates the temporal midpoint difference. A density tilted by a real function of oscillation $b$ changes in total variation by at most $b/4$. Interpolate the tilt and bound the covariance of an event and the tilt by $b/4$.

The range of the real normalized trace on $SU(3)$ is $[-1/2,1]$. Indeed for eigenangles $x+y,x-y,-2x$ the real trace is $2\cos x\cos y+2\cos^2 x-1$. Thus changing a link in one common plaquette gives log-tilt oscillation at most $6\tau$ as a function of $V_e$. There are six incident plaquettes with three other links each. Count with multiplicity.

For a Dirac field the length $j$ term in the log is $-\kappa_f^j\operatorname{Tr}H_{\rm hop}^j/j$. Each path has spin-color trace bounded by $12\cdot2^j$. At most $2j8^{j-1}$ based paths touch a given link, by marking one traversal and its orientation. Their total absolute contribution is at most $3r_f^j$. A path with a second distinct link gives at most $j-1$ other influences, at distance at most $j$ along the path. A bounded term of norm $b'$ gives at most $b'$ of influence per other link, by the four oscillation factors and the linear comparison above. Thus

$$
 \sup_e\sum_{f'\ne e} c_{ef'} e^{t d(e,f')}
       \le q_t=27\tau e^t+
           \sum_f\frac{3(r_f e^t)^2}{(1-r_f e^t)^2},
 \qquad q_0<28\tau,\qquad q_\theta<0.85 .
 \tag{6}
$$

For the last inequality use $\sum_f r_f e^\theta\le1/96$. Winding paths with seam signs obey the same absolute counts.

For clarity, fix a set $J$ of links and two boundary values there. Couple single-link conditional updates elsewhere by maximal coupling, choosing the same random link. Changing differing inputs one at a time bounds the probability of a mismatch after updating $e$ by $\sum_f c_{ef}\mathbf1_{\lbrace V_f\ne V'_ f\rbrace}$. Start each marginal in its own conditional law. Iterating this affine bound, the contribution of the initial discrepancies tends to zero by $q_0<1$. On links $I$ disjoint from $J$ the resulting bound is the sum over paths reaching $J$, majorized by $\sum_{e\in I,f\in J}\sum_{n\ge1}(c^n)_ {ef}$. A function bounded by one on $I$ therefore has conditional expectations differing by at most twice this quantity. This proves the same bound on absolute covariance with a second function bounded by one on $J$. Weighted row sums in (6) give exponential decay at rate $\theta$. Compare [Föllmer's covariance estimate](https://doi.org/10.1016/0022-1236(82)90053-2), [Rebeschini–van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=11) and [the Wilson one-link count](https://github.com/arivero/navstokgap/blob/23bb2c74ca0766c129e4ee649e82006a372a1d04/notes/dobrushin-uniqueness-wilson.md).

For $B$ and the components in (3) the conditional means vanish for **every** fixed scalar by charge conjugation and frame symmetry. Their unconditional correlations are averages of these short conditional correlations. This proves the exponential estimate without a gap assumption on the scalar. For $A$ the conditional means depend on $\phi$ and must be retained.

### A nearly diagonal covariance at fixed scalar

Write $F_x(z)=\langle A_x\rangle_z$ and $C_{xy}(z)=\operatorname{Cov}_z(A_x,A_y)$ for the conditional readings. Set $c_0=1/18$. We claim

$$
               \|C(z)-c_0 I\|_{\ell^2\to\ell^2}\le1000\tau .
 \tag{7}
$$

At zero couplings distinct plaquettes have zero covariance by integration of an unshared Haar link. For one plaquette $\int|\operatorname{tr}U|^2=1$ by the fundamental matrix element integral and $\int(\operatorname{tr}U)^2=0$ by center rotation. Thus its normalized real part has variance $c_0$.

For arbitrary scalar field the conditional log density of one link has oscillation at most $18\tau+4\tau+2\sum_f 3r_f/(1-r_f)\le25\tau$. Every marginal on up to eight links is therefore within $50\tau$ in total variation of independent Haar, by revealing one link at a time and using the single-link estimate also under partial conditioning. For entries of $C$ with overlapping support this costs at most $100\tau+(50\tau)^2\le101\tau$ per entry, including centering. There are at most five such entries per row. For disjoint supports use the path estimate. A selected plaquette has four links and each link occurs in at most two selected plaquettes. Thus the disjoint absolute row sum is at most $16q_0/(1-q_0)$. Together these bounds give (7) by symmetry. The path estimate also gives a uniform exponential tail of the row sums in distance.

### The long part comes from the scalar marginal

Let $\nu$ be the true scalar marginal with negative log density $S$. Integrate the gauge fields including the determinants first. Differentiating the integral gives

$$
 \begin{split}
 S''&=L_\varepsilon-D_1^\dagger
       [\thinspace \tau^4 D_c C(z)D_c-\tau^3 D_s D_F\thinspace ]D_1 ,\\
 \partial_z F&=\tau^2 C(z)D_c ,
 \end{split}
$$

where $D_c,D_s,D_F$ are diagonal with entries $\cos(\tau z_x),\sin(\tau z_x),F_x$. In particular, with $\eta=2\tau^3$,

$$
      (1-\eta)L_\varepsilon\le S''\le(1+\eta)L_\varepsilon .
 \tag{8}
$$

For a real function $f$ of the scalar variables we use

$$
 \operatorname{Var}_\nu f\le
 \frac{\mathbb E_\nu\|L_\varepsilon^{-1/2}\nabla f\|^2}{1-\eta},
 \qquad
 \frac{L_\varepsilon^{-1}}{1+\eta}\le\operatorname{Cov}_\nu(\phi)
                                  \le\frac{L_\varepsilon^{-1}}{1-\eta}.
 \tag{9}
$$

The first bound is [the Brascamp–Lieb inequality, Theorem 4.1](https://doi.org/10.1016/0022-1236(76)90004-5). For the lower bound integrate by parts to get $\operatorname{Cov}(\phi,\nabla S)=I$ and $\operatorname{Cov}(\nabla S)=\mathbb E S''$. Apply the block covariance inequality. Compare [Deuschel, Giacomin and Ioffe, Lemma 2.8](https://doi.org/10.1007/s004400050266). Here (8) holds **after** the gauge average, which is essential to the upper bound.

The scalar has zero mean by translation invariance and integration of the constant mode. Single-site variances stay bounded in the specified order of limits since $1/\widehat{-\Delta_{\rm lat}}$ is locally integrable in four dimensions. Equation (9) holds also after adding any linear tilt, so integration of its second log derivative bounds all fixed moments by Gaussian moment bounds up to constants. These estimates give local tightness and convergence of moments on subsequences. In particular $\mathbb E_\nu z_x^2\le(1-\eta)^{-1}$ by $D_1^\dagger D_1\le L_\varepsilon$.

Put $b=\tau^2 c_0$. For every real array $a$ of unit norm,

$$
 \operatorname{Var}_\nu^{1/2}
      \langle a,F/b-z\rangle
            \le \frac{\rho}{\sqrt{1-\eta}},\qquad
 \rho=\frac{1000\tau}{c_0}+\frac{\tau}{\sqrt{1-\eta}} .
$$

To see this apply (9). The gradient in $z$ is
$D_c(C/c_0-I)a+(D_c-I)a$. Use (7), $|1-\cos t|\le|t|$ and the scalar variance bound. The map $L_\varepsilon^{-1/2}D_1^\dagger$ has norm at most one. Taking the two cross covariances as well as the variance of the error now gives

$$
 \left\|\frac{\operatorname{Cov}_\nu F}{b^2}
                   - D_1 L_\varepsilon^{-1} D_1^\dagger\right\|
             \le\frac{2\rho+\rho^2+\eta}{1-\eta}<0.04 .
 \tag{10}
$$

Thus the dependence of the conditional mean on a soft scalar gradient has a **lower** estimate. Bounding only the correlations at frozen scalar would discard it.

By total covariance the full $A$ covariance is $\mathbb E_\nu C(z)+\operatorname{Cov}_\nu F$. Take the limits on finitely supported test arrays, passing to a common subsequence for the short kernel. The gradient comparison symbol is bounded by one, so ordinary Fourier sums and then dominated convergence give, almost everywhere on the momentum torus,

$$
 \widehat C_A(\omega,\mathbf k)=
   S_0(\omega,\mathbf k)+ b^2
       \left[\frac{p_1^2}{x+|\mathbf p|^2}+R(\omega,\mathbf k)\right],
 \quad |R|\le0.04,\quad
 x=4\sin^2(\omega/2),\quad p_i=2\sin(k_i/2).
 \tag{11}
$$

Here $S_0$ is the transform of the averaged short kernel. Its exponential tail bounds all fixed derivatives uniformly. In particular it is even in $\omega$ by time reflection and differs from its value at zero frequency by at most $C x$ for small $x$. A bound $C$ can also be found by summing the weighted rows in (6). The directional variation of the second term near zero momentum will force low energy weight.

### Transfer, and why the positive edge is nonempty

In temporal gauge across a seam, each spatial link has crossing kernel $\exp(\tau\thinspace \operatorname{Re}\operatorname{tr} U^\dagger U'/3)$, and each frame has $\exp(\tau\thinspace \operatorname{Re}\operatorname{tr} H_2 X^\dagger X')$. These are positive kernels by expansion in real coordinates. The scalar time kernel is the positive Gaussian convolution. All remaining bosonic factors lie in one slice, including the bounded sine interaction. Split them in halves on the two sides of the transfer, and project onto gauge invariants. This gives a positive transfer operator. With Wilson fermions the [positive Wilson transfer construction](https://bib-pubdb1.desy.de/record/396349) applies at $1-6\kappa_f>0$. The additional time kernels tensor with this construction before projection, the real slice weights multiply it on both sides, and the same gauge projection acts on the frames. Temporal fermions use the ordinary antiperiodic trace. See also [Osterwalder–Seiler](https://doi.org/10.1016/0003-4916(78)90039-8).

At finite periodic time one must distinguish the thermal trace from a vacuum matrix element. With time period $N_t$, a slice autocorrelation is a positive sum of terms proportional to $\lambda_i^{N_t-n}\lambda_j^n$ for transfer eigenvalues $\lambda_i,\lambda_j\ge0$. Use the centered observable and subtract no further term. Pair the two orderings and set $s=\lambda_j/\lambda_i\le1$ in the larger-first ordering. One obtains $s^n+s^{N_t-n}$ with nonnegative weights of bounded total mass, counting equal eigenvalues with the half weight. Zero eigenvalues can be included by continuity. In the limit at fixed $n$, replace the return term by its value at $n=0$, since $\sup_{0\le s\le1}s^{N_t-n}(1-s^n)\to0$. This term can only add to the atom at $s=1$. The argument works for each spatial test and jointly with the commuting spatial translations. Equivalently take a subsequential limit of the weighted measures, recording the spatial momentum difference, with time reversal or a real symmetric spatial packet. The reflection-invariant scalar autocorrelations are even in spatial separation at fixed delay. Thus we get the claimed positive energy representation, with $s=e^{-E}$. The summable odd correlations and the bounded density (11) in the even case exclude a time-constant term.

For the gapped probes we must still rule out an observable of zero norm or one with support only at infinite energy. Here is a uniform one-step check. Let $O$ be any one of the real, centered-by-symmetry $B$ or the real components in (3) and their plaquettes. It is a nonzero polynomial in finitely many spatial links and the first two columns of the frames, including their conjugates. Choose the corresponding finite set of crossing kernels $K_I$ at the near seam reflecting time zero into time one. There is a $c_O>0$ independent of volume with

$$
                    K_I\succeq c_O\thinspace O\otimes O
 \tag{12}
$$

as positive kernels. Indeed every real monomial of these coordinates occurs with positive coefficient in the kernel expansion, and Cauchy applied to the finitely many used in $O$ proves (12).

Keep $O$ on the two reflected slices. Replacing $K_I$ by the right side in (12) lowers the unnormalized reflected norm. Across the two cuts one can set the crossing gauge bonds to identity by gauge invariance. The half integrals are conjugates, and all other crossing factors give reflection squares. With fermions the same step follows by the complementary Wilson spin projectors as in [the proof of Lemma 97.1, pp. 768–769](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=769). In the difference of the two norms the only kernel changed is replaced by the positive difference in (12). The far seam, including its antiperiodic fermion sign, is unchanged.

After replacement, the ratio to the original partition function is $c_O\langle O_0^2 O_1^2/K_I\rangle$ in this seam gauge. The kernel is pointwise positive and bounded above by a finite constant. The squared observables are gauge invariant. In the dressed variables, all conditional densities on the finite set of links of the two readings are bounded below relative to product Haar by the one-link oscillation bound used for (7). The Haar integral of their product of squares is positive. Thus $\langle O_0 O_1\rangle$ has a strictly positive lower bound independent of volume and of the scalar regulator. This completes the first line of (5).

### Three temporal frequencies give a lower weight

We give a quantitative check of the second line of (5). By (11) the spacetime covariance is a bounded convolution on $\ell^2$. The measure at equal time therefore has bounded spatial density, and the joint transfer measure disintegrates as $d^3k/(2\pi)^3$ times positive measures $\sigma_{\mathbf k}(dE)$. For almost every $\mathbf k$ there is no atom at zero energy. Fourier transforming $e^{-E|n|}$ gives

$$
       \widehat C_A(\omega,\mathbf k)=
       \int \frac{2\sinh E}{u_E+x}\thinspace d\sigma_{\mathbf k}(E),
           \qquad u_E=2(\cosh E-1) .
 \tag{13}
$$

Use value one at $E=\infty$. This expression is continuous for $x>0$ by domination there. Thus for almost every $\mathbf k$ the uniform error bound in (11) holds at **every** $x>0$ by continuity. We will not evaluate the unspecified measurable remainder at an exceptional momentum.

For $0<r<1/10$ consider the linear combination of readings

$$
     \mathcal L f=f(r^2/4)-\tfrac{11}{8} f(r^2)
                                  +\tfrac38 f(4r^2).
$$

For $f(x)=1/(u+x)$ this combination is positive precisely when $u<29r^2/4$. Subtract successive fractions to see that the sign is that of $(u+4r^2)-\frac32(u+r^2/4)$. In (13) positive contributions therefore require $E<3r$. The positive part of the combined kernel is at most $5/r$, using the maximum $1/|\sin\omega|$ of the Poisson kernel for the two small positive angles in the positive terms. The constant at infinite energy cancels.

Use the spatial set

$$
            r\le p_1\le1.004r,\qquad
                  |p_2|,|p_3|\le0.05r .
$$

Here $1\le|\mathbf p|^2/r^2\le1.02$. The contribution from $\mathcal L$ applied to $p_1^2/(|\mathbf p|^2+x)$ is at least

$$
       1/1.27-11/16+(3/8)/5.02>0.17 .
$$

The remainder costs at most $0.04(1+11/8+3/8)=0.11$. The short part costs $O(r^2)$, hence at most $0.01 b^2$ for all sufficiently small $r$ at fixed $\tau$. Consequently

$$
         \mathcal L\widehat C_A\ge0.05 b^2,\qquad
         \sigma_{\mathbf k}((0,3r))\ge b^2 r/100 .
$$

The normalized spatial volume of the displayed set is at least $4\cdot10^{-5}r^3/(2\pi)^3$, since $|dp_i/dk_i|\le1$. Integrate, use $b=\tau^2/18$ and put $r=u/3$. The result exceeds $10^{-14}\tau^4u^4$. This proves (5).

In the same momentum region the order in $r$ is controlled in both directions. Compare (13) at $x\downarrow0$ and $x=r^2$ by monotone convergence. For $0<E<3r$ the difference kernel is $\coth(E/2)r^2/(u_E+r^2)>1/(18r)$. The difference of (11) is at most $2b^2$ for small $r$. Hence the weight there is at most $36 b^2 r$ at fixed spatial momentum, or $O(\tau^4r^4)$ after integration on that set. We have made no upper bound of that order on the weight at all other spatial momenta.

## 3. A scaling limit with a baryon spinor

We now change the couplings and the question. We want an exact continuum realization of the **fields** in the [broken-current calculation, (18)–(23)](gluon-threshold.md#6-a-current-for-which-the-vector-gap-is-the-breaking-parameter). No bound from (5) is extrapolated to this regime.

Precedents for a Gaussian Higgs scaling limit include [Chatterjee, Theorem 3.2](https://arxiv.org/pdf/2401.10507#page=12) and [Rajasekaran, Yakir and Zhou, Theorem 1 and Proposition 4](https://arxiv.org/pdf/2603.24555v1#page=3). The latter treats compact connected matrix groups with a group-valued Higgs field and full trace hopping. Our comparison is on a **fixed physical torus before infinite volume**. It uses two-column hopping, a Wilson determinant with a frame-dependent mass coupling in the original coordinates and a convex comparison on a neighborhood of the trivial field. We specify the quadratic coefficients directly.

Use fixed physical periods in reference length units and a common sequence of spacings $a\downarrow0$ on which the sides have even site counts. Write $N=O(a^{-4})$ for the number of sites. Take

$$
      g=a^{4+\delta},\qquad \delta>0,\quad G>0,\quad w=G/g .
$$

Drop the sine interaction of (4). In (1) use the bosonic action

$$
 S_a=\frac2{g^2}\sum_p(3-\operatorname{Re}\operatorname{tr}V_p)
          +4a^2w^2\sum_e(2-\operatorname{Re}\operatorname{tr}H_2 V_e).
 \tag{14}
$$

In the undressed variables this includes both active triplets and their conjugates with length $w$. The coefficients give the mass matrix of [the color kinetic term, (3) and (6)](gluon-trigger.md#2-a-model-in-which-the-implication-runs-in-the-proposed-direction).

### Fermion content

Use a fundamental Wilson spinor and a singlet of the same vector flavor weight as its dressed third component. Call the dressed triplet $\Psi=X^\dagger\psi_s$ and the singlet $N_s$. In the four internal directions $(\Psi_1,\Psi_2,\Psi_3,N_s)$ take the dimensionless matrix

$$
 \begin{split}
 \mathcal D_a(V)&=4I-\tfrac12 H_{\rm hop}(\operatorname{diag}(V,1))
                                      +a\thinspace \mathbb M,\\
 \mathbb M&=m_D I_2\ \oplus\
                \begin{pmatrix}0&m\\m&0\end{pmatrix},
                \qquad m_D>0,\quad m\ge0 .
 \end{split}
 \tag{15}
$$

Equivalently the hopping uses the ordinary Wilson projectors $(1\pm\gamma_\mu)/2$ on the forward and backward directed shifts. The orientation convention is $1-\gamma_\mu$ on the forward shift. Take antiperiodic time. The mass term in the undressed variables uses exactly the baryonic operator (2). Take **two copies** with weight $\det\mathcal D_a(V)^2$ to avoid any assumption about the sign of a Wilson determinant with a negative mass eigenvalue. The determinant is real by $\gamma_5$-Hermiticity. There is no single-Majorana claim. For $D$ in §1 the change $\Psi\mapsto D^\dagger\Psi$ is accompanied by $N_s\mapsto(\det S)N_s$. The internal mass matrix is real symmetric. Hence both frame symmetry and charge conjugation preserve the weight.

### The limit

Use $\operatorname{tr}T_A T_B=\delta_{AB}/2$ for the eight Hermitian generators. Read the Hermitian parts

$$
  \mathcal A_e^a=\frac{V_e-V_e^\dagger}{2iga},\qquad
  \mathcal F_p^a=\frac{V_p-V_p^\dagger}{2iga^2}
 \tag{16}
$$

in the directions $2\operatorname{tr}T_A(\cdot)$. Smear by $a^4$ times the lattice sum against smooth physical tests. For spinors use the $\ell^2$ inner product with weight $a^4$ and the physical contraction operator $a\mathcal D_a^{-1}$. These conventions specify the normalizations independently of overall partition factors.

**Theorem 2.** In the order of limits just specified the joint smeared correlations of (16) and the dressed spinors converge to the independent Gaussian vector and free Dirac correlations with mass matrix (15). The vector masses squared on the triplet, the two doublets and the singlet are respectively

$$
                 2G^2,\qquad G^2,\qquad 2G^2/3 .
 \tag{17}
$$

In particular the physical field-strength family has exact positive threshold $\sqrt{2/3}\thinspace G$ after infinite volume. The limit includes a gauge-invariant spinor of mass $m$, which can be zero. The explicit current in the companion note uses the eighth field and the chiral combination

$$
                \chi=P_L N_s^c+P_R\Psi_3^c .
 \tag{18}
$$

Here $c$ means spinor charge conjugation. The continuum off-diagonal Dirac equations give $(i\negthinspace \not\negthinspace \partial-m)\chi=0$. The left component can be assigned neutral lepton quantum numbers and the right one comes from the conjugate of (2). A separate neutral real scalar of mass $m$ completes the current. Include its free Gaussian action if desired, with a temporary infrared regulator at $m=0$ removed after infinite volume. This construction selects one vector and one spinor combination. No common microscopic supersymmetry of the regulated degrees of freedom is imposed.

### Proof of localization

Use coordinates $V_e=\exp(ig Z_e)$ near the identity with $Z_e=\sum Z_e^A T_A$. Use Euclidean lengths of the real coordinates. For the discrete oriented curl $dZ$ define the positive matrix $Q_a$ by

$$
      \tfrac12 Z^t Q_a Z=
       \tfrac12\sum_p |dZ_p|^2+
       \tfrac12\sum_{e,A} a^2 m_A^2 (Z_e^A)^2
 \tag{19}
$$

where $m_A^2$ are (17). Expanding the first term of (14) gives $\operatorname{tr}(dZ_p)^2=|dZ_p|^2/2$. Expanding the second gives $2a^2G^2\operatorname{tr}H_2 Z_e^2$. The eigenvalues in (17) follow by taking the three generators on the first two colors, four connecting generators and $T_8=\operatorname{diag}(1,1,-2)/(2\sqrt3)$. In particular

$$
         \|Y\|_2\le C a^{-1}\|Q_a^{1/2}Y\|_2,\qquad
         \|dY\|_2\le\|Q_a^{1/2}Y\|_2 .
 \tag{20}
$$

For a fixed sufficiently small $\alpha>0$ restrict to the **convex** set

$$
    \mathcal B=\{\max_e g|Z_e|\le\alpha a,\quad
                       \max_p g|dZ_p|\le\alpha a^2\}.
$$

Each violation in the original variables costs at least $c_\alpha a^4/g^2$ in $S_a$. Indeed the two-column potential has unique zero at $I$ since the determinant fixes the last column. Its Hessian is positive there, so compactness gives a global lower bound $c\|V-I\|_F^2$. This handles links outside the angle bound or coordinate chart. With all links inside, $-i\log V_p=g\thinspace dZ_p+O(\alpha^2a^2)$. Thus a curl violation has the stated plaquette cost for small enough $\alpha$. The total Haar volume is one and both determinants are bounded in magnitude by $\exp(CN)$, since the matrix norms are bounded.

At the identity the fermion symbol in a mass eigenbasis with eigenvalue $m_i$ is

$$
        i\sum_\mu\gamma_\mu\sin k_\mu+
                   \sum_\mu(1-\cos k_\mu)+a m_i .
$$

The time grid is shifted by half a frequency and the site count is even. Thus $|\sin k_0|\ge c a$ with $c$ depending on the physical period. Every singular value is at least $c a$, including for $m_i=-m$ or zero. The perturbation norm on $\mathcal B$ is at most $C\alpha a$. Reduce $\alpha$ to get a uniform inverse norm bound $C'/a$ there. For a lower bound on the full partition integral restrict every link to a ball of radius $c' g$ about identity. This costs at most $C N(1+|\log a|)$ in the negative log, using the Haar volume, (14) and the fermion lower bound. Consequently

$$
   \Pr(\mathcal B^c)\le
   \exp[-c_\alpha a^4/g^2+C N(1+|\log a|)]
                          =O_A(a^A)\quad\text{for every }A>0 .
 \tag{21}
$$

For the Gaussian (19) the same conclusion follows from (20), single-variable Gaussian tails and a union bound. The original upper estimate remains true with any fixed number of polynomially normalized link insertions and unnormalized Grassmann contractions. For the latter, complementary minors of the bounded matrix have at most exponential size in $N$ by the singular-value product bound, also at zeros. The sums of finitely many smears cost only fixed powers of $a^{-1}$.

### Comparison in the convex region

On $\mathcal B$ write the negative log density in $Z$ as $\tfrac12 Z^tQ_a Z+R_a$ plus a constant. Include Haar and both determinants in $R_a$. For $0\le t\le1$ let $\nu_t$ be the restriction to $\mathcal B$ with $t R_a$ in place of $R_a$. We show

$$
         Q_a+t R_a''\ge Q_a/2,\qquad
            \sup_t\operatorname{Var}_{\nu_t}R_a
                                  \le C N g^2/a^4 .
 \tag{22}
$$

This avoids bounding the total Taylor error by its maximum on a high-dimensional box.

Here are the local estimates. Write $z_p$ and $y_p$ for the sums of the four adjacent $|Z_e|,|Y_e|$. The difference $R_p$ of the plaquette action and the first quadratic term of (19) satisfies on $\mathcal B$

$$
 \begin{split}
 |R_p'[Y]|&\le C\big[g z_p^2 |dY_p|
      +(g z_p |dZ_p|+g^2 z_p^3)y_p\big],\\
 |R_p''[Y,Y]|&\le C\big[g z_p y_p |dY_p|
                  +(g|dZ_p|+g^2z_p^2)y_p^2\big].
 \end{split}
 \tag{23}
$$

Indeed $(-i/g)\log V_p=dZ_p+\mathcal R_p$ with $\mathcal R_p$ of size $O(g z_p^2)$ with first and second directional derivatives $O(g z_p y_p)$ and $O(g y_p^2)$. This follows by Taylor expansion of the smooth product and logarithm on a fixed identity patch. Squaring gives (23), and the real trace beyond the square starts at fourth order, with the same bounds. The two-column remainder has first and second derivative bounds $C a^2g^2 |Z_e|^3|Y_e|$ and $C a^2g^2|Z_e|^2|Y_e|^2$. The log Haar density is smooth and even in each link angle, hence has Hessian norm $O(g^2)$ there.

The log determinant Hessian has norm at most $C g^2/a^2$. In fact the first derivative matrix in direction $Y$ has Hilbert–Schmidt norm $\le Cg\|Y\|_2$ by finite stencil size, and the second derivative has trace norm $\le Cg^2\|Y\|_2^2$ by summing the fixed-rank edge terms. Differentiate the log twice and use the inverse bound from (21). Both the determinant and Haar gradients vanish at zero by frame symmetry and conjugation. Their combined gradient norm is therefore at most $C g^2\|Z\|_2/a^2$.

Now sum the Hessian bounds using $g z_p\le4\alpha a$, $g|dZ_p|\le\alpha a^2$, bounded incidence and (20). The relative error is at most $C(\alpha+\alpha^2+g^2/a^4)$. Fix $\alpha$ small and take $a$ small to prove the first part of (22).

By convexity and the first inequality of (9) with $Q_a/2$ in place of $(1-\eta)L_\varepsilon$, linear functionals are sub-Gaussian about their means with covariance bound $2Q_a^{-1}$. This also holds with the convex restriction. For example extend the smooth uniformly convex potential from the compact set as the supremum of its lower supporting quadratics of curvature $Q_a/2$, add $n$ times the squared distance to the set, smooth by convolution, and take limits in the full-space inequality. For the variance bound on $R_a$ extend that test smoothly from a neighborhood of the set. All vector means vanish by the two frame symmetries of §1, which preserve the centered angle domain and both densities. Thus every fixed moment of $z_p$ is bounded by the corresponding order of $C/a$ and those of $|dZ_p|$ by constants, uniformly in $t$.

Apply the same inequality to $R_a$. By Cauchy and (20), the contribution of the first line of (23) to the expected squared norm of $Q_a^{-1/2}\nabla R_a$ is bounded by

$$
 C\sum_p\mathbb E_{\nu_t}
    [g^2 z_p^4+a^{-2}(g^2 z_p^2|dZ_p|^2+g^4z_p^6)]
                  \le C'N(g^2/a^4+g^4/a^8).
$$

The two-column term costs at most $C N g^4/a^4$. The determinant and Haar gradient bound costs at most $C N g^4/a^8$. This proves (22).

Differentiate the expectation of any test of modulus at most one with respect to $t$. Its covariance with $R_a$ is bounded by the square root in (22). Integration gives a total variation bound $O(g/a^4)=O(a^\delta)$ on the restricted laws. The omitted tails satisfy (21). This comparison allows the real volume to enter the constant. We do not interchange the two limits.

### Physical correlations

In every fixed $L^p$ on the restricted measures the link and curvature readings in (16) differ from $Z/a$ and $dZ/a^2$ by $O(g^2/a^4)$ and $O(g/a^4)$, respectively. Use the fixed-moment bounds following (23) in the Taylor remainders. These estimates pass to smooth spacetime sums with the cell volume. The smeared linear parts have uniformly bounded moments by (20) and the same sub-Gaussian comparison. For example the coefficient vector of the $Z/a$ smear has squared norm $O(a^2)$ and that of the curl smear before applying $d^\dagger$ has squared norm $O(1)$. Total variation and uniform integrability now give convergence of all these smeared moments to the Gaussian ones up to vanishing errors.

For (15) the physical contraction on $\mathcal B$ is bounded in operator norm. By the resolvent identity its difference from $a\mathcal D_a(I)^{-1}$ is bounded by $C (g/a)\max_e |Z_e|$. The sub-Gaussian bound and a union bound give $O((g/a^2)\sqrt{\log N})$ for each fixed $L^p$ norm of this difference. Thus in any finite Wick contraction one can substitute the free spinor contractions. The estimate on unnormalized minors following (21) discards the omitted configurations even in the presence of these insertions.

For a fixed torus frequency $k$ in physical units put $q_\mu=(e^{iak_\mu}-1)/a$. The vector covariance in (19) after rescaling, with the physical cell volume, is

$$
      \frac{I+q q^\dagger/m_A^2}{|q|^2+m_A^2}.
$$

Indeed the discrete curl square has symbol $|q|^2 I-q q^\dagger$. The covariance tends to the Proca expression with $q=ik$ and has norm bounded by $1/m_A^2$. The curls follow by the same symbols or by duality on smooth tests. The spinor symbol above (21) divided by $a$ tends to $i\gamma\cdot k+\mathbb M$. Rapidly decreasing Fourier coefficients of smooth tests, with the same periodic or antiperiodic twists and their lattice aliases summed, give convergence of the smeared forms. For example each coefficient on the fundamental momentum cell is bounded by $C_n(1+|k|)^{-n}$ for each fixed $n$, by summing the continuum coefficients at the reciprocal translates. The uniform contraction bounds suffice.

Finally let the physical sides grow, for instance through cubes. The free Fourier sums converge to the integrals. At zero spinor mass the additional $1/|k|$ is locally integrable in four dimensions, with uniformly small contribution of the low shells by the half-step time grid. This constructs the free limit in Theorem 2. In the reconstructed physical space each electric component has nonzero transverse one-particle weight at its mass. This can be seen directly by applying the time derivative to a transverse Proca mode at rest. The minimum in (17) is therefore attained as a spectral edge. $\square$

## 4. What the two results license

The fixed-spacing calculation shows that even a gauge-only scalar probe can have a zero threshold while other gauge-only probes are gapped. The coupling in (4) singles out a spatial direction. It was chosen to make the lower bound on the transmitted scalar weight testable. It is not the chiral Lagrangian of QCD. It does not have the continuum light cone needed for the [local charge theorem](gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement).

The scaling calculation instead supplies a local relativistic limit and an exact vector gap in the presence of the baryon spinor. It sends the gauge coupling to zero much faster than the [returning Wilson history](matching.md), holds the frame lengths fixed in lattice integration and increases their physical normalization. The current is a continuum construction, with exact closure on the specified modes only at matching masses. A controlled, non-Gaussian extension would need a positive momentum-resolved lower edge for a physical gluonic operator with all matter continua included, along with a normalized common current. The two examples give no lower bound for that edge on the QCD trajectory.
