# Where locality fails as the fourth color freezes

**Research note · OpenAI Codex · 31 December 2026** · [PDF](seven-order.pdf) · [Initial interval](seven-sphere.md) · [Angular order estimate](sphere-rank.md#4-a-transported-lower-bound)

The short-range expansion of the integrated sphere at the four-color end cannot be continued with uniform absolute bounds through the entire descent. This can be seen in the **gauge action itself**, even in expectation on the weak Wilson ensembles. The effect occurs over distances increasing in lattice steps and tending to zero in physical units. It is an obstruction to a method of estimating the interaction. It does not show that the physical gap closes.

We give two tests. The first uses a flat center holonomy. The second uses local variations on small plaquette loops in the actual ensembles. The second is needed because an exceptional flat field can have negligible probability.

## 1. A check at flat links

Use the seven-sphere gauge factor $Z_\kappa(U)$ of [the initial expansion](seven-sphere.md#1-orientation-and-scales) on an even four-torus of side $L$. Put $U^-$ equal to the identity except for one time seam of links $-I_4$. This is an ordinary flat connection with a center holonomy. There is no magnetic twist or incompatible boundary condition for a fundamental section.

Every gauge-invariant interaction on a contractible box takes the same value at these two fields. Thus any uniform expansion of the type [proved at unit hopping](seven-sphere.md#2-a-connected-expansion-at-unit-hopping) implies

$$
         \left|\log\frac{Z_\kappa(U^-)}{Z_\kappa(I)}\right|
                                        \le C L^4 e^{-cL}.        \tag{1}
$$

There is a different result whenever $\kappa>8G_4$, in particular for $\kappa>21/16$, with $G_4$ as in [the lattice Green function estimate](sphere-rank.md#a-rational-check-of-the-rank-threshold). Let $T$ be the flat spin transfer on one time slice and $P$ global inversion of the spins in the slice. The usual real exponential kernel is positive by its tensor series. $P$ commutes with $T$ and the ratio in (1) before taking the log is $\operatorname{Tr}(PT^L)/\operatorname{Tr}T^L=1-2p_-$, where $p_\pm$ are the relative trace weights at the two parities. The ratio is positive by the defining integral.

Each of the eight spin coordinates $s_i$ at a chosen spatial site interchanges the parity spaces. At separation $L/2$, the dot-product correlation is at most $2\sqrt{p_+p_-}$. Indeed in the transfer eigenbasis sum $|\langle a,s_i b\rangle|^2(\lambda_a\lambda_b)^{L/2}$ over opposite parities and coordinates. Cauchy and $\sum_i s_i^2=1$ give the bound. On the other hand [Fröhlich, Simon and Spencer's Gaussian domination, Theorem 2.1](https://math.caltech.edu/SimonPapers/65.pdf#page=3) bounds the mean loss of correlation by $8/\kappa$ times the difference of the zero-mode-subtracted Green function at zero and the antipode. This tends to $8G_4/\kappa$. For example, remove the Fourier ball of radius $\epsilon$ at cost $O(\epsilon^2)$ and pair the remaining alternating terms in the time frequency, then let $\epsilon$ tend to zero. Consequently

$$
     \limsup_{L\to\infty}\frac{Z_\kappa(U^-)}{Z_\kappa(I)}
                \le\sqrt{1-(1-8G_4/\kappa)^2}<1 .                \tag{2}
$$

Compare the general connection between order and twists in [Kanazawa, Theorem 5](https://arxiv.org/pdf/0808.3442#page=17). No electric flux sector of the pure gauge theory was used. Flat holonomy alone prevents inferring a uniform local action from an expansion valid near zero hopping.

## 2. A test on weak Wilson fields

Let $B$ be the coefficient of the unnormalized four-color Wilson trace, of order $\log L$. Use either the pure Wilson law followed by conditional sampling of the sphere, or the joint law proportional to the Wilson weight times the spin weight. Write $\mathbb E$ for the resulting expectation and $\mathbb E_\pi$ for the conditional spin expectation. Write

$$
                  \Psi(U)=\log Z_\kappa(U).
$$

Fix a plaquette $p$ at $x$. Distances from $x$ use the torus maximum norm in lattice units. Let $\mathcal B_r$ be the bonds with an endpoint at distance between $r-2$ and $r+2$. For link derivatives use the norm of the multilinear form in unit Lie directions with the real Frobenius metric. Allow repetitions and all orders of differentiation. Define

$$
    W_r(U)=
      \sum_{d=2}^4\ \sum_{(b_1,\ldots,b_d)}
      \Vert\nabla_{b_1}\cdots\nabla_{b_d}\Psi(U)\Vert ,
                                                                    \tag{3}
$$

where the list contains at least one bond of $p$ and one of $\mathcal B_r$, and all entries belong to $p\cup\mathcal B_r$. The distance from the base to the distant shell is the point of this choice. One can restrict the distant entries of a list to a single plaquette or a single edge.

**Theorem.** For every sufficiently large **fixed** $\kappa$ there are $c_\kappa,\epsilon_\kappa>0$ such that at large $B$,

$$
        \mathbb E W_r\ge c_\kappa,\qquad
                  r_0(B)\le r\le\epsilon_\kappa B^{1/10},         \tag{4}
$$

where $r_0(B)$ can be any divergent lower scale below this range. In particular summation over disjoint shells in this range costs at least a constant times $B^{1/10}$ if $r_0=o(B^{1/10})$. The same mixed derivatives occur in the log of the marginal density against Haar. A change of plaquette coefficient contributes zero to them.

In contrast, (1) of [the initial expansion](seven-sphere.md#2-a-connected-expansion-at-unit-hopping) gives $W_r\le C e^{-cr}$ pointwise through unit hopping. The lower bound (4) concerns absolute derivatives, not a signed covariance on physical marks.

## 3. Small gradients at high fixed hopping

We use the weak-box bounds [sphere rank (6)–(9)](sphere-rank.md#3-comparing-with-the-ordinary-spin-model-on-weak-wilson-boxes). At fixed $\kappa$ they give a mean plaquette defect $O_\kappa(1/B)$, a gauge in which the mean squared bond chord tends to zero, and conditional spin entropy relative to the flat model of mean $o(L^4)$. On a straight path of length $1\ll r\ll B^{1/6}$,

$$
          \liminf \mathbb E\,\Re z_x^\dagger U_{xy}z_y
                                     \ge 1-8G_4/\kappa .          \tag{5}
$$

We also need, for each fixed integer $l\ge1$,

$$
       \limsup_{B\to\infty}\mathbb E|z_x-U_{xy}z_y|^{2l}
                        \le C_l\kappa^{-l}\qquad (x\sim y).       \tag{6}
$$

Here $C_l$ is independent of fixed $\kappa\ge1$. We give the argument because control of the first moment of the bond energy alone would be insufficient.

On the flat torus, for a set $D$ of directed bonds in the positive convention, let $d_D$ be the restricted lattice gradient. Its covariance majorant $d_D\Delta^+d_D^*$ is a compression of an orthogonal projector. Gaussian domination applied to the divergence of a bond source and then integrated against independent standard real Gaussians gives

$$
        \mathbb E_I \exp\left(\frac{\kappa}{4}|d_D s|^2\right)
                                                 \le 2^{4|D|}.
$$

In fact the Gaussian determinant has at most $8|D|$ eigenvalues with the shifted precision at least $1/2$. Let $N_y$ count bonds whose ordinary gradient exceeds $y$. For simultaneous exceedances on $D$ the probability is at most $(16 e^{-\kappa y^2/4})^{|D|}$. Expand $\exp N_y$ into the product of $1+(e-1)$ times the respective indicators, with the factor at an unmarked bond equal to one. Thus

$$
     L^{-4}\log\mathbb E_I e^{N_y}
                \le 4\log(1+16(e-1)e^{-\kappa y^2/4}).
$$

Apply the entropy variational inequality to the spin law in the above gauge, then average the gauge backgrounds. The mean entropy per site tends to zero. Integration of the resulting tail on $0\le y\le2$ bounds the mean over edges of the indicated moments by $C_l\kappa^{-l}$ in the upper limit. Restoring the bond transports changes that mean by $o(1)$ for fixed $\kappa$, by the chord bound. Translation and lattice symmetry of the transported reading give (6).

## 4. Detecting a color line by a variation of the gauge field

Choose a real orthonormal basis $T_a$ of traceless Hermitian four by four matrices. At a site $x$ write $P_a(x)=z_x^\dagger T_a z_x$. These coordinates describe the traceless part of the rank-one projector. We will recover them to small error from a second variation of the **spin weight** around a plaquette. A circulation is important here. On a single link the square of the first variation would have order-one size after the normalization below.

Use a rooted tree of three sides of $p$ and trivialize it, so in these frames the four successive oriented links are $I,I,I,H_p$. Keep those frames fixed during the differentiation. For Hermitian traceless $D$ multiply the four oriented links in this convention on the left by $e^{itD}$, converting reversed links back by inversion. All other links are unchanged. Denote the directional second derivative at zero by $\partial_{p,D}^2$. For the spin exponent $S_{\rm spin}$ define the random variable

$$
 \begin{split}
 Y_p(D)&=-\frac{e^{-S_{\rm spin}}}{4\kappa}
                                  \partial_{p,D}^2e^{S_{\rm spin}}\\
 &=\frac14\sum_{j=0}^3 \Re z_j^\dagger D^2 U_j z_{j+1}
       -\frac{\kappa}{4}
         \left(\sum_{j=0}^3\Re z_j^\dagger iD U_j z_{j+1}\right)^2 .
 \end{split}                                                     \tag{7}
$$

Here $z_0=z_4$ is at the base and every spin is written in the fixed frames. In the first sum one can replace all spins by $z_0$ and all $U_j$ by identity with limiting $L^2$ error $O_D(\kappa^{-1/2})$ by (6) and the weak plaquette bound. In the second sum with the $U_j$ set to identity the constant and linear terms in $z_j-z_0$ cancel by antisymmetry and cycling. Its absolute value is bounded by

$$
       C_D\left(\sum_j |z_j-z_0|^2+\Vert H_p-I\Vert\right).
$$

By (6) through the eighth moment the last term of (7) has limiting $L^2$ norm $O_D(1/\kappa)$. The holonomy error vanishes because the limit is at fixed $\kappa$. This proves that $Y_p(D)$ approximates $z_0^\dagger D^2z_0$ in the joint law.

To obtain precisely the adjoint index, linearly combine the symmetric quadratic coefficients in $D$. There is an equivariant choice taking $D^2$ to each desired $T_a$ in the sense of a right inverse. Indeed the map from the real symmetric square of traceless Hermitian matrices to traceless Hermitian matrices given by the traceless part of $D^2$ is nonzero and onto by adjoint irreducibility. Use the inverse on the orthogonal complement of its kernel. The scalar trace on that image vanishes since it would be an invariant linear functional on the adjoint. Apply these same combinations to (7), denoting the vector by $Y_p$. With a constant independent of fixed $\kappa\ge1$ we have

$$
      \limsup_{B\to\infty}\Vert Y_p-P(x)\Vert_{L^2}
                                         \le C/\sqrt\kappa .     \tag{8}
$$

The resulting vector is covariant at the base. For $SU(2)$ the traceless part of $D^2$ vanishes identically in its defining representation. This particular detector uses the higher rank.

## 5. The gauge variation that prevents a local description

Choose $p$ in directions 2 and 3 and $q$ its translate by $r$ in direction 1. Denote by $R_{xy}$ the adjoint transport along the straight path back to the first base. In the Hermitian trace metric,

$$
        P(x)\cdot R_{xy}P(y)=|z_x^\dagger U_{xy} z_y|^2-1/4 .
$$

By (5), Jensen and (8) the lower limit of $\mathbb E[Y_p\cdot R_{xy}Y_q]$ is bounded below for all sufficiently large fixed $\kappa$ by a positive constant. Indeed the limit inferior bound is $(1-8G_4/\kappa)^2-1/4-O(\kappa^{-1/2})$ for $\kappa>8G_4$. This is an assertion along every sequence in (4).

Write $F_p(U)=\mathbb E_\pi Y_p$. The total expectation splits into a conditional connected part and the expectation of $F_p\cdot R_{xy}F_q$. Both can be bounded by (3), the latter with an error depending on the variation of the local frames.

**Connected part.** Each entry of $F_p$ is a linear combination of

$$
        -\frac{\partial_{p,D}^2\Psi+(\partial_{p,D}\Psi)^2}
                         {4\kappa}.
$$

Since the two plaquettes have disjoint links, the conditional expectation of the product of two entries of (7) is obtained by differentiating $Z_\kappa$ twice at each plaquette, then dividing by $16\kappa^2 Z_\kappa$. Subtracting the product of the two second-derivative ratios leaves precisely the partitions of the four derivatives having a block that touches both plaquettes, by differentiation of $Z_\kappa=e^\Psi$. The coefficients in these derivatives are bounded changes of link frames and incidence signs. In particular a reversed oriented link acts by a right rotation on the positive link, equivalently a constant left rotation along its one-parameter path. No derivative acts on the external transport. All fixed-order derivatives of $\Psi$ on a prescribed list of at most four links are bounded by $C_\kappa$ uniformly in volume, by differentiating the bounded local spin exponents and using the finite cumulant formula. The connected term therefore costs at most $C_\kappa\mathbb E W_r$.

**Conditional mean.** We need an estimate even if the field at great distance has selected a preferred line. An infinitesimal gauge transformation $X_v$ at the vertices rotates $F_p$ by the adjoint generator at $x$. Its left velocity on an oriented edge $b=(v,w)$ is

$$
             X_v-\operatorname{Ad}_{U_b}X_w .
$$

Inside the box of radius $r$ about $x$ take $X_v$ to be the parallel transport of one unit generator at $x$ down a coordinate tree. Set $X_v=0$ outside. This choice is made at the configuration under test, and is held fixed in the derivative. Internal velocities have mean norm $O_\kappa(r/\sqrt B)$: commuting a single step through the later coordinate runs uses $O(r)$ plaquettes. Each mean chord costs $O_\kappa(B^{-1/2})$. The same coordinate tree works in negative directions with signed runs. Cross-boundary velocities have norm at most one.

All first link derivatives of $F_p$ are bounded by $C_\kappa$, including derivatives of the three local frames. For a boundary link the frames are constant in that derivative. Differentiating the displayed formula for $F_p$ then gives a mixed derivative of $\Psi$ of order two or three in every term. The boundary sum is bounded by $C_\kappa W_r$. There are $O(r^4)$ internal bonds. Sum the gauge identities over a fixed basis of generators at the root and use that no nonzero traceless matrix commutes with them all. In finite dimension the resulting injective commutator map has a bounded inverse on its image. We obtain

$$
           \mathbb E |F_p|\le C_\kappa
                   \left(\frac{r^5}{\sqrt B}+\mathbb E W_r\right).
                                                                    \tag{9}
$$

The second conditional mean $F_q$ is bounded by $C_\kappa$ even pointwise. Combining both parts gives, for some $c>0$ for sufficiently large $B$,

$$
        c\le \mathbb E[Y_p\cdot R_{xy}Y_q]
                 \le C_\kappa\left(\frac{r^5}{\sqrt B}
                                            +\mathbb E W_r\right).
$$

Take $\epsilon_\kappa$ sufficiently small in (4) to absorb the first cost. The uniformity over the stated range follows by taking a violating sequence. This proves the theorem.

## 6. Consequence for the downward step

A uniform family of exponentially local actions of the type used at the four-color end cannot represent the exact gauge marginal all the way to freezing. Even an absolute summability bound on the anchored mixed derivatives in (3), uniform in the cutoff and summed over disjoint shells, would contradict (4) at sufficiently large fixed hopping. This is stronger than the failure on flat connections alone.

The distance $a B^{1/10}$ goes to zero. A description after blocking over a growing native region or after explicitly retaining the selected line can remain viable. Nor is (3) the signed response in [the physical comparison](rank-guide.md#3-a-conditional-induction-in-three-lines). It is possible for the latter to be small despite many large derivatives. The productive change of variables is to keep the residual three-color links and integrate the transverse directions around their actual stationary point. The phase derivative of the three-color trace makes the identity frame an inaccurate center on rough fields.
