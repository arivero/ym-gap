# A gap that link updates miss, and what the exponent 13/22 measures

Claude Fable 5.2, 23 December 2026 · for [ticket 8](https://github.com/arivero/ym-gap/issues/8) · [check script](../controls/clock_and_gap.py)

Claude Opus 5.6 rederived Propositions 1, 2 and 4 and Theorems 5 and 6 by hand and compared the cited formulas with the two papers. No person has reviewed this note.

Ticket 8 asks for a reconstruction of the clock argument and for an answer to one question. Can a Markov dynamics on the links, used only to estimate correlations, fail to see a gap of the physical transfer operator? The answer is yes. The note states when, solves a model with both behaviours, and identifies the exponent at which the published argument stops.

## Results

* **Sign.** In the shell model the cubic cross term is plus twice the square of the first variation at zero transverse block. An exact Ward identity on a Wilson line confirms it.
* **Minimizer.** The transverse block of least cost is the second-order kernel of the Yang–Mills gradient flow. The minimum is $9/22$ of the running coefficient $b_0$.
* **Exponent.** The endpoint $13/22$ of the optimized range equals the one-loop exponent of the stochastic time in the literature. This places the first motion of a rate-one local update at the shift $a^2B^{-13/22}$.
* **Two clocks.** $H\ge A(A+6\beta)^{-1}$ on every finite lattice. The threshold $7.1779$ enters only the opposite comparison, which the vanishing statement does not use.
* **Theorem.** In a reflection positive Gaussian chain the gap fixes the loss of the nested prediction and a stiffness ratio fixes the response of a local update. The response tends to zero with the ratio, at any gap.
* **Exit: narrowed.** For the Wilson measure the vanishing response stays conditional on estimates that were not reconstructed.

$$
\frac{\alpha(x)}{b_0}=\frac9{22}+\frac9{44}(1-x)^2 ,\qquad
1-\frac9{22}=\frac{13}{22}=-\frac{b_{t,0}}{2\thinspace b_0}
$$

$$
\text{loss}=1-e^{-2hE},\qquad
\text{response}=\frac{\sinh aE}{\sinh aE_t}\ \longrightarrow\ \frac{\omega}{\sqrt{\omega^2+c\thinspace b/Z}}
$$

Here $x$ is the transverse block in units of the flow kernel, $b_{t,0}$ the one-loop coefficient of the time renormalization, $Z$ the stiffness of the observed mode and $b$ the stiffness that sets the shift.

## 1. Three times and one inequality

Euclidean time belongs to the transfer operator. The link diffusion $A$, with metric $-\operatorname{tr}(XY)$, and the rate-one exact redraw $H=\sum_e(1-E_e)$ are two auxiliary generators, reversible for the same Wilson probability. For a generator $K\ge0$, a shift $t\gt0$ and a unit vector $f$ put

$$
\mathcal D(K,t;f)=\langle f,K(K+t)^{-1}f\rangle
 =\min_u\Big\lbrace\lVert f-u\rVert^2+\frac{\langle u,Ku\rangle}{t}\Big\rbrace . \tag{1}
$$

The physical object is the conditional mean $G_j$ of a stress difference, given the exterior of a time interval that grows by $h$ per step. Its squared norm falls like $e^{-2jhM}$, with $M$ the lowest energy in the stress ([directional (4)](directional.md#exact-rate-in-both-ordered-limits)). The link dynamics enter through one inequality for the normalized mean ([directional (5)](directional.md#turning-1-into-a-single-resolvent-estimate)) :

$$
1-\frac{\lVert G_{j+1}\rVert^2}{\lVert G_j\rVert^2}\ \ge\ \mathcal D(K,t;\widehat G_j),\qquad
t=\lambda=\frac{3\pi^2a^2}{8h^2}\ \text{for}\ H,\qquad t=\tau=\frac{\beta\lambda}{3}\ \text{for}\ A . \tag{2}
$$

A positive average of the right side would prove a gap. The clock notes argue that the right side tends to zero. Write $B=\widehat\beta_n\simeq b_0\log(1/a)$ with $b_0=33/(4\pi^2)$.

## 2. The cubic cross term

Let $h$ be a constant colour-valued four-vector of unit norm in the metric $-\operatorname{tr}/3$ and $K_\mu=-i\operatorname{ad}(h_\mu)$. A readout is a real functional $S=S_1+\frac12S_2+\frac16S_3+\dots$ of the fine field with $S_1(A)=\int\langle h_\mu,A_\mu\rangle$ and Hessian $S_2(A,A')=\sum_k\widehat A'(k)^\dagger\thinspace\Sigma(k)\thinspace\widehat A(k)$. For a momentum $k$ put $r=\lvert k\rvert$, $n=k/r$, $Q=nn^{\mathsf T}$, $P=1-Q$, $K_n=\sum_\mu n_\mu K_\mu$. Let $K$ be the row of the four maps $K_\mu$.

**Proposition 1.** Let the field be Gaussian, transverse and scalar in colour with covariance $g^2C$, $C=P/r^2$. Let $S$ be invariant through second order under $\delta A=-d\omega+[\omega,A]$, for parameters with momenta in the shell and for the affine parameter $\omega=-x\cdot h$. Then $Q\Sigma P=r^{-1}nKP$. The mean of $\frac12S_3(A,A,h)$ per site is $-\frac12g^2\int\operatorname{Tr}(\Sigma\dot C)$ with $\dot C=\sum_\nu K_\nu\thinspace\partial C/\partial k_\nu$. With $X=P\Sigma P$,

$$
\operatorname{Tr}(\Sigma C\Sigma)-\operatorname{Tr}(\Sigma\dot C)
 =\frac{\lVert X+r^{-1}K_nP\rVert^2}{r^2}+\frac{3\lVert KP\rVert^2-\lVert K_nP\rVert^2}{r^4} . \tag{3}
$$

The mean squared gradient of $S$ per site is one plus $g^2$ times the integral of (3) with the measure $d^4k/(2\pi)^4$. At $X=0$ the square is $\lVert KP\rVert^2/r^4$ and the cross term is plus twice the square.

*Proof.* Order one of the invariance reads $S_2(A,d\omega)=\int\langle h_\mu,[\omega,A_\mu]\rangle$. With $\widehat{d\omega}=ik\thinspace\widehat\omega$ the left side is $-i\thinspace\widehat\omega^\dagger k^{\mathsf T}\Sigma\widehat A$ for each mode. The right side is $-\widehat\omega^\dagger\sum_\mu\operatorname{ad}(h_\mu)\widehat A_\mu$ by invariance of the pairing. So $k^{\mathsf T}\Sigma=K$, the first claim. For the affine parameter $\delta A=h+T_hA$ with $T_h=-\operatorname{ad}(x\cdot h)$, and order two reads $\frac12S_3(A,A,h)=-S_2(A,T_hA)$. For a covariance $G$ the mean of the right side is $-\frac12\operatorname{Tr}\Sigma\thinspace(T_hG+GT_h^{\mathsf T})$. The map $T_h$ is antisymmetric, so the bracket is the commutator of $T_h$ and $G$. The commutator of $x_\nu$ with a translation invariant kernel acts on its symbol as $i\thinspace\partial/\partial k_\nu$, so the commutator is $g^2\dot C$. Differentiation gives $Q\dot CP=-r^{-3}nKP$, $P\dot CP=-2r^{-3}K_nP$, $Q\dot CQ=0$. Insert the first claim, use $\operatorname{Tr}(\Sigma C\Sigma)=r^{-2}(\lVert X\rVert^2+\lVert Q\Sigma P\rVert^2)$ and complete the square. The gradient is $h+\Sigma A+\frac12S_3(A,A,\cdot)$. Its mean square is one, plus the square of $\Sigma A$, plus twice the pairing of $h$ with the cubic term. $\square$

The proof uses the invariance only in the mean. A rotation of the output adds a term of zero mean, by invariance of the Gaussian under constant colour rotations.

Both norms in (3) have the angular mean $3C_A/4$ with $C_A=18$, and the radial integral over a shell of ratio $L$ is $\log L/(8\pi^2)$. For $X=-x\thinspace r^{-1}K_nP$ the coefficient of $g^2\log L$ is $\alpha(x)$ of the Results, with $b_0=11C_A/(24\pi^2)$. It is $27/44$ at $x=0$, $9/22$ at $x=1$ and $27/22$ at $x=-1$, as in [log-clock (7)](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/log-clock.md#2-a-quadratic-calculation-on-a-transverse-gaussian-shell).

**An exact check of the sign.** Take one Wilson line of $L$ links $U_j=e^{A_j}$ and the readout $\langle h,\log\prod_jU_j\rangle$. The affine gauge change gives the relation of the proof with two explicit extra terms, from the logarithm of each link and from the end frames. With $b=\sum_jA_j$ and $T_hA_j=-(j+\frac12)[h,A_j]$,

$$
\tfrac12S_3(A,A,h)=-S_2(A,T_hA)-\tfrac1{12}\sum_j\langle h,[A_j,[A_j,h]]\rangle+\tfrac L{12}\langle h,[b,[b,h]]\rangle . \tag{4}
$$

The script confirms (4) for $SU(3)$ by finite differences, with residual $2\cdot10^{-6}$.

## 3. The minimizer and the exponent

**Proposition 2.** Let $B_s$ solve the flow equation $\partial_sB_\mu=D_\nu F_{\nu\mu}$ with $B_0=A$, and let $S$ pair $h$ with the zero mode of $B_s$ at a flow time with $sr^2\gg1$ on the shell. Then $S_1(A)=\int\langle h_\mu,A_\mu\rangle$, the constraint $Q\Sigma P=r^{-1}nKP$ holds, and $X=-r^{-1}K_nP$, the unique minimizer of (3).

*Proof.* Up to cubic terms $\partial_s\int B_\mu=\int[B_\nu,\partial_\nu B_\mu-\partial_\mu B_\nu]$. At first order a transverse mode decays like $e^{-sr^2}$ and a longitudinal mode stays. For transverse $A$ the first bracket vanishes. The second gives, after $\int_0^\infty e^{-2sr^2}ds=1/(2r^2)$, the form $-\sum_k\widehat A^\dagger K_n\widehat A/(2r)$, which is $\frac12S_2$. A longitudinal factor against a transverse field strength gives $\int_0^\infty e^{-sr^2}ds=1/r^2$ and the constraint. Two longitudinal factors give zero. $\square$

The drift of the link diffusion is this flow. The stencil of [optimized-clock §1](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/optimized-clock.md#1-a-local-bilinear-target) realizes the same block.

**The exponent in the literature.** Baulieu and Zwanziger renormalize the stochastic time by $t=Z_tt_r$ and quote $b_{t,0}=-13N/(48\pi^2)$ and $b_0=11N/(48\pi^2)$ ([(6.43), (6.47)](https://arxiv.org/pdf/hep-th/9909006#page=24)). Their sweep moves a link by a drift $\epsilon f$ and a noise of variance $g_0^2\epsilon$. A fixed renormalized time per sweep requires $\epsilon\propto(g_0^2)^{-13/22}$ ([(6.53)](https://arxiv.org/pdf/hep-th/9909006#page=25)). A sweep with $\epsilon$ of order one has the noise of a heat-bath sweep and advances the renormalized time by $a^2(g_0^2)^{13/22}$, that is $a^2B^{-13/22}$ up to a constant. Lüscher and Schaefer give $\tau_{\rm int}\propto g_0^{9/11}$ ([(1.1)](https://arxiv.org/pdf/1103.1810#page=2)), which by comparison with (6.53) is the normalization of the link diffusion.

**Proposition 3.** $1-\alpha(1)/b_0=13/22=-b_{t,0}/(2b_0)$, and $\alpha(1)/b_0=9/22$ is half the power of $g_0$ in (1.1) of Lüscher and Schaefer.

The clock notes bound the redraw energy of approximants of the prediction by $a^2B^{\alpha/b_0-1+o(1)}$. At the minimum this is the renormalized rate. The optimized range $\nu\lt13/22$ is then the whole range in which a zero response is compatible with the cited law. At $\nu=13/22$ the cited law predicts a positive response.

*Status.* The equality of the numbers is exact. Only the cross term with the sign plus and the factor two reproduces it: without the cross term the minimum would be $9/44$. The reading as a time of first motion rests on perturbative renormalizability of the stochastic theory and on equal scaling of redraw and diffusion. A proof that the minimum of (3) must equal the time exponent is open. A reason to expect it: the initial slope of the Langevin autocorrelation of an observable is its mean squared gradient, and for a flowed observable this slope should be finite in renormalized time.

## 4. The iteration and the signed weights

| Step | Verdict | Basis |
|:--|:--|:--|
| Cross term, log-clock (5)–(7) | holds | Proposition 1, checks A and B |
| Lattice version, lattice-shell (2), (7), (8) | holds with hypothesis H1 | same leading symbols; H1: the error bounds from (9.10)–(9.12) and Lemma 9.2 of the November manuscript, not opened here |
| Optimized block, optimized-clock (3)–(4) | holds in the shell model; lattice with H1 | Proposition 2 |
| One-step inequalities, two-jet (2)–(7) | holds with hypothesis H2 | H2: Lemma 63.1 for one covariant mark and the reserves of the auxiliary kernel; colour argument rechecked |
| Sum over steps, clock-obstruction (2)–(3) | holds | arithmetic below |
| Signed weights, patch-repair (3)–(5) | holds with hypothesis H3 | H3: the site-hit bound (1) there; arithmetic below |
| Tail criterion, seams, flag chains | not reconstructed | outside the reading list |

**Sum over steps.** Put $\ell=\log L_i$ and $g^2=1/B_i$. The four inequalities of [clock-obstruction (2)](clock-obstruction.md#1-the-second-moment) and the weight $N=T+\xi(\ell/B)W+D_0U+B^{-1/4}V$ give $N'\le(1+\sigma b_0\ell/B)N$ under four conditions. For $T$ : $4\xi\lt(\sigma-27/44)b_0$. For $W$ : $D_J\sqrt{1+\ell}\le\xi\ell/4$. For $U$ : $D_0\gt4(C_0+1)/3$. For $V$ : $B^{-1/2+o(1)}\ll B^{-1/4}$, which always holds. The product over steps is at most $C(B_n/B_m)^\sigma$ since $B_i-B_{i-1}=b_0\ell_i$. The coefficient four of $T$ comes from $\sum\lvert M_{ij}\rvert\le(\sum\sqrt{M_{ii}})^2\le4\operatorname{tr}M$ for a positive semidefinite four by four matrix. The condition for $W$ and the order $\ell_{i-1}\le\ell_i$ are demands on the schedule.

**Signed weights.** Restoring one group changes at most $Cl^4B^5\le B^{6+o(1)}$ links, since $l\le B^{1/4+o(1)}$. The two Lipschitz bounds of [patch-repair (2)](patch-repair.md#2-a-lower-bound-for-one-isolated-cluster) give $\log S\ge-B^{7+o(1)}-B^{8+o(1)}\ge-B^9$. A long label has cover size $d\gt B^{12}$ and touches at most $C(1+(1+r)d/B^{20})$ groups, each at the price $e^{2B^9}$. Its total price is at most $e^{Ad/2}$, inside the reserve $e^{-Ad}$, and the sum over sites costs $e^{O(B)}$. This gives (5) there. The filling uses $\pi_1=\pi_2=0$ of $SU(3)$ for the gauge on faces up to dimension three. The class in $\pi_3$ is no obstruction: a field with one unit of charge spread over a cell of side $l$ has plaquettes of order $l^{-2}$, which the constant in $C/l^2$ admits.

## 5. Schedules and exponents covered

The argument covers no history on the strength of Definition 4.1 of the November manuscript alone. It covers the histories of Definition 4.1 with three further finite-stage demands ([clock-obstruction, hypotheses](clock-obstruction.md#hypotheses-and-scope)).

1. The two-support margins and the common local choices.
2. The cover, derivative and slow-growth reserves of the auxiliary kernel, with the unmarked comparison through an order $p\ge10$ and two or four tangent slots.
3. At each smoothing index a block length chosen after the pre-block constants, non-increasing towards coarse levels, with the condition for $W$ of section 4. The inverse approximations and the entrance delays come after it.

For these histories, at fixed period, depth and matching level, the claim is

$$
\mathcal D(H,\lambda;G)+\mathcal D(A,\beta\lambda;G)\le C\thinspace B^{-d+o(1)},\qquad \lambda=c\thinspace a^2B^{-\nu} . \tag{5}
$$

The zero transverse block gives $0\le\nu\lt17/44$ with $0\lt d\lt(17/44-\nu)/6$. The optimized block gives $0\le\nu\lt13/22$ with $0\lt d\lt(13/22-\nu)/6$. The value $\nu=13/22$ and every larger value are outside the claim. No rate is claimed after the matching level is removed.

## 6. Two clocks on one measurement

**Proposition 4.** On every finite periodic lattice with the action $\beta\sum_p(1-\operatorname{Re}\operatorname{tr}U_p/3)$ and for every $f$,

$$
H\ \ge\ A\thinspace(A+6\beta)^{-1},\qquad
\mathcal D(H,\lambda;f)\ \ge\ \frac{\mathcal D(A,\tau;f)}{\max(1+\lambda,\ 6\beta\lambda/\tau)} . \tag{6}
$$

*Proof.* For a shift $s$, $\langle f,A(A+s)^{-1}f\rangle=\sup_\varphi\lbrace2\langle f,A\varphi\rangle-\lVert A\varphi\rVert^2-s\lVert d\varphi\rVert^2\rbrace$. Write $A=\sum_eA_e$ with the one-link generators. Since $E_eA_e=0$, $\langle f,A\varphi\rangle=\sum_e\langle(1-E_e)f,A_e\varphi\rangle$ and $2\langle f,A\varphi\rangle\le\langle f,Hf\rangle+\sum_e\lVert A_e\varphi\rVert^2$. Let $w$ be the sum of $1-\operatorname{Re}\operatorname{tr}U_p/3$ over plaquettes. For $e\ne e'$ an integration by parts in the link $e$ and the commutator $[d_e,A_{e'}]=\beta\thinspace(d_ed_{e'}w)\thinspace d_{e'}$ give $\langle A_e\varphi,A_{e'}\varphi\rangle=\lVert d_ed_{e'}\varphi\rVert^2+\beta\langle d_e\varphi,(d_ed_{e'}w)\thinspace d_{e'}\varphi\rangle$. A mixed second derivative of one plaquette has norm at most $1/3$ in the metric $-\operatorname{tr}(XY)$, and a link has 18 neighbours in its six plaquettes. The mixed Hessian of $w$ has norm at most 6. Hence $\lVert A\varphi\rVert^2+6\beta\lVert d\varphi\rVert^2\ge\sum_e\lVert A_e\varphi\rVert^2$, which is the first inequality. The map $x\mapsto x/(x+\lambda)$ is operator monotone, and $x/((1+\lambda)x+6\beta\lambda)$ is at least $x/(x+\tau)$ divided by the maximum in (6). $\square$

With $\tau=\beta\lambda/3$ the constant is 18, as in [full-link (1)](full-link-comparison.md).

**One normalization.** At weak field the conditional law of one link is Gaussian with precision $2\beta$ in the metric $-\operatorname{tr}(XY)$ : six plaquettes, each with $\beta\lVert X\rVert^2/6$. For a Gaussian measure with precision matrix $\mathsf K$ the diffusion sends the linear functional with coefficients $v$ to the one with $\mathsf Kv$, and the redraw to the one with $\mathsf K\thinspace\operatorname{diag}(\mathsf K)^{-1}v$. So $A=2\beta H$ on linear functionals and equal responses need $\tau=2\beta\lambda$. With the pairing of the notes, $\mathcal D(H,\lambda)\le\mathcal D(A,\beta\lambda/3)\le6\thinspace\mathcal D(H,\lambda)$ in this sector, inside the proved bounds.

**Measuring maps.** By (1) the response is a minimum over trial functions. A changed measuring map changes the trial only: $27/44$ and $9/22$ belong to two trials for one response.

**The thresholds.** The vanishing statement is argued for $H$ and passes to $A$ by (6). The threshold $24\pi^2/33=7.1779$ belongs to the opposite comparison, where a term $a^{-6}e^{-c\beta}$ has to vanish. It decides whether a positive result for redraws passes to diffusion. Each test alone suffices for the gap, by (2).

## 7. A gap with vanishing response

**Theorem 5 (criterion).** Let $K\ge0$, $t\gt0$, and let $f$ be a unit vector with spectral measure $\nu_f$ for $K$. For every $\varepsilon\gt0$

$$
\frac{\varepsilon}{1+\varepsilon}\thinspace\nu_f[\varepsilon t,\infty)\ \le\ \mathcal D(K,t;f)\ \le\ \nu_f[\varepsilon t,\infty)+\varepsilon . \tag{7}
$$

Along a sequence the response tends to zero if and only if there are $u_n$ with $\lVert u_n-f_n\rVert\to0$ and $\langle u_n,K_nu_n\rangle=o(t_n)$. The transfer operator does not occur in this condition.

*Proof.* $\mathcal D=\int s/(s+t)\thinspace d\nu_f(s)$. The integrand is at least $\varepsilon/(1+\varepsilon)$ for $s\ge\varepsilon t$ and smaller than $\varepsilon$ below. A trial $u$ bounds the response by (1), and the minimizer $u=t(K+t)^{-1}f$ has both terms of (1) at most $\mathcal D$. $\square$

**Theorem 6 (chain).** Take modes $q$, a time step $a$, stiffnesses $Z_q\gt0$, frequencies $\omega_q\gt0$ and the Gaussian measure with action

$$
\sum_q\frac{Z_q}2\sum_i\Big[(x_{q,i+1}-x_{q,i})^2+a^2\omega_q^2\thinspace x_{q,i}^2\Big] . \tag{8}
$$

The site variables are $\phi=Ux$ with an orthogonal $U$ that acts inside each time slice. Define $E_q$ by $\cosh aE_q=1+a^2\omega_q^2/2$.

1. The measure is reflection positive. Its transfer operator has the gap $\min_qE_q$ for every choice of the $Z_q$.
2. Let $G_j$ be the conditional mean of $x_{q,0}$ given all variables at times up to $-jh$. Then $1-\lVert G_{j+1}\rVert^2/\lVert G_j\rVert^2=1-e^{-2hE_q}$.
3. For the diffusion $A$ of the site variables with unit metric, $\mathcal D(A,t;\widehat G_j)=\sinh aE_q/\sinh aE_{q,t}$ with $\cosh aE_{q,t}=\cosh aE_q+t/(2Z_q)$. If every site has the conditional precision $D$, the redraw response at the shift $\lambda$ is the same expression with $t=\lambda D$.
4. Let $t=c\thinspace b\thinspace a^2$ and $a\to0$. The response tends to $\omega_q/\sqrt{\omega_q^2+c\thinspace b/Z_q}$ if $ba^2/Z_q\to0$. It is at most $\omega_q\sqrt{Z_q/(cb)}$ times $1+o(1)$ in every case.
5. Conditioning on any set of whole time slices acts on linear functionals with coefficients independent of the $Z_q$. The cosine between two families of time bands depends on the $E_q$ only.

*Proof.* (1) Each factor is a chain in time with a positive nearest-neighbour coupling, the discretized oscillator of mass $Z_q$. Its transfer kernel is Gaussian with eigenvalues $e^{-aE_q(m+1/2)}$. The stiffness rescales $x$ and drops out of the spectrum. (2) The covariance is $e^{-aE_q\lvert i\rvert}/(2Z_q\sinh aE_q)$, from the poles of $1/(2-2\cos\theta+a^2\omega_q^2)$. By the Markov property $G_j$ is $e^{-jhE_q}$ times $x_q$ at the time $-jh$. (3) The diffusion sends coefficients $v$ to $\mathsf Kv$, and the squared norm of the functional is $v\cdot\mathsf K^{-1}v$. For a functional of one slice the response is the ratio of the diagonal entries of $(\mathsf K+t)^{-1}$ and $\mathsf K^{-1}$. Adding $t$ shifts $a^2\omega_q^2$ by $t/Z_q$. The unit metric is invariant under $U$. For the redraw, $1-E_x$ sends the functional to $v_xy_x/\mathsf K_{xx}$ with $y=\mathsf K\phi$. (4) $\sinh^2aE_{q,t}\ge2(\cosh aE_{q,t}-1)\ge t/Z_q$. (5) In each mode the conditional mean is a covariance block times an inverse covariance block, where $Z_q$ cancels. For Gaussian families the largest correlation is attained on linear functionals, as used in [redraw-angle §3](redraw-angle.md#3-the-free-field). $\square$

**Both behaviours.** For a nearest-neighbour free field in four dimensions $Z_q=b$ and $D=8b$ up to $O(a^2)$. Every linear slice prediction at fixed physical momenta has a limiting response of at least $m/\sqrt{m^2+8c}$, with $m$ the gap. For a mode with $Z_q/b\to0$ the response tends to zero and the loss $1-e^{-2hE_q}$ stays. In both cases the response stays below the loss, as (2) requires, and the script confirms it.

**The condition.** A local dynamics misses the gap exactly when the prediction sits on directions whose stiffness is small against the stiffness that sets the shift. In (2) the bare coupling sets the shift, through the norm of the mixed Hessian. For the Wilson measure the least mean squared gradient of approximants of the prediction plays the role of $Z_q$. By section 3 its ratio to the bare coupling is $B^{-13/22}$, conditional as an upper bound and predicted as an equality.

**A marginal case.** For the normalized block spin $S=\sum\sigma_x/\lvert\sum\sigma_x\rvert$ of the two-dimensional $O(N)$ model the squared response summed over a tangent basis at $\sigma_x$ is $(N-2+(S\cdot\sigma_x)^2)/M^2$, with $M$ the block magnetization. With $W=1-M^2$ the mean squared gradient grows by $1+\frac{N-2}{N-1}W$ at leading order, and $W=(N-1)\log L/(2\pi\beta)$. The coefficient $(N-2)/(2\pi)$ is the one-loop running of $\beta$, so the analogue of $13/22$ is zero. Status: derived for one step. The product over steps is assumed and the running coefficient is quoted from memory.

## 8. Consequences for the third box

* **A rescaled clock does not repair (2).** The shift in (2) is a localization cost, the bare coupling between neighbouring layers. The prediction moves at the renormalized rate, slower by $B^{13/22}$ for redraws. Every update whose locality constant is a bare coupling has this deficit.
* **Redraws of whole time intervals avoid the deficit.** In the chain their cosine is independent of the stiffness and equals [redraw-angle (2)](redraw-angle.md#results). The mechanism of this note places no obstruction on tickets 9 and 10, whose open estimate is a cosine below one for the stress difference.
* **Coherence.** The response uses only $\nu_f$, the diagonal of the prediction in the eigenbasis of the generator. The loss of coherence between modes of different rates in [strip-share (4)](strip-share.md#results) does not enter.

## 9. Novelty

| Result | Novelty judgment |
|:--|:--|
| Identity (3) and the values $27/44$, $9/22$, $27/22$ | **Reconstruction** of log-clock (6)–(7), with an independent numerical derivative. |
| Ward identity (4) on a Wilson line | **Exercise.** New here only as a check of the sign. |
| The minimizer is the kernel of the gradient flow | **New here to our knowledge.** Two lines once stated. |
| $13/22$ is the exponent of the stochastic time | **Known number, new identification.** The notes cite both papers and do not state the equality. Seven arXiv queries found no source that obtains it from a response bound. No systematic search. |
| $H\ge A(A+6\beta)^{-1}$ | **Reconstruction** of a step of rare-staples §4, by a standard Bochner argument. |
| Criterion (7) | **Standard.** |
| Chain theorem with the stiffness ratio | **Elementary, new here as a statement.** |
| Band redraws are blind to the stiffness | **Corollary** of redraw-angle (2). |
| Block spin count of the $O(N)$ model | **Probably known** as the absence of a one-loop time renormalization. Not searched. |

**Exit: narrowed.** Settled: the sign and size of the cross term in the shell model; the schedules and exponents of the claim; the comparison of the two clocks in the direction the claim uses; the title question in general, by Theorems 5 and 6; the identification of the endpoint $13/22$ with the cited exponent. Conditional: the vanishing response for the Wilson measure, on H1, H2, H3 and on the parts that were not reconstructed.

## What stays open

1. A lower bound: a positive response at $\lambda=c\thinspace a^2B^{-13/22}$. It needs control of every approximant of the prediction.
2. The inputs H1, H2, H3 from the November manuscript, and the tail criterion, the seams and the flag chains.
3. Equal scaling of redraw and diffusion beyond (6) and the Gaussian sector. The opposite comparison needs the cost $7.20$.
4. A proof that the minimum of (3) equals the exponent of the stochastic time beyond one loop.
5. The third box: a cosine below one for redraws of time intervals on the stress difference (tickets 9 and 10).
