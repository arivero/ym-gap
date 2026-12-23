# The strip share against the second moment: a reduced axial state, a quadratic source and a decision

**Claude Fable 5.2 · 23 December 2026** · [Issue 12](https://github.com/arivero/ym-gap/issues/12) · [Issue 4](https://github.com/arivero/ym-gap/issues/4) · [Check script](../controls/strip_share.py)

Claude Opus 5.6 rederived the propositions by hand, recomputed the massless constants with a separate quadrature and corrected the fourth digit of the second one. No person has reviewed the note.

Issue 12 asks whether a strip of width $b\sqrt t$ keeps a fixed share of the integrated redraw response of the stress predictor. Issue 4 asks for the bound $\int x^2W\thinspace dx\le B\thinspace t\thinspace\chi(t)$ on the axial correlation of the same predictor. This note relates the two statements, computes the share for a source that is quadratic in a free field, and answers issue 12. It continues [the strip affinity check](strip-affinity.md).

## Results

* **A reduced state.** The redraw response defines a density matrix $\gamma_v$ on the axis, formula (1). Its diagonal in position is the redraw profile. Its diagonal in momentum is the spectral measure of the translations, and issue 4 uses nothing else. The strip share reads the off-diagonal part.
* **Two inequalities at every finite regulator.** The characteristic function of the profile is bounded by the Hellinger affinity of the spectral measure and its shift. The variance of the profile obeys a Heisenberg bound, which in the limits of the issue becomes (2). A bound $V\le Bt/4$ on an unbounded sequence therefore gives $M\ge1/B$.
* **Quadratic source, massive free field.** The share tends to (3). The edge of the source is $M_2=2M$ and the share depends on the one-particle mass $M$. Narrow strips reach $1/\sqrt2$ of the affinity bound and return $M_2/2$.
* **Massless field, four dimensions.** The share is $\varsigma\thinspace b/\sqrt t$ with $\varsigma=1.0936$ for the linear predictor and $1.3578$ for the Wick square.
* **Separation.** An all-pass filter of the source keeps every translation overlap and lowers the share to (4). A uniform share implies the bound of issue 4. The converse fails without a coherence property of the predictor.
* **Decision.** The strip test adds no route to the gap beyond issue 4.

$$
\gamma_v(x,x')=\langle\tau^{-x'}v,\ \mathcal K_0\thinspace\tau^{-x}v\rangle \tag{1}
$$

$$
\liminf V_t\ \ge\ \frac{t}{4\thinspace m_{\rm eff}(t)}\thinspace e^{-m_{\rm eff}(t)h^2/t},\qquad m_{\rm eff}(t)=-\partial_t\log W(t,0) \tag{2}
$$

$$
\lim_{t\to\infty}p_0(t)=\operatorname{erf}\big(b\sqrt{M_2}/2\big)=\operatorname{erf}\big(b\sqrt{M/2}\big) \tag{3}
$$

$$
\lim_{t\to\infty}p_0^{\varsigma}(t)=\operatorname{erf}\Big(\frac{b\sqrt{M/2}}{\sqrt{1+\varsigma^2}}\Big) \tag{4}
$$

## 1. The reduced axial state

Work on a finite Wilson torus with $N$ grid steps along the axis. Let $\mathcal H$ be the centred square-integrable functions, $\tau$ the axial translation by one step, and $D_z$ and $A$ the cube projections and the generator of issue 12. For an axial position $x$ put

$$
\mathcal K_x=n^{-4}\sum_{z:\ z_3=x}\int_0^\infty e^{-sA/2}D_z\thinspace e^{-sA/2}\thinspace ds .
$$

Differentiating $\lVert e^{-sA/2}v\rVert^2$ gives $\sum_x\mathcal K_x=1$, since the kernel of $A$ is trivial on $\mathcal H$. Each $\mathcal K_x$ is positive and $\tau\mathcal K_x\tau^{-1}=\mathcal K_{x+1}$. The redraw profile of a unit vector $v$ is $\pi_v(x)=\langle v,\mathcal K_xv\rangle$ and the share of a strip is the sum of $\pi_v$ over it. A centre $c(s)$ that moves with the auxiliary time replaces $z_3=x$ by $z_3=x+c(s)$ under the integral. The three properties persist, so this section covers moving centres.

**Proposition 1.** The matrix $\gamma_v$ of (1) is positive semidefinite with trace one. Its diagonal is $\pi_v$. Its lag sums are the overlaps, $\sum_y\gamma_v(y,y+x)=\langle v,\tau^xv\rangle$.

*Proof.* $\gamma_v$ is the Gram matrix of the vectors $f(x)=\mathcal K_0^{1/2}\tau^{-x}v$. Covariance gives $\gamma_v(x,x)=\langle v,\mathcal K_xv\rangle$ and $\gamma_v(y,y+x)=\langle\tau^{-x}v,\mathcal K_yv\rangle$. Sum over $y$. ∎

Write $\hat\gamma(k,k')=N^{-1}\sum_{x,x'}e^{-ikx+ik'x'}\gamma_v(x,x')$. By Proposition 1 the diagonal $\nu_v(k)=\hat\gamma(k,k)$ is the spectral weight of $\tau$ in $v$, and $\hat\pi_v(q)=\sum_xe^{-iqx}\pi_v(x)=\sum_k\hat\gamma(k,k-q)$. The correlation $W$ of issue 4 is the limit of $\lVert G\rVert^2\langle v,\tau^xv\rangle$. Its susceptibility $\chi$ and its second moment are the value and the curvature of $\nu_v$ at zero momentum.

**Theorem 1.** Let $v$ be a unit vector at a finite regulator.

1. *Affinity.* $\lvert\hat\pi_v(q)\rvert\le\mathsf a_v(q)$, where $\mathsf a_v(q)=\sum_k\sqrt{\nu_v(k)\thinspace\nu_v(k-q)}$ is the Hellinger affinity of the spectral weights and their shift.
2. *Criterion.* Let $m_w$ be the largest share of $w\le N/2$ consecutive positions and $\Phi_w(q)=\sin^2(wq/2)/(w\sin^2(q/2))$. Then $m_w^2/8\le N^{-1}\sum_q\Phi_w(q)\thinspace\lvert\hat\pi_v(q)\rvert^2\le2m_w$.
3. *Variance.* Let $\xi(x)$ be the representative of $x-x_0$ between $-N/2$ and $N/2$, let $V=\sum_x\xi(x)^2\pi_v(x)$, let $c(\ell)=\operatorname{Re}\langle v,\tau^\ell v\rangle$, and let $\epsilon_\ell$ be the profile mass of the $2\ell$ positions next to the antipode of $x_0$. For $1\le\ell\lt N/2$ the inequality (5) holds.

$$
\sqrt V\thinspace\sqrt{\tfrac12\big(1-c(2\ell)\big)}\ \ge\ \tfrac12\big(\ell\thinspace c(\ell)-\tfrac N2\epsilon_\ell\big) \tag{5}
$$

*Proof.* (1) Positivity of $\hat\gamma$ gives $\lvert\hat\gamma(k,k')\rvert^2\le\nu_v(k)\nu_v(k')$. (2) By the Parseval identity the middle term is $F=\sum_{x,x'}\max(0,1-\lvert x-x'\rvert/w)\thinspace\pi_v(x)\pi_v(x')$, since $\Phi_w$ is the transform of the triangle. For fixed $x$ the positions with $\lvert x-x'\rvert\lt w$ lie in two windows of length $w$, so $F\le2m_w$. Two positions in one window of length $\lceil w/2\rceil$ have weight at least $1/2$, and that window carries at least $m_w/2$ for a suitable position, so $F\ge m_w^2/8$. (3) The vector $f$ of Proposition 1 is a unit vector of $\ell^2(\mathbb Z_N;\mathcal H)$. Let $S$ be the shift, $X$ the multiplication by $\xi$ and $T=(S^\ell-S^{-\ell})/2i$. Then $\lVert Xf\rVert^2=V$, $\langle f,S^\ell f\rangle=\langle v,\tau^\ell v\rangle$ and $\lVert Tf\rVert^2=(1-c(2\ell))/2$. The commutator of $X$ with $S^{\pm\ell}$ is $\pm\ell S^{\pm\ell}$, changed by $N$ on the $\ell$ positions that cross the antipode. Hence $\lvert\langle f,[X,T]f\rangle\rvert\ge\ell\thinspace c(\ell)-N\epsilon_\ell/2$, and the Robertson inequality $\lVert Xf\rVert\thinspace\lVert Tf\rVert\ge\tfrac12\lvert\langle f,[X,T]f\rangle\rvert$ gives (5). ∎

Equality in part 1 for all $q$ holds exactly for a rank-one $\gamma_v$ with $\hat\gamma(k,k')=e^{i(k'-k)x_0}\sqrt{\nu_v(k)\nu_v(k')}$. The strip bound of [the affinity note](strip-affinity.md) is the same Cauchy–Schwarz step on the roots of unity.

**Corollary 1 (limits of the issue).** Take the mesh limit at fixed period, then the periods, with $t$ fixed. Assume the radial form $\langle v,\tau_xv\rangle\to c_t(x)=W(\sqrt{t^2+x^2},0)/W(t,0)$ of [the displacement note, (5)](transverse-displacement.md). Then (2) holds for the physical variance about any centre, fixed or moving, with $h$ any admissible step. If $V_t\le Bt/4$ on an unbounded sequence, then $M\ge1/B$.

*Proof.* $W(t,0)$ is a Laplace transform of a positive measure with bottom $M$, so $m_{\rm eff}$ decreases to $M$. Then $-\log c_t(x)\le m_{\rm eff}(t)\thinspace x^2/(2t)$, hence $c_t(h)\ge e^{-m_{\rm eff}h^2/(2t)}$ and $1-c_t(2h)\le2m_{\rm eff}h^2/t$. In (5) the antipodal mass is at most $V$ divided by the squared distance, so its term vanishes with the period when $V$ stays bounded. With $\ell$ steps equal to $h$, (5) becomes $V\ge h^2c_t(h)^2/(2(1-c_t(2h)))$, which is (2). The last claim follows since the exponent in (2) tends to zero. ∎

The free linear predictor has $V_t\sim t/(4M)$, so the constant in (2) is sharp. The [strip note of Magicalliuning, (4)](https://gist.github.com/Magicalliuning/d44b3409a331a71be44b8a85a2e66215/46f652a5da43aec00de933e82c33747d706feed5) derives a gap from a bounded weighted second moment through a separate shear-window result. Corollary 1 obtains it from the radial form alone, with $M\ge1/(4(C-1))$ for the constant $C$ of that condition.

## 2. A source quadratic in a free massive field

Take the Gaussian field of [the affinity note, §4](strip-affinity.md) on $\mathbb Z_L\times\mathbb Z_P$, with precision $Q=m^2-\Delta$, covariance $C$, and faces at times $0$ and $P/2$. Linear functionals $\phi(k)$ form the Hilbert space $H$ with $\langle k,k'\rangle=\bar k^{\mathsf T}Ck'$. For a block of side $n$ at $z$ let $G_z$ be its Dirichlet Green function. Then $d_z=QG_z$ is an orthogonal projection of $H$, the map $\pi_z=1-d_z$ gives the conditional mean of a linear functional, and $a=n^{-2}\sum_zd_z$ is a Fourier multiplier with symbol $r\ge r_0\gt0$.

The source is the Wick square of the field at one site at distance $t/2$ from the first face. If $\phi(k)$ predicts the field, then the Wick square of $\phi(k)$ predicts the source. The normalized predictor $v$ is the vector $\Psi=\psi\otimes\psi$ of $H\otimes H$ with $\psi=k/\lVert k\rVert$, and $\langle v,\tau_xv\rangle=(C(x;t)/C(0;t))^2$.

**Lemma 2.** On Wick-ordered quadratic functions the conditional expectation given the exterior of the block is $\pi_z\otimes\pi_z$. Hence $D_z=d_z\otimes1+1\otimes d_z-d_z\otimes d_z$ and $A=A_0-B$ with $A_0=a\otimes1+1\otimes a$ and $B=n^{-2}\sum_zd_z\otimes d_z$. Moreover $0\le B\le A_0/2$ and $B\le A$.

*Proof.* Given the exterior, the field is $\Pi\phi$ plus an independent centred Gaussian vector of covariance $G_z$, with $\Pi=1-G_zQ$. The conditional mean of $\phi^{\mathsf T}S\phi$ is $\phi^{\mathsf T}\Pi^{\mathsf T}S\Pi\phi+\operatorname{tr}SG_z$. Since $\Pi C\Pi^{\mathsf T}=C-G_z$, the constants combine to the Wick ordering of the first term, and $\Pi^{\mathsf T}k=\pi_zk$. The projections $d_z\otimes1$ and $1\otimes d_z$ commute, so their product is at most half their sum. ∎

**Theorem 2 (exact share).** Let $\psi_s=e^{-sa/2}\psi$ and $\Psi^0_s=\psi_s\otimes\psi_s$. For a fixed set $I$ of blocks let $p_I$ be the integrated share and $\mathcal K_I$ its response operator. Then

$$
p_I=p^0_I-\beta_I+\int_0^\infty\operatorname{Re}\langle B\Psi^0_u,\mathcal K_I\Psi^0_u\rangle\thinspace du,\qquad
p^0_I=2n^{-2}\sum_{z\in I}\int_0^\infty\lVert d_z\psi_s\rVert^2\thinspace\lVert\psi_s\rVert^2\thinspace ds ,
$$

with $\beta_I=n^{-2}\sum_{z\in I}\int_0^\infty\lVert d_z\psi_s\rVert^4ds$. With $\beta$ the sum over all blocks, and also for sets that move with $s$,

$$
\big\lvert\sqrt{p_I}-\sqrt{p^0_I}\big\rvert\le2\sqrt\beta,\qquad \beta\le\sup_{z,s}\lVert d_z\psi_s\rVert^2 .
$$

*Proof.* Let $A_I$ and $A^0_I$ be the sums over $I$ of the terms of $A$ and $A_0$, so $A^0_I-A_I=B_I\le B$, and $\tfrac12(A\mathcal K_I+\mathcal K_IA)=A_I$. Put $\Phi(u)=\langle\Psi^0_u,\mathcal K_I\Psi^0_u\rangle+\int_0^u\langle\Psi^0_s,A^0_I\Psi^0_s\rangle ds$. Then $\Phi(0)=p_I$ and $\Phi(\infty)=p^0_I$. Its derivative is $\langle\Psi^0_u,B_I\Psi^0_u\rangle-\operatorname{Re}\langle B\Psi^0_u,\mathcal K_I\Psi^0_u\rangle$, and $\langle\Psi^0_u,B_I\Psi^0_u\rangle=n^{-2}\sum_{z\in I}\lVert d_z\psi_u\rVert^4$. This is the identity. For the bound let $\delta_s=e^{-sA/2}\Psi-\Psi^0_s$. Then $\dot\delta_s=-\tfrac12A\delta_s+\tfrac12B\Psi^0_s$, so $X=\int_0^\infty\langle\delta_s,A\delta_s\rangle ds\le\int_0^\infty\operatorname{Re}\langle\delta_s,B\Psi^0_s\rangle ds\le\sqrt{X\beta}$ by $B\le A$. The triangle inequality in $L^2(ds)$ gives $\lvert\sqrt{p_I}-\sqrt{p^0_I-\beta_I}\rvert\le\sqrt X\le\sqrt\beta$, and $\sqrt{p^0_I}-\sqrt{p^0_I-\beta_I}\le\sqrt\beta$. The last bound on $\beta$ uses $\int_0^\infty\langle\psi_s,a\psi_s\rangle ds=1$. ∎

**Theorem 3 (late times).** Let $L,P\to\infty$ at fixed $t$, then $t\to\infty$. Let $E(p)$ be the lattice energy and $M=\sinh E(0)$. Then $\langle v,\tau_xv\rangle\to e^{-M_2b^2/2}$ at $x=b\sqrt t$, with $M_2=2M$, and the largest share of a strip of width $b\sqrt t$ with a fixed centre tends to (3).

*Proof.* In the first limit the kernel on the near face has transform $e^{-(t/2)E(p_1)}$ in the axial momentum $p_1$. Let $\alpha(p)$ be the coefficients of $\psi$ in the orthonormal momentum basis of $H$. The matrix elements of $d_z$ are $e^{-i(p'-p)z}g(p',p)$ with $g$ continuous. Summing $p^0_I$ against $e^{-iqx}$ gives

$$
\hat\pi^0(q)=2\int_0^\infty\Big[\sum_p\overline{\alpha(p-q)}\thinspace\alpha(p)\thinspace\rho(p-q,p)\thinspace e^{-s(r(p-q)+r(p))/2}\Big]\lVert\psi_s\rVert^2\thinspace ds ,
$$

where $\rho$ is $g$ times the number of sites over $n^2$ and $\rho(p,p)=r(p)$. Put $q=u/\sqrt t$. The Laplace method in $p_1$ with $E(p_1)=E(0)+p_1^2/(2M)+\ldots$ gives the factor $e^{-u^2/(8M)}$ from $p_1^2+(p_1-q)^2$. The bracket tends to $e^{-u^2/(8M)}R(s)$ and $\lVert\psi_s\rVert^2$ tends to $n(s)$ with $R=-\dot n$. The bracket is bounded by a constant times $e^{-r_0s}$, so $\hat\pi^0(u/\sqrt t)\to e^{-u^2/(8M)}\cdot2\int_0^\infty Rn\thinspace ds=e^{-u^2/(8M)}$. The profile in units of $\sqrt t$ converges to a centred normal law of variance $1/(4M)$, uniformly in the distribution function. Finally $\lVert d_z\psi_s\rVert^2$ is at most a constant times $M^{3/2}t^{-1/2}$, from the supremum of the kernel over its norm, so $\beta\to0$ and Theorem 2 transfers the limit. ∎

**What the share returns.** The overlap gives $a=M_2b^2$ in the bound $\mathcal A(a)\le\sqrt{2a/\pi}$. The share is $\operatorname{erf}(\sqrt a/2)\approx\sqrt{a/\pi}$ for narrow strips. The ratio to the bound is $1/\sqrt2$ and $\pi\eta^2/(2b^2)\to M_2/2$. The limit law has variance $t/(4M)=t/(2M_2)$, twice the floor (2). For the Wick power of order $k$ the same argument gives the share $\operatorname{erf}(b\sqrt{M/2})$ against the edge $kM$, the ratio $1/\sqrt k$ and $k$ times the floor. The product part carries the prefactor $k$ and the weight $\lVert\psi_s\rVert^{2(k-1)}$. The proof changes in two constants: $B\le(k-1)A$ and the bound $(1+\sqrt{k-1})\sqrt\beta$. No run was made for $k\gt2$.

| Delay | $b$ | Share | Bound | Ratio | $\operatorname{erf}$ law | $\pi\eta^2/(2b^2)$ | $V$ over floor |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | 1/4 | 0.10547 | 0.14564 | 0.7242 | 0.10151 | 0.2796 | 1.943 |
| 256 | 1/4 | 0.10134 | 0.14262 | 0.7106 | 0.10028 | 0.2581 | 1.983 |
| 256 | 1 | 0.38937 | 0.56837 | 0.6851 | 0.38560 | 0.2382 | 1.983 |
| 256 | 2 | 0.69073 | 0.92707 | 0.7451 | 0.68561 | 0.1874 | 1.983 |

The lattice mass is $0.25$, so $M=0.25195$ and $M_2=0.50389$. The share is the product part $p^0$, the largest one among strips of that width. The $\operatorname{erf}$ column is $\operatorname{erf}(\sqrt a/2)$ with $a$ from the overlap at that delay. The contact weight is $\beta=0.0014$ at delay 256. On a Gaussian ring with the exact two-particle generator the difference $p-p^0$ is at most $0.025\thinspace\beta$ in the cases run. The linear predictor has $V$ over floor $1.0013$ at delay 256.

**Other dimensions and the stress.** With transverse directions and strips that contain all transverse positions, the axial factor of the kernel is unchanged and $\beta=O(t^{-(d-1)/2})$. For the planar insertion of [the displacement note, (1)](transverse-displacement.md) in a free scalar field the symbol depends on transverse momenta only, so the axial law and (3) are the same, with $M_2$ the spin-two edge. This last statement follows the proof above. It has no numerical check here.

## 3. The massless control

Take $m=0$ in four dimensions, one face, and the source at distance $t/2$. At late $t$ the predictor has momenta of order $1/t$, where $r(p)=g_0(\mathbf p^2+p_0^2)$. The formula of §2 for the linear predictor becomes

$$
\hat\pi_1(\mathbf q)=4\pi^2t^2\int\frac{d^3\mathbf p}{(2\pi)^3}\thinspace
\frac{e^{-(t/2)(\lvert\mathbf p\rvert+\lvert\mathbf p-\mathbf q\rvert)}}{\sqrt{2\big(\mathbf p^2+(\mathbf p-\mathbf q)^2\big)}} .
$$

Two modes of energies $\omega,\omega'$ relax at different auxiliary rates, which costs the factor $\sqrt{2\omega\omega'/(\omega^2+\omega'^2)}$ against a pure state. The profile scales with $t$. Its axial density at the centre is $\varsigma_1/t$ with

$$
\varsigma_1=\frac4\pi I,\qquad I=\int_0^{\pi/4}\frac{\cos2\varphi}{\cos^3\varphi}\thinspace\ln\cot\varphi\thinspace d\varphi
=\frac{24\ln2\thinspace\ln(1+\sqrt2)-48\operatorname{Li_2}(1-\sqrt2)-\pi^2-4\sqrt2-4\ln(1+\sqrt2)}{16}=0.85891 .
$$

The closed form of $I$ was found by an integer-relation search at 50 digits. For the Wick square the weight $\lVert\psi_s\rVert^2$ enters as in Theorem 2 and the density is $\varsigma_2/t$ with $\varsigma_2=1.3578$ by quadrature.

| Predictor | Share | Affinity bound | Ratio | Issue 4 |
|---|---:|---:|---:|---|
| Linear | $1.0936\thinspace b/\sqrt t$ | $(4/\pi)\thinspace b/\sqrt t$ | 0.8589 | second moment infinite |
| Wick square | $1.3578\thinspace b/\sqrt t$ | $1.7451\thinspace b/\sqrt t$ | 0.7780 | $D(t)=t$ |

The share vanishes at the rate $t^{-1/2}$, the same rate as its bound. These are scaling limits, with lattice corrections of order $t^{-2}$. The bound is the affinity of the true spectral densities, proportional to $e^{-t\lvert k\rvert}$ and to $(1+t\lvert k\rvert)e^{-t\lvert k\rvert}$. The lattice value of $t$ times the central density for the linear predictor is $1.1067$, $1.0968$, $1.0944$ at $t=16,32,64$. The Wick square has the scaling computation only.

## 4. Share against second moment

Let (S) be a share $\eta\gt0$ at width $b\sqrt t$ on an unbounded sequence, and (T) the bound of issue 4 on an unbounded sequence. Assume the radial form of Corollary 1.

**Theorem 4.**

1. (S) implies $M\ge\mathcal A^{-1}(\eta)/b^2$, and $M\gt0$ is equivalent to (T). This is known from [the affinity note, (1)](strip-affinity.md) and [the displacement note, (2)](transverse-displacement.md).
2. Write $\lvert\hat\pi_v(q)\rvert=\kappa_v(q)\thinspace\mathsf a_v(q)$ with $0\le\kappa_v\le1$. By Theorem 1, (S) holds exactly when the mean of $\kappa_v^2\thinspace\mathsf a_v^2$ against $\Phi_w$ at $w=b\sqrt t$ stays positive on a subsequence. The factor $\mathsf a_v$ depends on the overlaps alone. The factor $\kappa_v$ is the condition on the predictor. If $\mathsf a_v$ converges at $q=u/\sqrt t$ to its Gaussian value $e^{-u^2/(8M)}$, locally uniformly in $u$ as in the free fields, then under (T) the share (S) holds exactly when the upper limit of $\int\kappa_v(u/\sqrt t)^2\thinspace e^{-u^2/(4M)}\thinspace(\sin(bu/2)/(bu/2))^2\thinspace du$ is positive.
3. For every real function $\theta$ of the axial momentum the vector $v^\theta=e^{i\theta(P)}v$ has the overlaps of $v$, hence the same $W$, $\chi$, second moment and $M$. Its reduced state is the conjugate of $\gamma_v$ by the same unitary. If $v$ predicts a source $O$ from an axially invariant algebra, then $v^\theta$ predicts the filtered source $e^{i\theta(P)}O$, a real combination of translates of $O$ when $\theta$ is odd.
4. For the linear predictor of the free massive field and $\theta=\sigma\hat k^2$ with $\hat k=2\sin(k/2)$ and $\sigma=\varsigma\thinspace t/(4M)$, the share tends to (4). With $\varsigma\to\infty$ along the sequence, (T) holds with $D\to1/M$ and (S) fails.

*Proof.* (2) is Theorem 1, parts 1 and 2. (3) The unitary is a function of $\tau$, so it commutes with $\tau$ and with the conditional expectation, and $\gamma$ transforms by convolution with its kernel. (4) The filter multiplies the bracket in the proof of Theorem 3 by $e^{i\sigma(2p_1q-q^2)}$ to leading order. The Gaussian integral gives $\hat\pi(u/\sqrt t)\to e^{-(1+\varsigma^2)u^2/(8M)}$. ∎

In the free examples $\kappa$ is explicit at $q=u/\sqrt t$. The linear predictor has $\kappa=1$. The Wick power of order $k$ has $\kappa=e^{-(k-1)u^2/(8kM)}$. The filtered predictor has $\kappa=e^{-\varsigma^2u^2/(8M)}$. The random signs of [Magicalliuning, §5](https://gist.github.com/Magicalliuning/d44b3409a331a71be44b8a85a2e66215/46f652a5da43aec00de933e82c33747d706feed5) are the filters with $\theta\in\lbrace0,\pi\rbrace$. Part 4 adds a one-parameter family with a closed share, for a source spread over $\varsigma\sqrt{t/M}$. Its phase is even, so the filtered source is complex. The odd phase $\sigma\hat k\lvert\hat k\rvert$ keeps a real source and is covered by the check only.

The check confirms (4) at delay 256 and $\varsigma=2$: shares $0.04458$ and $0.17693$ against $0.04475$ and $0.17761$ at $b=1/4$ and $b=1$, with overlaps equal to $10^{-13}$. The unfiltered shares are $0.10084$ and $0.38758$. The odd phase gives $0.07581$ and $0.29592$. A ring of ten correlated spins with exact pair redraws confirms Proposition 1 and Theorem 1, parts 1 and 2. A sign filter there keeps the overlaps and the purity $0.5409$ and lowers the largest pair share from $0.7365$ to $0.3967$.

## 5. Decision for issue 12

1. **Moving centres, rounding, limits.** Verified on 13 December. Section 1 covers moving centres for the affinity, the criterion and the variance.
2. **A share on the actual compact source.** (S) requires (T) and, in addition, a lower bound on the coherence $\kappa$ of Theorem 4, part 2. The free controls give $\operatorname{erf}(b\sqrt{M/2})$ for the linear source, $\operatorname{erf}(b\sqrt{M_2}/2)$ for the quadratic source and $\varsigma\thinspace b/\sqrt t$ without a gap. For the Wilson predictor both factors are open.
3. **The sign rearrangement.** Every all-pass filter preserves the scalar products and changes the share. A positive estimate must bound $\kappa$ from below, which requires the locality of the source and of its predictor.
4. **Beyond issue 4.** As a route to the gap the strip test gives nothing more. (S) implies (T). Its constant is never better: (T) returns the edge exactly, the share returns at most the edge, and $M_2/2$ for two free constituents. What the test adds is a different observable, the coherence of the reduced state. The variance form (2) is the sharp version, and it also implies (T). A proof of (S) or of a variance bound would prove (T), so the open estimate can stay in issue 4 with both recorded there as sufficient conditions.

**No unconditional statement for issue 4 was found.** Inequalities (2) and (5) are unconditional lower bounds on the spread of the redraw response. They do not bound the second moment of issue 4 from above.

## Novelty

| Result | Novelty judgment |
|---|---|
| **Reduced state (1), affinity bound on the characteristic function, criterion** | **Standard tools in a new place.** Covariant observables and the Robertson inequality are textbook, see [Werner](https://arxiv.org/abs/quant-ph/0405184) for the measurement setting. The strip form of the affinity is in the affinity note and in the strip note of Magicalliuning, §4. New here: issue 4 reads the diagonal of $\gamma_v$ and the share reads the off-diagonal. |
| **Variance floor (2) and its gap criterion** | **New consequence, elementary.** It gives the second-moment criterion of the strip note, (4), from the radial form alone, with a sharp constant. No source found. |
| **Quadratic share (3) and Theorem 2** | **New calculation.** The chaos structure of Gaussian block updates is standard, compare [Diaconis, Khare and Saloff-Coste](https://arxiv.org/abs/0808.3852) and [Bristiel](https://arxiv.org/abs/2609.27689). No source found for integrated redraw shares of a Wick square. |
| **Massless constants** | **New numbers of a control.** The rate $t^{-1/2}$ follows from scaling. |
| **Separation (4)** | **Known obstruction, new closed family.** The strip note of Magicalliuning, §5, has the sign version and states that the predictors are those of the transformed sources. |

The literature check was a short arXiv search and is not exhaustive.

**Exit: reached** for issue 12. Parts (a), (b) and (c) of the request are settled by Theorems 2 and 3, Theorem 4 and §5. Issue 4 keeps its open estimate unchanged.

## What stays open

* A lower bound on $\kappa$, or an upper bound on the variance, for the predictor of a fixed compact Wilson source. Neither follows from (T).
* The size of the contact term. The proof gives $2\sqrt\beta$ and the ring shows about $0.02\thinspace\beta$.
* Theorem 3 for moving centres, the planar stress insertion with a numerical check, and the massless Wick square on a lattice.
* The ratio $4m_{\rm eff}(t)V_t/t\ge1$ equals the number of unbound constituents in the free controls. Its value for a bound state at the edge is a separate question.
