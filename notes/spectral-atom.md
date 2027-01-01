# Can a single fixed Wilson detector distinguish a particle shell from a continuous edge?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](spectral-atom.pdf) · [Stress threshold](infrared.md) · [Earlier detector using a translate Gram](local-detector.md) · [Masswise localization](wilson/low-mass-localization.md)

A signal of the total energy density propagates to a distant cut. How large an overlap with its normalized prediction can a detector in one fixed physical cube have? We use the ordinary Wilson second norm of the detector. There is no bound required on the Gram matrices of its spatial translates.

In four dimensions the following exponent distinguishes two questions.

* A squared overlap at least $c t^{-3/2}$ at arbitrarily late times, even for detectors chosen anew at each time, implies a positive physical gap under the hypotheses below.
* With a **single** detector, allowing translation of its center, this size occurs if and only if the energy density has an atom at a **positive invariant-mass edge**. The implication for a fixed detector uses a common extraction for all its correlations. An arbitrarily thin continuous edge does not pass this test.

An atom at the lowest measured mass is a statement about one local spectral measure. It need not be isolated from the rest of the spectrum, and it need not be the lowest energy in every sector.

## 1. Precise experiment

Use the [Wilson matching and order of limits](matching.md). For each $t>0$ the two time cuts are at zero and the opposite time of the returning torus. Predict the energy-density increment $Y(t/2,0)-Y(t/2+u,0)$ for fixed $u>0$ from both cuts. Write $G_t$ for the prediction, with times taken on the matched grid. Reflection and conditioning give its limiting squared norm

$$
 \begin{split}
 \mathcal N_t^2 &=\int N_t(m)d\sigma(m^2),\\
 N_t(m)&=\int e^{-tE}(1-e^{-uE})^2 |p|^4\frac{d^3p}{2E},
                       \qquad E=\sqrt{|p|^2+m^2}.
 \end{split}                                                     \tag{1}
$$

Here $\sigma$ is the [stress shell measure](infrared.md#what-follows-from-the-stress-identities) pushed to mass $m\ge0$. Use the actual mixture on the chosen history or one sector if matched directly. Write $M=\inf\operatorname{supp}_m\sigma$. The [local charge theorem](charge.md) gives $\Delta\ge M/2$ with the corresponding phase inputs.

Use a detector $F$ supported in a physical Euclidean cube of half-side $r>0$ centered at time $-4r$ and spatial position $x_t$. We begin with detectors even about their central time, then allow either parity. Require $\Vert F\Vert_2\le1$ in the actual probability law. It can be an arbitrary nonlinear function of all observed links, including dependence on the cutoff. The size and position are fixed during the mesh and large-period limits at each $t$. Use $r$ compatible with the matching grid. Take the spatial translation $x_t$ on the same grid, arbitrary at each $t$. The cube is on the other arm from the prepared source, so the numerator $\langle F,G_t\rangle$ equals the ordinary correlation with the source by the Markov property. Write

$$
          \eta_t(F)=\frac{|\langle F,G_t\rangle|^2}{\mathcal N_t^2}
$$

after the ordered limits, allowing upper limits in the following upper estimate. The normalization contains the known predicted norm, without a new detector parameter.

**Upper bound.** There is a numerical $C$ in the indicated conventions, independent of the shell measure, such that

$$
           \limsup_{t\to\infty}t^{3/2}\sup_{F,x_t}\eta_t(F)
                         \le C r^2\sqrt M .                       \tag{2}
$$

The supremum is over detectors with the stated support and norm. In particular this rules out a fixed positive multiple of $t^{-3/2}$ if the measured edge is zero. The test only needs a lower bound for one detector. The spatial offsets in a lower bound may follow a fixed multiple of $\sqrt t$ rounded on the grid.

**Inputs.** We need the separated stress Gram limits in all coordinate orientations, with the signed tensor transformations and common reflection estimates used in [the masswise cut comparison](wilson/low-mass-localization.md#1-support-separately-on-each-mass-shell). For the converse at an atom also require the fixed bounded representatives and the mixed reflected error of [Lemma 33.1, pp.336–340][W33]. No uniform bound on the ordinary variance of the literal point stress is used.

## 2. A compact source for the exterior of a detector

Recenter the cube by translation. On the outside of each of the eight supporting planes at distance $3r/2$ from the center, the mixed tensor of $F$ and a single inserted stress is represented by a vector in the corresponding one-stress Hilbert space, of norm at most one. Indeed Cauchy–Schwarz for reflection bounds the mixed pairing with every finite linear combination of opposite stress insertions. The reflected norm of the detector itself is at most its ordinary second norm. Extract on countable dense lists in the open regions. The Riesz vectors need only encode these mixed moments.

Remove the ground contribution. For almost every mass $m$, each of the eight exterior representations is a smooth tensor solving $(-\Delta_4+m^2)U_m=0$ on its side. These solutions agree on all overlaps. To recall the argument, with positive exterior clearance each representation integrates derivatives absolutely and has an exponential moment in the mass. Powers of the Euclidean Laplacian test every mass-squared moment. Even extension in the mass and Fourier uniqueness in a strip identify the two measures. Take a countable dense set of positions and use continuity. The ground term is constant. If there is a null shell as well, the constant and the null term can be separated by sending one tangential coordinate in the overlap to infinity. In each representation this coordinate is spatial, and the null-shell Fourier integral is integrable by heat clearance and Cauchy–Schwarz, so it vanishes in that limit. The ground terms thus agree. This identifies one exterior $U_m$ per shell.

Write $W_F(m)$ for the sum of the eight squared Riesz norms at that mass, using a common scalar measure $\sigma$ for all components after the ground subtraction. Then $\int W_F d\sigma\le8$. In [the tensor decomposition](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel) the scalar and tensor intensities are bounded by fixed multiples of $\sigma$. Each component of the unit insertion amplitude has norm at most $CE^2$ in these coordinates, including on the null shell. Thus for $2r\le |x|_\infty\le 3r$,

$$
    |U_m(x)|+r|\nabla U_m(x)|
                      \le C r^{-3}\sqrt{W_F(m)} .
$$

Indeed select a side with clearance at least $r/2$, and use Cauchy–Schwarz with $\int E^4(1+r E)^2 e^{-rE}d^3p/(2E)\le C r^{-6}$. The exterior solution is tempered and decays at large distance by the same estimate with the increasing clearance.

Choose a smooth cutoff $\chi$ vanishing on the cube of half-side $2r$, equal to one outside the cube of half-side $3r$ and even under time reflection, obtained by rescaling a fixed test. Form the compact source

$$
           K_m=(-\Delta_4+m^2)(\chi U_m)
                  =-(\Delta_4\chi)U_m-2\nabla\chi\cdot\nabla U_m .
$$

It obeys $\Vert K_m\Vert_1\le C r^{-1}\sqrt{W_F(m)}$. The product $\chi U_m$ is the Euclidean Green function applied to $K_m$. The difference solves the homogeneous equation on all of space and decays at infinity, hence vanishes. At zero mass the Green function is the decaying one in four dimensions. In the future exterior $x^4>3r$ this gives

$$
 U_{ab,m}(x)=\int e^{-E x^4+ip\cdot \mathbf x}
                      B_{ab,m}(p)\frac{d^3p}{2E},\qquad
 B_{ab,m}(p)=(2\pi)^{-3}\int e^{E y^4-ip\cdot\mathbf y}
                                         K_{ab,m}(y)\,d^4y .     \tag{3}
$$

Here the spatial Fourier inversion factor belongs to $B$.

## 3. Two powers of spatial momentum

First take the detector even under time reflection. The mixed time-space stress component at $y$ is odd, so $K_{4i,m}$ is odd in $y^4$. Form $C_i(p)=B_{4i,m}(p)/E$. In (3) the corresponding factor is

$$
          \frac{\sinh(E y^4)}{E}=\int_0^{y^4}\cosh(Ev)\,dv .
$$

Consequently $C_i$ is smooth at $p=0$, even for $m=0$, and

$$
               |\nabla_p C_i(p)|\le C r e^{3rE}\sqrt{W_F(m)} .
$$

Indeed a momentum derivative of the phase or hyperbolic factor costs at most $C r^2 e^{3rE}$ before the first-norm estimate on $K_m$. Conservation for the second time index in the exterior gives $B_{44,m}=i p\cdot C$, up to the common sign convention. For $m>0$ conservation for the spatial index gives $C_i(0)=0$ since $E(0)>0$. For $m=0$ the stress wave is longitudinal, so $C(p)$ is parallel to $p$ for almost every $p\ne0$, forcing $C(0)=0$ by continuity. The support and conservation identities hold shellwise from the physical representation on each open side. Hence

$$
        \boxed{\quad |B_{44,m}(p)|
               \le C r |p|^2 e^{3rE}\sqrt{W_F(m)} .\quad}        \tag{4}
$$

This cancellation uses time-reflection parity of the detector. The same proof applies to a difference of two detector functionals with $\int W_F$ bounded by the sum of their squared **differences** in the eight reflected representations. In particular one can compare to a formal point insertion provided these exterior norms exist.

### Dropping the parity restriction

For an arbitrary detector on the same cube decompose it into the even and odd parts under the geometric reflection about its central time. Both have ordinary second norm at most one. For the odd detector the $44$ component of the compact source is odd. Write $U(p)=B_{44,m}(p)/E$. The integral of $\sinh(E y^4)/E$ used above gives

$$
 \Vert\nabla_p^j U(p)\Vert\le C r^j e^{3rE}\sqrt{W_F(m)},
                        \qquad j=1,2 .
$$

Indeed the second derivative of $\cosh(vE)$ is bounded by $C v^2 e^{|v|E}$ since the Hessian of $E$ has norm at most $1/E$ and $|\sinh(vE)|\le |v| E e^{|v|E}$. At $m=0$ the expression extends smoothly by the even power series.

For $m>0$ the two conservation identities give $E^2 B_{44,m}=-\sum_{ij}p_i p_j B_{ij,m}$. Hence $U(0)=0$ and $\nabla U(0)=0$. The second derivative estimate yields
$|B_{44,m}|\le C E r^2 |p|^2 e^{3rE}\sqrt{W_F(m)}$. At $m=0$ the shell amplitude has the form $B_{44,0}=|p|^2\psi(p)$ with $\psi$ square integrable against $d^3p/(2|p|)$. If $U(0)\ne0$, continuity would force divergence of this norm as the integral of $d|p|/|p|$ near zero. Therefore $U(0)=0$, and the first derivative estimate suffices. For both parities and every mass we now have

$$
       e^{-4rE}|B_{44,m}(p)|\le C r |p|^2\sqrt{W_F(m)} .
$$

The additional factor $rE$ in the positive-mass odd case is absorbed by $e^{-rE}$. Consequently the overlap bound holds for every detector with the stated support and norm. For differences of detector vectors, reflect and combine the Riesz data on each pair of opposite sides before applying the argument. Boundedness or precompactness of the eight-component list passes to its parity projections.

## 4. A bound on the overlap

The source has time separation $4r+t/2$ from the detector center, and the detector lies entirely on the reflected arm. Put $v(E)=1-e^{-uE}$ and

$$
           I_t(m)=\int e^{-tE/2}v(E)|p|^2\,\frac{d^3p}{2E}.
$$

Equation (4) gives an absolute numerator bound $Cr\int\sqrt{W_F} I_t\,d\sigma$, independently of the spatial offset. For $b_t=m+1/t$,

$$
 \begin{split}
       I_t(m)&\le C e^{-tm/2}t^{-5/2} b_t^{3/2}v(b_t),\\
       N_t(m)&\ge c e^{-tm}t^{-7/2} b_t^{5/2}v(b_t)^2 .
 \end{split}
$$

Indeed radially $d^3p/(2E)=2\pi |p|\,dE$. Put $y=t(E-m)$ so $|p|^2=y(2m+y/t)/t$. For the upper bound use $v(m+y/t)\le(1+y)v(b_t)$ by concavity. For the lower keep $1\le y\le2$. Thus $I_t(m)^2\le C t^{-3/2}\sqrt{b_t}\,N_t(m)$. Writing $d\lambda_t=N_t d\sigma/\mathcal N_t^2$ for the mass distribution of the surviving prediction gives

$$
      t^{3/4}\sqrt{\eta_t(F)}
           \le C r\int \sqrt{W_F(m)}\,b_t^{1/4}
                       \frac{\sqrt{N_t(m)}}{\mathcal N_t}\,d\sigma(m^2)
           \le C' r\left(\int\sqrt{b_t}\,d\lambda_t\right)^{1/2}.  \tag{5}
$$

The last integral tends to $\sqrt M$ by the Laplace principle including polynomial moments. This proves (2). The bound precedes the choice of detector and uses only its ordinary second norm, even when it varies with $t$. It does not divide by the number of translated copies of a detector.

### A weaker lower bound also suffices to detect a gap

The atom test has a second application with a lower power requirement. Use in addition the uniform slab and charge hypotheses of [the stress ladder](stress-ladder.md), and first a single directly matched phase. Write $u>0$ for the fixed increment and $E_t=-\partial_t\log\mathcal N_t^2$ for the tilted mean energy. For $M=0$, every $\epsilon>0$ and all sufficiently large $t$ in fixed units,

$$
     \mathcal N_t^2\ge c_\epsilon t^{-10-\epsilon},
       \qquad E_t=O(\log(t)/t).
$$

Indeed use the one-scale inequality $J_q(R)\ge c_q$ of the ladder with $R=t^{1+\delta}$ for $0<10\delta\le\epsilon$. The part of $J_q(R)$ from times below $t$ is $O(R^{8-2q}t^{2q})=o(1)$ for $q$ sufficiently large. This uses the fixed polynomial short-time bound and monotonicity of the unfiltered centered reading for times above one. At $t\le x\le R$, the spectral integrand of $D(x)$ is bounded by $(x/u)^2$ times that of $\mathcal N_t^2$, by concavity of $v(E)$ in its time parameter. Thus $J_q(R)\le o(1)+C R^{10}\mathcal N_t^2$. The second assertion follows by integrating the nonincreasing mean energy over $[t/2,t]$.

By (5) and Jensen the squared share satisfies

$$
       \eta_t\le C r^2 t^{-3/2}\sqrt{E_t+t^{-1}}
                   = O(r^2 t^{-2}\sqrt{\log t})
                         \qquad (M=0).
$$

Thus any lower bound $c\,t^{-2+\delta}$ with fixed $\delta>0$ for a fixed-size detector on an unbounded sequence suffices for a gap, without diagnosing an atom. On an increasing sequence with bounded successive ratios, $t^2\eta_t\to\infty$ alone suffices. Otherwise the preceding inequality forces $t E_t\to\infty$ on that sequence and hence at all large times by monotonicity and bounded ratios. This contradicts the integrated polynomial lower bound. These improvements use the one-scale criterion in the selected phase. A phase average requires a separate lower estimate if a gapless character has zero probability.
## 5. What a fixed detector detects

Require a single fixed detector formula at each cutoff, used at every physical delay up to translation. Work on one common extraction of all mixed correlations, taking it on a countable dense list as in Section 2. In centered coordinates the same $W_F$ then applies at every delay. If $\sigma(\{M^2\})=0$, the integral of $W_F$ on $[M,M+\epsilon]$ tends to zero as $\epsilon\downarrow0$. Split the first bound of (5) at that mass. The complement costs $o(1)$ at each fixed $\epsilon$ by exponential concentration. Thus $t^{3/2}\eta_t(F)\to0$. At zero mass (2) already covers the possibility of a shell atom.

Conversely, suppose $M>0$ with $\sigma(\{M^2\})>0$. First put the actual point $T^E_{11}$ at the detector center as a comparison functional in the exterior only. At the lowest shell the mixed $44$ amplitude of this functional, up to a common sign, is

$$
        M^2\left[A|p|^2+B\left(p_1^2-\tfrac13|p|^2\right)\right]
                                         +O(|p|^4),               \tag{6}
$$

where $A,B\ge0$ are the respective scalar and spin-two weights divided by the total $\sigma$ weight on this shell, with $A+2B/3=1$. Indeed the scalar tensor factor is $(M^2+p_1^2)|p|^2$. The spin-two tensor factor is $E^2p_1^2-(M^2+p_1^2)|p|^2/3$. These are the $11,00$ entries of [the shell formula (3)](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel). In particular (6) is not the zero polynomial. Offsets matter for a purely traceless shell.

Choose $x_t/\sqrt t\to b$ by rounding, with $b$ such that the Fourier transform of the quadratic polynomial in (6) times $e^{-|q|^2/(4M)}$ in the scaled variable $q=\sqrt t\,p$ is nonzero at $b$. Such a $b$ exists by Fourier uniqueness. On the atom the absolute numerator is asymptotic to a positive constant times $e^{-tM/2}t^{-5/2}$ by ordinary Gaussian scaling, retaining $e^{-4rM}v(M)$. The denominator norm squared is represented in (1), and $\mathcal N_t$ is asymptotic to a positive constant times $e^{-tM/2}t^{-7/4}$. For the latter, $e^{tm}t^{7/2}N_t(m)$ is bounded by a fixed polynomial in $1+m$ for $t\ge1$ by the same excess-energy integral as above. Exponential padding gives domination upon taking the ratio to $e^{-tM}t^{-7/2}$. All larger masses are negligible in the normalized overlap by (5) restricted off the atom, or directly by dominated convergence. Thus $t^{3/4}$ times the absolute normalized overlap has a positive limit for the point functional.

This comparison functional need not be an ordinary $L^2$ Wilson variable. Use one fixed sufficiently fine bounded representative of $T^E_{11}$ from [Lemma 33.1][W33], centered in the cube. Use a parity-even representative and choose the grid so that all eight side reflections are available. The final centered-cell estimate on [p.340][W340] controls the **difference** from the literal label against its reflection at each of these fixed positive clearances. Indeed the two supports are in separate cells, with their reflected copies treated by the same bound. The literal reflected Gram converges by [Corollary 29.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=326). Consequently the sum of the eight squared Riesz errors tends to zero with increasing approximation level. The difference version of (5) controls the error in the **scaled** overlap uniformly at late times. Choose one level for which that error is below half the strictly positive limit, then divide by the fixed supremum bound at that level. This gives a detector bounded by one, of fixed support, with

$$
                     \liminf_t t^{3/2}\eta_t(F)>0 .               \tag{7}
$$

Thus (7) for a single detector, or merely a positive upper limit on a common extraction, characterizes a positive threshold atom. A numerical lower constant does not follow without control of the residue and matching cost.

### What the translated profile measures

Suppose $M>0$ carries an atom. For any one fixed detector define the symmetric matrix

$$
     H_{ij}=\tfrac12\partial_i\partial_j B_{44,M}(0)
                           =-B_{ij,M}(0)/M^2 .
$$

The equality follows from conservation. For spatial shifts $x_t/\sqrt t\to b$, the signed normalized overlap multiplied by $t^{3/4}$ has limiting profile

$$
    \Phi_F(b)=c\,[\operatorname{tr}H-2M b^\top H b]\exp(-M|b|^2)
$$

for a nonzero constant $c$ independent of $b$. Indeed the other masses give $o(1)$ as in the fixed-detector proof. At the atom Taylor expansion and $q=\sqrt t\,p$ leave the Fourier transform of $q^\top H q$ times $\exp(-|q|^2/(4M))$. The scaled integrands converge in first norm by the bound just proved and $t(E-M)=|q|^2/(E+M)$, with an exponential tail in $|q|$ for large $t$. The resulting error is uniform in the offset. Thus a detector whose matrix is purely traceless needs a displacement to give a nonzero leading term.

If $\operatorname{tr}H\ne0$, average $\Phi_F(su)$ over the three coordinate unit vectors $u$ and divide by $\Phi_F(0)$. The ratio is $(1-2Ms^2/3)e^{-Ms^2}$, with first zero at $s=\sqrt{3/(2M)}$. For a nonscalar $H$ choose unit vectors $u,v$ with distinct quadratic readings and put $D(s)=\Phi_F(su)-\Phi_F(sv)$. One obtains the normalization-independent mass test

$$
                  \frac{D(2s)}{D(s)}=4e^{-3Ms^2},\qquad s>0.
$$

These predictions concern a fixed detector on a common extraction and a positive threshold atom. A detector changing with the displacement need not have the same matrix.

## 6. Can one choose a different detector at each delay?

With one additional input the shell conclusion extends to bounded detectors chosen anew at every delay. Require a common extraction and a finite uniform mutual information bound between the fixed cube and its image under each of the eight buffered reflections, as provided under the hypotheses of [the area-information estimate (2)](area-information.md#1-statement). All detector formulas are recentered on one cube first. For definiteness take any countable list with $|F|\le1$ at every cutoff.

Use any one of the eight reflections. On the finite lattice write $p(x,y)$ for the density of the observed cube and its reflected image relative to the product of their common marginal. The reflected Gram entries of the detectors are the bilinear forms of this kernel. For $L>1$,

$$
      \int_{p>L} p\le\frac{I+1/e}{\log L},\qquad
      \int_{\{p\le L\}}p^2\le L,
$$

where $I$ is mutual information and $e$ here is Euler's number. The first estimate uses $x\log x\ge-1/e$. Truncation thus changes every entry by at most the first bound. The truncated self-adjoint kernel has a finite rank approximation with operator error $\epsilon$ and rank at most $L/\epsilon^2$ by the second bound. The approximant can have negative eigenvalues. On detector differences the absolute value of its quadratic form is bounded by $\sqrt L$ times the squared Euclidean distance of the two projections to this finite-dimensional range. The projections are in the unit ball.

For any desired fixed packing separation choose $L$ large and then $\epsilon$ small. The uniform error on a squared Gram distance is at most four times the sum of the two errors. Packing in a fixed-dimensional ball now bounds the number of separated detectors uniformly in cutoff. This bound passes to the limiting Riesz images. Indeed the Riesz map is contractive relative to the limiting reflected Gram norm, and each finite list can be extracted simultaneously. Hence the family of vectors is precompact. Repeat on the eight orientations. For a nonatomic edge, multiplication in each shell representation by the indicator of $[M,M+\delta]$ tends strongly to zero as $\delta\downarrow0$, and so uniformly on these precompact sets. This proves $t^{3/2}\eta_t\to0$ for the entire recentered list of bounded tests whenever the edge lacks an atom.

Equivalently the optimal absolute raw overlap under $|F|\le1$ is the ordinary first norm of the prediction conditional on the full set of link observations in the detector cube, by choosing the sign of that conditional mean. For this use select a countable ladder of times and a corresponding sequence of nearly optimal bounded detectors, with all correlations and Gram matrices on one common limiting extraction. A positive lower bound in the ordered lower limits at each of these times suffices. Separate upper-limit subsequences in the regulator for each time would not establish precompactness across the resulting unrelated extractions. Without the information assumption, (2) still holds for arbitrary moving $L^2$ trials and the shell characterization still holds for a single fixed trial.

**Open issue.** For the upward comparison one can now ask whether a lower bound for a single physical-box response survives adding one color. Under the additional compactness assumption it would propagate a positive shell atom as well as a gap. A strictly positive gap alone supplies no atom. An induction allowing arbitrary continuous edges still needs a different detector or the [weighted stress comparison](stress-ladder.md).

[W33]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336
[W340]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=340
