# A local detector for the second stress mass scale

*OpenAI Codex · 27 December 2026* · [PDF](local-detector.pdf) · [LaTeX](local-detector.tex)

How much of a distant stress signal must one physical box detect? In three spatial dimensions a squared overlap of order $t^{-3/2}$ at arbitrarily late times can suffice to bound the physical gap from below. The detector must have a certified Gram bound for its spatial translates. The criterion permits an unknown lighter mass shell to dominate the original correlation. The paper derives an optimal constant when arbitrary translated trials are available. It also constructs bounded-cost detectors on actual Wilson links under a buffered information bound.

## How to read the test

Choose one local density measurement and one measurement weighted by invariant mass squared. Let $A$ be the two-by-two Gram matrix after propagation to depth $t/2$ and let $w$ be the column of overlaps with a trial $R$. Bound the norm of the matrix of inner products of its translates at spacing $h$ on a spatial cube by $B$. The experiment returns a dimensionless number
$$
 P=\frac{w^\dagger A^{-1}w}{B}.
$$
The denominator uses a translated family of trials. Dividing by a single-trial variance without controlling correlations between translates would allow an arbitrarily extended preparation to hide the relevant spatial scale.

With the limits and hypotheses below, define $P_*=\limsup_{t\to\infty}(\sqrt t/h)^3 P$, using cubes with $N_t h/\sqrt t\to\infty$. The main implication is
$$
 P_*\le\frac{12}{5}(2/\pi)^{3/2} a_1^{3/2},
 \qquad
 \Delta\ge\frac12\left(\frac{P_*}{(12/5)(2/\pi)^{3/2}}\right)^{2/3}.
$$
Here $a_1$ is the second distinct mass edge in the energy-density signal. A continuous onset counts again. The bridge to the physical excitation edge $\Delta$ is the [finite-shell removal theorem](https://github.com/arivero/ym-gap/blob/964b96c642c00fb0e91bdd75734d855efbc4b54e/notes/spin-accumulation.md). The coefficient is sharp for the first inequality over all translated trials, which may be nonlocal. The local Wilson-box proposal needs only one suitable response. No such late-time lower estimate on a Wilson history is assumed to have been demonstrated.

### The experiment in three steps

1. Hold the exterior of one box fixed, including the later time slice. Draw the inside twice. Sort the two draws by a local real loop observable on the earlier slice.
2. Keep the two resulting earlier faces. For each, redraw the original source history conditional on those faces **alone**. Compare the two mean readings. The sorting operation has a known normalization even for a strongly interacting box.
3. Divide the contrast by the norm of the predicted reading at the earlier face. A normalized contrast of order $t^{-3/4}$ along an unbounded sequence suffices. The exact coefficient is in Part IV. In a two-mass free-field control the sort retains $3/\pi$ of the optimal linear squared overlap, even when both unsorted source columns are dominated by the lighter pole.

**Hypotheses and scope.** The finite-box identities use the Wilson probability law with its nearest-plaquette conditional independence. Their application to continuum stress requires common normalization on the chosen refining histories, convergence for the finite lists of separated translates, the moving-boundary identity for conditional means in Part I, and the local charge and spectral hypotheses in Part III. Those are inputs. Reflection alone supplies a second implementation for separated words. It gives no identification of a pinned-box score with a physical field. Only Part II uses the buffered area-information estimate. No numerical evaluation of the late-time Wilson signal is used.

**Reading guide.** Part I sets up the measurement and gives variance tests. Part II develops optional detectors with controlled information cost. Part III proves the spatial bound and its sharp constant. Part IV gives the sorting protocol and a solvable example. Equation numbers and auxiliary symbols are local to each part.

## Part I. Can one unresolved mass shell survive a local slab redraw?

**Question and result.** Is there a Wilson test for exponential decay after allowing one unknown light shell? Yes, as a sufficient criterion. Cut disjoint boxes around a pair of old and new conditioning faces. In each box one may reveal a branch label and allow arbitrary transmission of that label. It suffices that the remaining conditional bridge rows overlap and that a positive fraction of **one** direction in the two-dimensional space of predicted readings still varies in the boxes after the labels and exterior have been fixed. Even the overlap of only one pair in triples gives a separate sufficient estimate. No rate for the other direction, no independence of the frozen exteriors, and no global contraction of the slab are needed.

The relative local variance and overlap needed on the refining Wilson family remain open. The estimates below have finite-cutoff content even when ordinary detector variances diverge in the continuum. A two-channel example shows a strict separation from full contraction.

### 1. Two columns on the actual Wilson history

Use [the nested prediction](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/directional.md#the-nested-experiment) with step $b>0$ in physical time. Keep spatial links on both bounding slices. Integrate temporal links incident from the interior. With the period sufficiently large, put the old faces $X$ at $-jb,R/2+jb$ and the new faces $Y$ at $-(j+1)b,R/2+(j+1)b$. Let $\mathcal F_j$ denote the old exterior. For a real column $U=(U_0,U_1)^t$ supported strictly inside the initial half-torus put
$$
 G_j=\mathbb E[U\mid\mathcal F_j]=\mathbb E[U\mid X],\qquad
 A_j=\mathbb E[G_jG_j^t].
$$
The second equality uses plaquette factorization. The tower property and the same factorization give $G_{j+1}=\mathbb E[G_j\mid Y]$. Everything through section 4 uses ordinary finite positive probability. Choose zero-mean readings by taking translation differences.

Here is one implementation using only the already matched $T^E_{44}$ label. Use a fixed difference of time translates at $d,d+u$ with $d,u>0$ as $U_0$. Apply the centred Euclidean spacetime Laplacian stencil divided by $\Lambda^2$ to this whole difference to obtain $U_1$. Its physical step $\epsilon<d$ belongs to the allowed grid union. Keep all placements fixed through the two continuum limits, then take $\epsilon\downarrow0$ at fixed depth. This uses [the two-point moving seam identity, (1) and §5](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/charge-through-seam.md), with all hypotheses there on the same history and simultaneous separated placements. The outer-grid step $b$ stays fixed while refining that stencil. One can first synchronize the grids along compatible subsequences. No derivative of a coincident bare insertion is estimated.

On a shell $s=E^2-|\mathbf p|^2$ each leg of the stencil multiplies by
$$
 \frac{2}{\Lambda^2\epsilon^2}
 \left(\cosh(\epsilon E)-1+\sum_{a=1}^3[\cos(\epsilon p_a)-1]\right)
 \longrightarrow s/\Lambda^2 .
$$
Positive clearance and the forward cone dominate the products of both multipliers by a heat tilt times a polynomial when $\epsilon<d/2$. Thus the ordered limiting matrix is
$$
 A(t)=\int e^{-tE}(1,z)^t(1,z)\,d\mu,\quad
 z=s/\Lambda^2,\quad t=2jb,\quad
 d\mu=e^{-2dE}(1-e^{-uE})^2d\nu_{00}.
$$
Here the superscript on the row means transpose and $d\nu_{00}$ is the joint spectral measure of the density, averaged over the selected phases for the periodic experiment. This construction keeps scalar and possible null contributions. It avoids assuming a new seam theorem for Euclidean momentum density. The increment removes the apex. A null shell counts as one mass value at zero. By the conserved shell decomposition every positive spin-two mass occurs in this measure arbitrarily near rest via nonzero momenta. Hence its second distinct mass edge $a_1$ is at most the first accumulation point of the spin-two support. A pure single-shell measure would give a singular matrix and is excluded under the [accumulation theorem](https://github.com/arivero/ym-gap/blob/964b96c642c00fb0e91bdd75734d855efbc4b54e/notes/spin-accumulation.md). At any fixed depth use sufficiently fine stencil and cutoff tails for positive definiteness.

In particular, at each fixed $t$,
$$
 S(t)=\min_\lambda\int (z-\lambda)^2e^{-tE}d\mu
     =\frac{\det A(t)}{A_{00}(t)}.
$$
The determinant is one half the integral over two independent copies with insertion $(z-z')^2$. Its exponential rate is $a_0+a_1$, with $a_0$ the first mass edge. Here $a_1$ equals $a_0$ if infinitely many masses approach $a_0$. The rate of $S$ is exactly $a_1$ by subtraction, without specifying residues or a threshold power. Also
$$
 q(t)=\min_{c\ne0}\frac{c^t A(t+2b)c}{c^t A(t)c}
   \ \uparrow\ e^{-2ba_1}.
$$
These are the determinant and uniform polynomial arguments of section 3 of the accumulation paper. They apply unchanged with a possible mass at zero, since boosts on the punctured null cone reach arbitrarily small positive energies.

For the averaged experiment a common conclusion for all phases uses the full-support and continuity hypotheses of [the phase argument](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/propagation.md#5-what-reaches-each-phase), now on **joint** spectral patches. For clarity, test against nonnegative continuous functions compactly supported in energy and momentum. Fixed heat padding bounds the masses uniformly. On a compact energy interval the algebra generated by time shifts and spatial characters separates the joint points. Equivalently use smooth compact Fourier tests in momentum with integrable translation kernels, and approximate continuous energy cutoffs by polynomials in $e^{-hE}$ on $[0,1]$. Uniform Gram bounds and separated continuum readings at fixed translations give continuity in the phase. If the average has at most one mass below $M$, no phase may supply two distinct masses there, since disjoint small joint neighborhoods of the two would both have positive average. The conclusion for a selected phase alone needs only its own limiting matrix. An arbitrary mixture without the support hypothesis controls almost every phase.

### 2. A loss of area

Whiten at the old face by $V=A_j^{-1/2}G_j$. Write
$$
 B=\mathbb E[\mathbb E(V\mid Y)\mathbb E(V\mid Y)^t],\qquad
 W=I-B=\mathbb E\operatorname{Cov}(V\mid Y).
$$
Two independent replicas of the history give the unit vector
$$
 Z=2^{-1/2}\det(V^{(1)},V^{(2)}).
$$
Indeed the covariance of $V$ is $I$. Conditioning on the two new faces maps each factor to its own conditional expectation. Therefore
$$
 \|\mathbb E[Z\mid Y^{(1)},Y^{(2)}]\|^2
  =\det B=\frac{\det A_{j+1}}{\det A_j},
 \qquad
 q_j=\lambda_{\min}(B)=1-\lambda_{\max}(W).
$$
A single direction of variance loss $\lambda_{\max}(W)\ge\delta>0$ implies $q_j\le1-\delta$ and $\det B\le1-\delta$ even if the other direction is predicted perfectly. A trace loss $\operatorname{tr}W\ge c$ gives $q_j\le1-c/2$ and $\det B\le(1-c/2)^2$. More directly, an area loss $1-\det B\ge\eta$ gives $q_j\le\sqrt{1-\eta}$. No sign assumption on the mixed reading enters.

For a common directional loss $\delta$ in the ordered lower limits along **any unbounded sequence of depths**, the increasing limit for $q(t)$ yields
$$
 a_1\ge-\frac{\log(1-\delta)}{2b},\qquad
 \Delta\ge-\frac{\log(1-\delta)}{4b}.
 \tag{1}
$$
The residual obeys $S(t)\le e^{-a_1t}\int(z-a_0^2/\Lambda^2)^2d\mu$ by choosing the trial that cancels the first shell. This prefactor is finite by heat padding, including when $a_0=a_1$. Alternatively, the determinant ratio itself increases in the continuum with fixed step by Laplace positivity. Area loss $\eta$ on unbounded depths gives $\Delta\ge-\log(1-\eta)/(8b)$. No multiplication of noisy finite-cutoff survival rates before taking the physical limits is needed.

### 3. A conditional Wilson box with a free branch

Select deterministic disjoint spacetime boxes $I_i$ meeting the old seam and the new seam, with fixed physical widths and a gap or pinned collar ensuring no plaquette meets two active sets. It suffices to cover part of either seam. Freeze all other links $Z_0$. The exact conditional laws inside are independent products over boxes given $Z_0$. Let $X_i,Y_i$ be the segments of the two faces in box $i$. Given $Z_0$, the old normalized column is a function of the $X_i$ alone. The remainder of the new face is already fixed. Integrate other links in each box with the original Wilson density to obtain the channel $k_i(dy\mid x,Z_0)$ from $X_i$ to $Y_i$. No channel between two entire spatial sections need be estimated.

One may reveal in each box a label $L_i=L_i(X_i,Z_0)$, such as a binary classifier, and give away every $X_i$ in boxes to be skipped. Use $\mathcal C=\sigma(Z_0,(L_i)_i)$. Labels are separate per box at fixed $Z_0$, so conditional independence is preserved. Choose boxes to skip using $Z_0$ or the local label. Suppose within each retained label the row overlap obeys
$$
 \inf_{x,x'}\int\min\{k_i(y\mid x,Z_0), k_i(y\mid x',Z_0)\}\,dy
 \ge \kappa>0 .                                                    \tag{2}
$$
An essential bound in the conditional prior suffices. Here the densities use the Haar measure on the observed face links. A sufficient local check is an upper bound $D$ on the oscillation of the log likelihood ratio between these rows, giving $\kappa\ge1-\tanh(D/4)$ as in [the box comparison, §2](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/box-variance.md#2-a-two-boundary-integral). Only mixed changes of the integrated box partition function matter. No bound is placed on rows in different labels.

Then the **matrix** inequality is
$$
 W\succeq \kappa\,T,\qquad
 T=\mathbb E\operatorname{Cov}(V\mid\mathcal C).                       \tag{3}
$$
For a single conditional channel, the return Markov operator on inputs, drawing an output and then an input from its posterior, is positive and self-adjoint. Its row total variation diameter is at most $1-\kappa$ by (2). Iteration contracts oscillation by this factor per step. For each bounded centered function this bounds the $n$th return correlation by a fixed prefactor times $(1-\kappa)^n$. Spectral positivity and density bound the centered operator norm by $1-\kappa$. For a product of channels, decompose into tensor summands with centered factors on a nonempty set of indices. Each return norm is at most $1-\kappa$ even when the number of boxes grows. Thus at fixed $\mathcal C$, conditioning on the $Y_i$ loses at least fraction $\kappa$ of every conditional variance. Conditioning on $(\mathcal C,Y)$ can only reduce the expected residual compared with conditioning on $Y$. Apply this to each scalar projection of $V$ to obtain (3).

In particular, it suffices that the frozen exterior and labels account for all but one direction with a fixed **mean square error in that direction**. Precisely, if the smaller eigenvalue of $\mathbb E[\mathbb E(V\mid\mathcal C)\mathbb E(V\mid\mathcal C)^t]$ is at most $1-\theta$, then $\delta=\kappa\theta$ in (1). The larger eigenvalue may be one. Choosing one slightly bad bit independently in each cell need not leave such a direction. The test charges the joint information in all those bits, including the exterior.

A version with only trial overlaps is useful. Take any real $R$ with $\mathbb E[R\mid\mathcal C]=0$. Then $\lambda_{\max}(T)\ge|\mathbb E[VR]|^2/\mathbb E[R^2]$. For example center a local gauge-invariant loop on each assigned cell under its actual label-conditioned box law. The resulting tests are orthogonal across boxes. Sum their squared overlaps with a common unit direction in $V$, divided by their individual squared norms, to obtain a lower bound for $\theta$. The sums permit each individual overlap to vanish as the spatial support grows.

### 4. Local averages without a worst-case row bound

An alternative to (2) uses only *pairs* of input rows averaged with the actual prior, at the cost of testing the single-box components of the predictor. Use the same boxes and condition just on $Z_0$. Suppress this conditioning in the notation. Let $\pi_i$ be the true input marginal and put
$$
 f_i(x)=\mathbb E[V\mid X_i=x]-\mathbb E V,\qquad
 \eta_i(x,x')=\int\frac{2k_i(y\mid x)k_i(y\mid x')}{k_i(y\mid x)+k_i(y\mid x')}\,dy .
$$
Give the integrand value zero when both vanish. With $\delta f_i=f_i(x)-f_i(x')$ the following bound uses the **old** predictions only,
$$
 W\succeq\frac14\sum_i\mathbb E_{Z_0}\!\int
   \eta_i(x,x')\,\delta f_i\,\delta f_i^t\,d\pi_i(x)d\pi_i(x').       \tag{4}
$$
In the product decomposition the conditional expectation from inputs to outputs preserves each centered subset of indices. Conditional loss is the sum of nonnegative losses on these orthogonal subsets. In particular retain the singleton terms $f_i$. For any estimate $g(y)$ of a scalar component $f$ in one box, minimizing the sum of the two squared errors at fixed $y$ with weights $k_x(y),k_{x'}(y)$ gives
$$
 \int k_x|f(x)-g|^2+\int k_{x'}|f(x')-g|^2
   \ge\tfrac12\eta_i(x,x')|f(x)-f(x')|^2 .
$$
Integrate under the product prior and choose the best estimator to get (4). The same proof allows grouping $x$ by the value of $f_i(x)$, using the corresponding mixture rows. Unlike a global Doeblin requirement, (4) discards pairs on which overlap fails. If the largest eigenvalue of the right side is bounded below by $\delta$, (1) follows.

#### One unresolved channel in a triple

There is a complementary test in terms of triangular area, useful when information about separated rows comes as a *disjunction*. At fixed exterior take one box with $C_i=\mathbb E f_i f_i^t\succ0$ and let $v=C_i^{-1/2}f_i$. Draw three independent inputs. Put
$$
 \mathcal A=\det(v_1-v_3,v_2-v_3),\qquad
 \eta_*=\tfrac16\mathbb E[\mathcal A^2\max_{j<l}\eta_i(x_j,x_l)].
$$
Since $v$ is centered and whitened, expansion gives $\mathbb E\mathcal A^2=6$. Thus $\eta_*$ only requires that **one** pair overlap in triples carrying a share of the area. A binary label is one way of ensuring this by pigeonhole. It need not be identified.

For the conditional mean estimator of $v$ write $e_j$ for its squared prediction error averaged in the row at $x_j$. The preceding pair inequality gives $\eta_{12}|v_1-v_2|^2\le2(e_1+e_2)$. Integrating out the third draw gives
$$
 \mathbb E_3\mathcal A^2
  = |v_1-v_2|^2+\det(v_1,v_2)^2
  \le |v_1-v_2|^2(1+\min(|v_1|^2,|v_2|^2)).
$$
Pair $e_1$ with $1+|v_2|^2$ and $e_2$ with $1+|v_1|^2$. Independence gives $\mathbb E[\eta_{12}\mathcal A^2]\le12\,\mathbb E e_1$. Sum over pairs to obtain $\mathbb E e_1\ge\eta_*/6$. Hence
$$
 \operatorname{tr}W\ \ge\
   \tfrac16\sum_i\mathbb E_{Z_0}[\lambda_{\min}(C_i)\eta_{*,i}].
                                                                    \tag{5}
$$
Use zero for singular boxes. Equations (3), (4) and (5) are alternatives. The last can lose sensitivity if the local signal is one-dimensional in every box. The two-copy norm in section 2 needs no third dynamical replica. The three draws here only assess overlap of finite conditional kernels.

### 5. A control with an arbitrarily slow direction

Take independent stationary zero-field Ising chains with one-step correlations $a,\rho$ in $(0,1)$, denoting their spins by $\sigma,\tau$. The transition is $(1+a x y)/2$ or $(1+\rho x y)/2$. Use the two source readings $\sigma+\tau,\sigma-\tau$. At distance $j$ the predictors on a one-sided seam are $a^j\sigma\pm\rho^j\tau$ by the Markov property. The same limit holds at each fixed $j$ on sending the opposite face of a ring to infinity. After whitening and an orthogonal change of basis the old column is $(\sigma,\tau)^t$. The true determinant ratio is $a^2\rho^2$. Both raw predictors can be dominated by a mode whose contraction tends to one as $a\uparrow1$ with $a>\rho$.

Take a box containing the old and new sites and pin the sites immediately before and after them. Reveal the old slow spin as a label. All rows within a label have identical slow output laws. For the other spin the law of $y$ given old spin $x$ and right pin $c$ is proportional to $(1+\rho xy)(1+\rho yc)$. Its mean is $\rho(x+c)/(1+\rho^2xc)$, so the two rows have variation distance $\rho/(1+\rho^2)$. The expected variance of the old fast spin given the pins is
$$
 \theta=\frac{(1-\rho^2)(1-\rho^4)}{1-\rho^6}.
$$
Indeed the old conditional mean for left and right pins $l,c$ is $(\rho l+\rho^2 c)/(1+\rho^3 lc)$ and their joint probabilities are $(1+\rho^3 lc)/4$. At $\rho=1/2$, $\theta=5/7$ and $\kappa=3/5$, so the directional loss certified by (3) is at least $3/7$ uniformly in $a$. The loss in the slow direction is $1-a^2$. This control checks the probabilistic step only. In particular its two-state slow spectrum carries no relativistic charge theorem.

### 6. What the local criterion costs

The [earlier box traversal](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/box-variance.md#3-averaging-the-pinned-data) needs an averaged variance transmission coefficient below $1/324$ to dominate branching. The [five-band argument](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/slab-bridge.md#2-a-test-involving-a-finite-number-of-bands) asks for a ratio above $1/7$ and capture by an auxiliary-generator trial on its source version. Here any $\kappa\theta>0$ uniformly at unbounded depths suffices, but the boxes must remove an appreciable share of one direction of the *surviving normalized column*. Those requirements concern different laws and observables. There is no general ordering of the numerical thresholds.

A bare finite-link lower bound on Wilson densities deteriorates with the number of incident plaquettes and the bare coupling. The fixed-stop [last-noise estimate](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/nonlinear-response.md#5-leaving-an-arbitrary-nonlinear-exterior-in-the-test) gives an explicit $e^{-2z_*N}$ for suitable Haar-centered readings of $N$ stopped links. At fixed physical stop that is a positive number. It does not apply directly to these seam predictors on fine links. Conditional on the fine field, resampling only the last added noise cannot change a function of the fine seams. One must either integrate the physical bridge or establish a relative replacement on both surviving columns.

The residual route isolates two distinct Wilson targets. First, bound the *mixed* boundary dependence of an integrated box of fixed physical dimensions, possibly within classes and with bad boxes revealed. Second, show that variations still surviving those revelations have appreciable projection on at least one normalized direction. Only the second comparison involves late-depth preparations in (3). For (4), a correlation of large projected differences with appreciable conditional overlap suffices instead. Uniformity in the ordered limits is essential. Infinitesimal relative errors of the primary column need not be small compared with the orthogonal residual. No lower bound on either required Wilson quantity is claimed.

## Part II. What can the Wilson law hide from the next seam?

**Question.** Can we obtain a cutoff-uniform variance estimate across two physical seams without a uniform overlap between every pair of Wilson bridge rows?

**Result.** The Wilson area information estimate supplies a nonzero averaged overlap, bounded-cost local perturbations and a finite number of highly predictable orthogonal curvature coordinates per buffered box. It also bounds the loss of nonlinear multi-box functions by a sum of conditional entropy powers, with a specific correction for the omitted collars. The remaining physical issue is the share of the normalized, surviving two-column signal in those directions. There is no proof here of a positive Wilson mass gap.

### 1. Local geometry and averaged overlap

Use the two-face setup of Part I. On the finite Wilson torus let $X$ denote the old pair of faces, $Y$ the pair advanced by $b$ on both sides, and $V$ the two real old seam predictions whitened to $\mathbb E VV^t=I_2$. The predictors are centered. Write $W=\mathbb E\operatorname{Cov}(V\mid Y)$. For any unit column $v$ a lower bound $\delta>0$ for $v^tWv$ along unbounded depths in ordered physical limits gives $\Delta\ge-\log(1-\delta)/(4b)$, under the moving-seam and charge inputs of Part I.

Choose finitely many disjoint boxes of fixed physical dimensions meeting the old and new faces. No plaquette meets two active link sets. Let $Z$ be all other links, $X_i,Y_i$ the two face portions in box $i$, and $S_i\subset X_i$ an inner patch at fixed physical distance $r>0$ from both $Y_i$ and $Z$, including a rounding margin. The pairs $(X_i,Y_i)$ are independent **conditional on $Z$**. The box laws need not agree. The dependence of $V$ on the rest of the old faces is fixed by $Z$.

Assume the inputs of [the Wilson area information calculation, §1](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/area-information.md#1-statement). Applied to the original fine links it gives, in nats,
$$
 \mathbb E_Z I_i(Z)=I(S_i;Y_i\mid Z)
 \le I(S_i;Y_i,Z)\le C_r<\infty .
 \tag{1}
$$
Here $I_i(z)$ is the mutual information in a single pinned box. The fixed constant includes the bounded number of physical covering cubes and is uniform in fine spacing, period and position. This is an averaged statement, with no bound at each imposed exterior. There is no such implication for $X_i$ touching the frozen wall.

Write $k_s$ for the conditional output law given $S_i=s,Z=z$, integrating the active collar. Let $p$ be its input mixture. With independent input draws given $z$, define the harmonic overlap $\eta(s,s')=\int 2 k_s k_{s'}/(k_s+k_{s'})$. Then
$$
 \mathbb E_Z\mathbb E_{s,s'\mid Z}\eta(s,s')\ge e^{-2C_r}.
 \tag{2}
$$
Indeed, the affinity $\int\sqrt{k_s p}$ is at least $\exp[-D_{\rm KL}(k_s\Vert p)/2]$ by Jensen. The mean affinity between two independent rows is $\|\mathbb E_s\sqrt{k_s}\|^2\ge(\mathbb E_s\int\sqrt{k_s p})^2\ge e^{-I_i(z)}$. The harmonic overlap dominates the squared affinity by Cauchy–Schwarz. Average and use Jensen twice. This does not bind differences concentrated only on nearly disjoint pairs.

### 2. Two or more independent curvature coordinates without a bare Fisher cost

Choose $p$ disjoint plaquettes in each core and take the real traces of their holonomies. Conditional on $Z=z$, apply their consecutive conditional distribution functions in a fixed order, then the inverse normal distribution function. The vector $R_i$ is exactly standard Gaussian. At each finite coupling the complete conditional density is positive and smooth relative to Haar. The level sets of the nonconstant analytic trace of each independent plaquette have Haar measure zero, and conditional laws of one given its predecessors are atomless. Gauge transformations of the pins induce changes of variables preserving these distributions. The construction also works for other jointly atomless gauge-invariant local coordinates with continuous conditional laws. It does not assert that one elementary plaquette retains a macroscopic stress overlap.

Put $B_i=\mathbb E[\mathbb E(R_i\mid Z,Y_i)\mathbb E(R_i\mid Z,Y_i)^t]$. The mean conditional covariance is $I_p-B_i$. At fixed $z$ call that conditional covariance, averaged over outputs, $L_i(z)$. Gaussian maximal entropy and concavity of log determinant give
$$
 -\tfrac12\log\det L_i(z)\le I(R_i;Y_i\mid Z=z)\le I_i(z).
$$
All eigenvalues of $L_i(z)$ are at most one. Taking expectations gives
$$
 I_p-B_i\succeq e^{-2C_r}I_p,\qquad
 \operatorname{tr} B_i\le 2C_r.
 \tag{3}
$$
The second bound uses $1-x\le-\log x$. For arbitrary $p$, at most $2C_r/\epsilon$ orthogonal eigenvectors of $B_i$ have predictable squared norm greater than $\epsilon$. In particular two independent local coordinates of loss at least $1-\epsilon$ are available whenever $p>2C_r/\epsilon+1$. The box may contain any fixed finite number after sufficient refinement. The eigenvectors here are deterministic for the given law and box. They do not adapt to the frozen field.

For deterministic vectors $a_i$ with $\sum_i|a_i|^2=1$, take $R=\sum_i a_i^t R_i$. It is standard normal conditionally on Z. Set $\mathcal E=(Z,Y)$. The law of the actual active Wilson links at fixed $\mathcal E$ may be tilted by
$$
  \exp\{\tau R-\log\mathbb E(e^{\tau R}\mid\mathcal E)\}.
$$
Keep $\mathcal E$ at its original law. These are exact conditional action perturbations. Their score at zero is $R-\mathbb E(R\mid\mathcal E)$ and their Fisher cost is between $e^{-2C_r}$ and one by (3) and conditional product structure. The reverse relative entropy from the original law to the perturbed law is at most $\tau^2/2$ by Jensen. This cost has no factor of the number of links, replicas, boxes or bare coupling. Unlike a perturbation of an independent final blocking noise, the action is changed on actual fine gauge links. This comparison makes no claim about the kinetic cost of implementing a particular deterministic flow. Bounded smooth tests can approximate the score in $L^2$ at each finite cutoff by truncation, density and gauge averaging.

Let $B$ be the block diagonal sum of the $B_i$, and let $J$ have columns $\mathbb E[V(R_i-\mathbb E[R_i\mid\mathcal E])^t]$. These columns are the two directional response components under the local tilts. Projection gives
$$
 W\succeq J(I-B)^{-1}J^t .
$$
A lower bound on just one singular value suffices. Alternatively let $\Pi$ retain eigenvectors of $B$ with eigenvalues at most $\epsilon$. If a unit direction $g=v^t V$ has squared projection $p_g=\|\Pi\mathbb E[(R_i)_i g]\|^2>\epsilon$ onto this orthonormal family, then
$$
 v^tWv\ge
 \left(\sqrt{p_g(1-\epsilon)}-\sqrt{(1-p_g)\epsilon}\right)^2 .
$$
Indeed the normalized projection of $g$ predicts with squared norm at most $\epsilon$ from $\mathcal E$. Resolve its overlap with $g$ along $\mathcal E$ and its orthogonal complement and use Cauchy–Schwarz. This is a relative test on the surviving plane. The constants in (3) supply detector variation. The physical overlap $p_g$ requires a further estimate.

**A single translated box.** Use deterministic translated boxes, and choose each statistic using only its interior and the local boundary links on incident plaquettes. Form $T_i=R_i-\mathbb E[R_i\mid Z,Y_i]$. Its conditional centering and the Markov property give orthogonality across boxes. Merely centering an arbitrary exterior-dependent rule in each box would fail. For example, the product of two independent fair signs has conditional mean zero given either sign and could be used twice. Write $L=\mathbb E[T_i T_i^t]$ and $J_i=\mathbb E[V T_i^t]$. The optimized one-cell score of Part III is
$$
 P_{\rm box}=\|J_i L^{-1/2}\|_{\rm op}^2,\qquad
 \|J_i\|_{\rm op}^2\le P_{\rm box}\le e^{2C_r}\|J_i\|_{\rm op}^2.
$$
This follows by optimizing over the two source directions and all linear combinations of the cell coordinates, using (3). A single singular value of $J_i$ of order $t^{-3/4}$ can therefore suffice. The mixed reading is with $V$, which uses the predicted source. The direct protocol in Part IV dispenses with the Gaussian coordinates entirely.

### 3. Count every nonlinear interaction in the first box order

Let $g=v^tV$ be a fixed unit direction and work at fixed exterior $Z=z$. Order the boxes in any way fixed before revealing their interiors. With all expectations in this paragraph conditional on $z$, write
$$
 d_i=\mathbb E[g\mid X_{\le i}]-\mathbb E[g\mid X_{<i}].
$$
The old face is exhausted after all $X_i$ and $Z$ are given. For each $i$,
$$
 \mathbb E[d_i\mid Y]=\mathbb E[d_i\mid Y_{\le i}],
 \qquad \mathbb E[d_i\mid Y_{<i}]=0 .
$$
The first identity uses independence of future boxes and the second uses the zero conditional mean at fixed past inputs and independent generation of the past outputs given those inputs. The projected increments are orthogonal. By first giving the entire frozen exterior away and then the earlier inputs for each term,
$$
 \begin{split}
 v^tWv &\ge\mathbb E_Z\sum_i \mathbb E[\operatorname{Var}(d_i\mid Y_{\le i},Z)\mid Z]\\
 &\ge\sum_i\mathbb E\operatorname{Var}(d_i\mid X_{<i},Y_i,Z).
 \end{split}                                                     \tag{4}
$$
This avoids the restriction to singleton components. A product with zero mean in every box, for example, contributes at its last revealed variable. The order can depend on $Z$. Choosing it after seeing internal values generally breaks the product argument.

At fixed $P_i=(Z,X_{<i})$ let $f_i=\mathbb E[d_i\mid P_i,S_i]$, $a_i=\mathbb E[d_i^2\mid P_i]$, $s_i=\mathbb E[f_i^2\mid P_i]$ and $l_i=a_i-s_i$. These are scalar variances using the conditional centering. The only omitted dependence is the **current** active collar in $X_i\setminus S_i$. All earlier collars may enter without penalty. For a real variable $T$ set $N(T)=\exp(2h(T))/(2\pi e)$ using differential entropy in nats, with zero used for missing density or entropy minus infinity. Write $N_i$ for the entropy power of $f_i$ at that past. From (1), independence of box $i$ from the past at fixed Z, data processing and the maximum entropy bound at fixed variance,
$$
 \mathbb E[\operatorname{Var}(f_i\mid P_i,Y_i)\mid P_i]
   \ge H_i=N_i e^{-2I_i(Z)} .
$$
In detail $h(f_i\mid Y_i)\ge h(f_i)-I_i(z)$ in the fixed-past experiment. The conditional Gaussian variance bound followed by Jensen gives the claim. It is not necessary to assume that the posterior is Gaussian.

One consequence of (4) is the sum of $(\sqrt{H_i}-\sqrt{l_i})_+^2$ averaged over the pasts. Orthogonality in the core projection improves this. For $s_i>0$ the cosine between $d_i$ and $f_i$ is $\sqrt{s_i/a_i}$. Resolve the inner product of their two normalizations along the output projection and its orthogonal complement. Since the latter component of the normalized $f_i$ has length at least $\sqrt{H_i/s_i}$, the angle inequality gives
$$
 \boxed{\quad v^tWv\ge
    \sum_i \mathbb E\left[\sqrt{H_i}
        -\sqrt{l_i(1-H_i/s_i)}\right]_+^2 .\quad}                \tag{5}
$$
Use zero for a zero core. The formula is exact as an inequality with measurable single-box inputs and arbitrary nonlinear dependence on previous boxes.

The same estimate holds with $f_i$ any orthogonal projection of $d_i$ onto centered functions of the core at that past. In particular use the span of the independent Gaussian coordinates from section 2. Conditioned on the past, $N_i=s_i$ for a nonzero such projection. This includes adaptive linear combinations chosen from the past, while (1) still holds at fixed $z$. Alternatively use the rank of the full conditional regression $f_i$ given that past to produce a single standard normal score $r_i$. With a continuous distribution take $r_i=\Phi^{-1}(F_{f_i}(f_i))$. Then the projection variance is $\mathbb E[f_i r_i\mid P_i]^2$. The new $l_i$ includes its non-Gaussian distortion. Atoms can be randomized by an independent uniform within each quantile jump. This adds no information about the output. The correlation is computable by the sorted one-dimensional distribution alone.

**A quantitative sufficient condition.** Retain only pasts with $I_i(Z)\le K$, $N_i\ge\zeta s_i$ and $l_i\le\lambda s_i$. Put $h_*=\zeta e^{-2K}$. If the sum of the retained expected $s_i$ is at least $\tau>0$, then
$$
 v^tWv\ge \tau\left[\sqrt{h_*}-\sqrt{\lambda(1-h_*)}\right]_+^2.
 \tag{6}
$$
In particular $\lambda<h_* /(1-h_*)$ suffices for a strictly positive loss. This condition is at one fixed physical resolution and applies with the infimum over increasingly late trials taken only after the ordered physical limits.

It is important that the information bound is an average. For a chosen direction one sufficient control of concentration on exceptional exteriors is
$$
 \sum_i\|\mathbb E[s_i\mid Z]\|_{L^p(Z)}\le B,\qquad p>1 .
$$
By Hölder and Markov the expected total $s_i$ lost by discarding $I_i>K$ is at most $B(C_r/K)^{1-1/p}$. Alternatively use a weighted entropy hypothesis $\sum_i\mathbb E[s_i I_i(Z)]\le D$. When $l_i=0$ and $N_i\ge\zeta s_i$ on a selected set of total expected variance $\tau$, Jensen gives $v^tWv\ge\zeta\tau\exp(-2D/\tau)$. The unweighted estimate (1) alone does not control this weighted average.

**Why the collar appears.** The product boxes have active inputs touching the frozen wall, while the Wilson information theorem assumes physical separation. Replacing $I_i(Z)$ by $I(X_i;Y_i\mid Z=z)$ removes $l_i$, but its uniform integrated bound is unavailable here. Conditioning additionally on active collar links is not harmless. For instance independent finite uniform labels S and Y become perfectly correlated at fixed $S+Y$ modulo the alphabet size although their unconditional information vanishes. Conversely omitting the walls spoils the projected martingale orthogonality. Equations (4)–(6) keep both effects explicit.

### 4. A uniform Wilson result for nonlinear calibrated curvature readings

Here is a version that needs **no lower bound on differential entropy** of the chosen nonlinear detector. At fixed $P_i$ take the $p$ independent uniform coordinates from the curvature construction before the Gaussian quantile. Project the martingale difference onto all centered polynomials of total degree at most $q\ge1$ in them. Call this $f_i$ again. The coefficients can depend arbitrarily on the past, including arbitrarily many earlier cells. For $s_i>0$ the replacement
$$
 H_i=s_i\,\mathcal B_{p,q}(I_i(Z)),\qquad
 \mathcal B_{p,q}(K)=\frac{1}{2(q+1)^2}
 \left(\frac{e^{-2(K+\log2)}}{2p(q+1)}\right)^{2q}
 \tag{7}
$$
is valid in (5). In particular a fixed positive information budget gives a uniform nonzero loss for the entire local polynomial space at fixed $p,q$, independent of the coefficients and of any growth of the total spatial volume through earlier arguments.

**Proof.** Let $f$ be any variance-one polynomial of degree at most $q$ of a uniform $p$-cube input. For every $y$ there exists a point of the cube with $|f-y|\ge1$. On a ray from that point to the boundary, scale the ray parameter to $[0,1]$. If $|f-y|\le a$ on a length fraction $\xi>0$, one can choose $q+1$ points there separated by at least $\xi/(2(q+1))$ by successively excluding intervals of twice that radius. Interpolating back to the initial point gives
$$
 1\le(q+1)a\,[2(q+1)/\xi]^q.
$$
The radial volume fraction is at most $p\xi$, by the radial Jacobian. Integrate over rays. The largest mass in an interval of radius $a$ is at most $2p(q+1)((q+1)a)^{1/q}$.

For any estimator $\widehat f(Y_i)$ let $A$ be the event of absolute error at most $a$. Under the independent input and output law this has probability at most that small-ball bound. Under the true joint law the relative entropy is at most $K=I_i(Z)$ for the calibrated core and output at the fixed past. Applying relative entropy to the binary event gives
$$
 \Pr(A)\log(1/\Pr_{\rm ind}(A))\le K+\log2 .
$$
Choose $a$ to make the small-ball bound $e^{-2(K+\log2)}$. At least half the probability lies outside the interval, so the mean square error is at least $a^2/2$. This gives (7).

The same small-ball proof at fixed past works directly with any measured conditional concentration function. In particular a singular law can pass. The explicit estimate is weak for large $p,q$ or a loose information budget. It is the fixed-complexity nature of the local test that matters. No regularity is imposed on the dependence on earlier boxes. For a single polynomial detector of the core with exterior-independent unit conditional variance, Jensen also gives unconditional loss at least $\mathcal B_{p,q}(C_r)$, since the right side is convex in K.

### 5. Realizing the local score by genuine group rotations

The conditional tilts in section 2 need not be implemented by changing a sampled auxiliary noise. At finite cutoff fix all links in $\mathcal E$ and vary only the remaining links, in their product compact connected group. For a smooth bounded gauge-invariant local score $R$ use the conditional density $p_\tau\propto p_0 e^{\tau R}$ relative to product Haar. Solve
$$
 -p_\tau^{-1}\operatorname{div}(p_\tau\nabla\psi_\tau)
       =R-\mathbb E_\tau[R\mid\mathcal E]
$$
with conditional mean zero. The source is centered and the operator is uniformly elliptic on this compact product at each fixed regulator and pinned configuration, with constants in the kernel. A solution follows by the weighted Poincaré inequality from the finite max-to-min density ratio, the weak variational equation and elliptic regularity. Uniqueness with the normalization gives gauge covariance under simultaneous transformations of links and pins. For sums on disjoint boxes one can solve independently inside each box, since pinning the new face retains the product law.

The link equations $\dot U_e=(\nabla_e\psi_\tau)U_e$ use left variation coordinates in the product metric. Their smooth flow transports $p_0$ to $p_\tau$ by $\partial_\tau p_\tau=-\operatorname{div}(p_\tau\nabla\psi_\tau)$. Thus the Fisher cost of the induced density at zero is exactly the conditional variance of the score averaged over the pins. It is the same cost as for the tilted action. For literal rank coordinates, first approximate by smooth bounded functions of the local fields and their fixed collars, then center the score conditionally in the equation. At each finite cutoff these approximations converge in score norm by conditional contraction. Gauge averaging preserves convergence. Normalizing the score retains both the upper and lower bounds to arbitrary fixed accuracy. A uniform kinetic bound on the solution gradient does not follow. That would be an extra requirement for an auxiliary diffusion clock, unlike the conditional redraw experiment here.

### 6. What remains to be demonstrated in the stress calculation

Finite Wilson positivity, the true plaquette Markov property and the area information estimates give (2), (3) and (7) on physical buffered boxes without invoking a spectral gap. In contrast to the [fixed stopped noise calculation](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/nonlinear-response.md#5-leaving-an-arbitrary-nonlinear-exterior-in-the-test), the trial coordinates are functions of the fine physical links. In contrast to a [seam divergence trial](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/seam-response.md), using conditional equilibrium instead of a shifted diffusion avoids claiming that a bounded divergence also bounds the tangent kinetic energy.

The dynamical target is to find one direction of the normalized two-column predictor with positive total conditional martingale variance in buffered cores and suitably low approximation cost in (5) or (6), or a measurable collective covariance with the local score of section 2. That estimate must hold after both physical limits, stencil refinement and at unbounded depths. A finite list of local curvature coordinates may capture only ultraviolet fluctuations. The area information input alone cannot guarantee that any prescribed collection overlaps the long-distance normalized Wilson signal.

## Part III. A single translated detector for a surviving Wilson direction

**Question.** How small a local response can still force a positive gap when an unknown light shell may dominate either original reading?

**Result.** One squared overlap of order $t^{-3/2}$ against a detector with controlled spatial Gram norm suffices. In one spatial direction the threshold is $t^{-1/2}$. The detector may vary with depth and cutoff. Its translates need only a finite Gram upper bound on a cube at the same depth. A single martingale variance or an orthogonal local innovation works on the old Wilson seam without any comparison of old and new face kernels. A second implementation uses only reflected, separated Wilson words without any seam predictor. These are sufficient hypotheses. No such lower bound on the actual Wilson history is proved here. A massive free-field control explains why even a fixed local operator with nonzero threshold coupling can fail the test and how a delayed trial can remedy it.

### 1. Spectral inputs and two mass directions

Use natural units, a fixed spatial grid length $h>0$ and depth $t=2jb$ as in Part I. Here $b$ is the physical thickness of one step, $d>0$ the preparation clearance and $u>0$ the time increment. Work with the matched, translation-normalized local $T_{00}$ in four dimensions in a Lorentz-invariant vacuum. Assume the positive conserved-tensor shell law of [the infrared analysis](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/infrared.md) and the local charge, cyclicity and accumulation theorem of [spin-accumulation §§1–3](https://github.com/arivero/ym-gap/blob/964b96c642c00fb0e91bdd75734d855efbc4b54e/notes/spin-accumulation.md). The continuum limit of the two predicted readings, with spatial translation $\mathbf x$ on one leg, is the matrix
$$
 A(t,\mathbf x)=\int e^{i\mathbf p\cdot\mathbf x-(t+2d)E}
 (1-e^{-uE})^2\,v(s)v(s)^*\,|\mathbf p|^4\frac{d^3\mathbf p}{2E}d\sigma(s),
 \quad E=\sqrt{|\mathbf p|^2+s},\quad v=(1,s/\Lambda^2)^\top .
 \tag{1}
$$
This uses the moving seam identity on translated placements when using actual conditional means. With reflected words in the physical reconstruction no moving seam theorem is needed. The increment removes all translation-invariant states and $\sigma$ may include a nonzero null shell at $s=0$. The full density contains every positive spin-two shell with nonzero momentum. Write $a_0,a_1$ for the first two distinct lower mass edges of $\sqrt{s}$, repeating $a_0$ when it accumulates immediately. In particular $a_1\le m_{\rm acc,2}\le2\Delta$ for one phase. For a common Wilson mixture the averaged measure contains the union of the phase supports up to closure if finite-translation pairings are continuous on a compact character space with full-support phase measure. To check this, at fixed heat padding use smooth Fourier tests in momentum with integrable translation kernels and approximate continuous energy windows by polynomials of $e^{-hE}$ on its compactified range. The masses are uniformly bounded by the padded norms. Nonnegative continuous compact patch tests detecting two distinct masses in a character detect them in the average as well. Then $a_1\le2\Delta_\alpha$ in **each** phase. The accumulation input is essential for ignoring even one shell, since arbitrary positive measures need not have this property. No extra light particle is posited.

Let $g$ be any normalized linear combination of the predicted vectors at this depth. The direction may depend on $t$. Its momentum law is (1) at zero displacement multiplied by $|c^*v(s)|^2$ in place of the matrix factor and divided by its integral. For all unit coefficient vectors this integral is positive. For $a_1<M'<M$, the integral restricted to $E<M'$ is bounded below by $\gamma e^{-tM'}$, $\gamma>0$, uniformly over the unit sphere. Indeed two distinct occupied mass neighbourhoods occur there, including boosts as close to rest as needed, and no linear polynomial in $s$ vanishes on both. The integral over $E>M$ with any fixed polynomial factor is $O_M(e^{-(t-t_0)M})$ by positive clearance at fixed $t_0$. Thus the normalized energy tails above $M$ vanish exponentially even with a fixed polynomial cost.

**Uniform mixed spatial differences.** For $S$ a subset of the three coordinate directions let
$$
 D_S=\prod_{i\in S}(\tau_{h e_i}-1),\qquad k=|S|,\qquad
 \gamma_0=1,\quad\gamma_1=7/3,\quad\gamma_2=21/5,\quad\gamma_3=33/5.
$$
Then
$$
 \limsup_{t\to\infty}\ \sup_g
 (t/h^2)^k\|D_S g\|^2\le\gamma_k a_1^k.                  \tag{2}
$$
For $k=0$ the right side is one. The finite differences themselves act on a fixed grid. No uniform derivative limit of lattice insertions is needed. Here is a proof that also covers a null shell. At fixed $m=\sqrt s$ set $T=t+2d$, $w=(1-e^{-uE})^2$, $r=|\mathbf p|$. Write $\langle\cdot\rangle_m$ for expectation with density proportional to $r^5 e^{-TE}w(E)dE$ on $E\ge m$. The variable $Y=T(E-m)$ has a density proportional to
$$
 y^{5/2}(2Tm+y)^{5/2}e^{-y} w(m+y/T).
$$
All its fixed moments are uniformly bounded. Divide by $(2Tm+1)^{5/2}w(m+1/T)$, bound below on $1<y<2$ and above by a fixed polynomial times $y^{5/2}e^{-y}$ using concavity of $1-e^{-uE}$. Uniformly for $m$ in compact subsets of $(0,\infty)$ the law tends with moments to gamma shape $7/2$ and rate one. Consequently
$$
 \langle(Tr^2)^k\rangle_m=\langle(2my+y^2/T)^k\rangle_m
 \longrightarrow 7\cdot9\cdots(5+2k)m^k.
$$
At $m\le\epsilon$ the left side for $k\ge1$ is at most $C_k(\epsilon^k+T^{-k})$. Use the uniform tail estimate for $m>M$, then send $\epsilon\downarrow0$ and $M\downarrow a_1$. Angular averaging divides the radial moment by $3\cdot5\cdots(2k+1)$ for distinct squared components. Since $|e^{ihp_i}-1|\le h|p_i|$, this proves (2). The bound is attained in the limit for the direction annihilating the isolated lowest mass if present, or any fixed nonvanishing direction when the bottom accumulates. In that case the mass law concentrates at $a_1$ and the difference quotient has the same limit as the derivative by one additional radial moment.

This is the two-column extension of the $7M$ momentum budget in [infrared (4)](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/infrared.md#a-spatial-test-insensitive-to-edge-thickness). The uniform bound over directions is needed because optimizing a trial overlap may rotate the surviving direction with depth.

### 2. A finite positive score test

Choose $p=1,2$ or $3$ coordinate axes and $Q_N=\{-N,\ldots,N\}^p$. For a trial vector $R$ let $B>0$ bound the largest eigenvalue of its translate Gram matrix on this cube. The row sum of absolute overlaps is sufficient. There is no assumption on correlations beyond twice the cube. Use one unit direction $g$ and set
$$
 f(n)=\langle g,\tau_{hn}R\rangle,\qquad P=\frac{|f(0)|^2}{B}.
$$
The detector need not be normalized independently. Given a two-component column of overlaps $w$ with the predictions, one may take $P=w^*A^{-1}w/B$ by optimizing the old direction. The real version uses transposes and real trials.

**Finite inequality.** Put $L=2N+1$, and write $[p]$ for the selected coordinates. Then
$$
 P\le\sum_{S\subset[p]} L^{|S|-p}2^{-|S|}
          \sum_{U\subset S}\|D_Ug\|\,\|D_{S\setminus U}g\| .          \tag{3}
$$
In one dimension this reads simply $P\le1/L+\|(\tau_h-1)g\|$.

For a real sequence $a$, express $a(0)$ as its average plus a sum of first differences $a(i+1)-a(i)$, $-N\le i<N$. The coefficient is $(N+i+1)/L$ for $i<0$ and $-(N-i)/L$ otherwise, each bounded by $1/2$ in absolute value. Apply the tensor product of these identities to $a=|f|^2$. The summand with differences on $S$ has weight at most $L^{|S|-p}2^{-|S|}$. In its discrete Leibniz expansion assign each difference to one of the two factors, with a possible forward shift of the other factor. Each product sums over a subrectangle of the cube. By Cauchy–Schwarz and the Bessel bound, the sum is at most $B\|D_Ug\|\|D_{S\setminus U}g\|$. Indeed taking forward differences of $f$ places backward differences on $g$ without changing their norm. The shifted translate lists remain inside $Q_N$. This proves (3) at **finite volume and cutoff**, and for any translation representation, without convergence rates.

Choose $N=N_t$ with $(2N_t+1)h/\sqrt t\to r_0\in(0,\infty]$. Take ordered physical limits at each depth first, allowing the score's ordered upper limit if detectors vary. By (2)–(3),
$$
 P_*:=\limsup_{t\to\infty}(\sqrt t/h)^p P
 \ \le\ \sum_{k=0}^p\binom pk r_0^{k-p}c_k a_1^{k/2},
 \qquad
 c_k=2^{-k}\sum_{l=0}^k\binom kl\sqrt{\gamma_l\gamma_{k-l}} .       \tag{4}
$$
Use $r_0^0=1$ also at infinity. A score exceeding the baseline $r_0^{-p}$ on any unbounded sequence forces a positive gap. At $p=1$,
$$
 \boxed{\quad\Delta_\alpha\ \ge\ \frac{3}{14}
               (P_*-r_0^{-1})_+^2 .\quad}
$$
At $p=3$, $r_0=\infty$,
$$
 \boxed{\quad\Delta_\alpha\ \ge\ \tfrac12(P_*/c_3)^{2/3},\qquad
 c_3=(\sqrt{33/5}+3\sqrt{(7/3)(21/5)})/4.\quad}
$$
The constants have the expected units: $P$ is dimensionless, $P_*$ has units of inverse length to the power $p/2$. Multiply gap bounds by $\hbar c$ for energy units. The finite cube choice $N_t$ growing slightly faster than $\sqrt t/h$ in reference units suffices. Inferring a bound from an upper limit requires a **lower** bound on the signal along an attaining subsequence. No estimate on one finite set of depths suffices.

Unlike the fixed-fraction ball in [spatial-volume §5](https://github.com/arivero/ym-gap/blob/6b9b8481c6478533457ccee090dbf7e259adcd47/notes/spatial-volume.md#5-a-test-by-revealing-spatial-patches), the test asks directly for one small signal. In the randomized-order setting averaging over such a ball gives a cell of at least this order. The new statement also allows arbitrary translated detector families with controlled Gram norms. It is not a proposed universal ordering of sufficient hypotheses.

### 3. What to read on the Wilson rows

**Seam detector.** At the old depth let $X$ be the two faces, $U$ the matched initial column, and $G=\mathbb E[U\mid X]$. For any observable $R$ measurable on the old faces the overlap is $w=\mathbb E[U\overline R]$. The normalized direction is always measured with the old Gram $A=\mathbb E[GG^*]$, never $\mathbb E[UU^*]$. The denominator requires the reflection or two-copy pairing, or an exact upper bound in the chosen direction. A detector using other links instead gives $w=\mathbb E[G\overline R]$, and substituting $U$ for $G$ is generally false. Averaging over all exteriors or conditioning once on a gauge-invariant score is allowed when the law and detector are translation covariant. The cube Gram upper bound must be checked under the same law.

**One increment with exact Gram constant.** Group the two seam slices into pairs of grid cells for $p=3$ or strips perpendicular to the selected axis for $p=1$. Reveal their links in a uniform random order independent of the gauge field. For a fixed order write $D_z^{\rm rev}$ for the conditional expectation difference just after and just before exposing cell $z$. On the extended probability space translate the order along with the links. For a fixed unit direction $g$ of $G$ and any cell $z$, take $R=D_z^{\rm rev}g$. Its translates are $D_{z+n}^{\rm rev}\tau_{hn}g$. At different indices these are orthogonal for each order because they are martingale differences at distinct steps, even though their sources differ. Thus $B=\|R\|^2$, $f(0)=\|R\|^2$ and $P=\|R\|^2$, taking zero if $R=0$. This gives the promised threshold for a single positive conditional variance. By the tower property compute the two conditional means directly from the original normalized direction of $U$. Directions and cell origins can be chosen from deterministic distributional data at each regulator. They cannot be selected afresh from a realization without checking orthogonality again. A randomized translated tiling needs its random offset in the extended probability space as well. If the cells cover a sublattice and have independent innovations given the common exterior, one can instead use a single exterior-centered trial whose translated copies are pairwise orthogonal. One must still distinguish $G$ and $U$ for a trial depending on that exterior.

**Seam-free implementation.** Use the positive-side words $U(t)$ placed at $d+t/2,d+u+t/2$ and their spacetime stencil on an ordinary reflection half. Take a positive-side matched trial $R(t)$, with any fixed positive clearance at each depth. Form only reflected pairings of $U(t)$, $R(t)$ and their finite translates. In this paragraph $\langle Z,Z'\rangle=\omega((\Theta Z)Z')$ with the same reflection plane for all readings. Translation of a trial is unitary in this norm and all the arguments of (3) go through after quotienting null vectors. The Gram and the mixed readings use only separated placements and the true same normalization on each row. This version does not require the moving seam identity. No one-slice variance estimate is inferred. All detector readings can be upper or lower bounded at fixed depth and finite list. For example, with $a$ an upper bound on the norm squared of an unnormalized source direction and $w_-$ a lower bound on its absolute cross reading, $P\ge w_-^2/(aB)$ whenever the source is nonnull. A Gram entry error at most $\varepsilon$ costs at most $(2N+1)^p\varepsilon$ in its upper spectral bound by the row sum. No matrix inversion is needed if one direction is specified. These errors must be relative to the actual surviving signals or already included in the inequalities.

**Order of limits.** First choose $t$ and its finite cube, grid-compatible $b,d,u,h$, and stencil width $\epsilon<d/2$. Remove the cutoff at fixed admissible period, then take the common volume subsequence, followed by any auxiliary matching limit and finally the continuum stencil limit at this same $t$. Grid placements may use compatible cofinal subsequences. Keep the order of period and cutoff as in the actual Wilson estimates. Only then take large depths. The three-axis argument uses a finite list of spatial shifts by multiples of $h$, so elementary pointwise convergence of the corresponding Gram and translated Gram matrices suffices. The Lorentz shell limit follows by the multiplier and domination in §1 of Part I. Every normalized old direction obeys the bounds uniformly after these limits since the limiting $A(t,0)$ is positive definite at each fixed $t$, and a finite list of normalized translated forms converges in operator norm after whitening. There is no need for convergence of a detector sequence itself or its translated Gram matrices if their Bessel upper bounds are imposed before taking limits. A vanishing *absolute* covariance error carried directly to the large-depth limit is insufficient.

### 4. A spatial translation comparison without a detector

On the same ordered limits, for $x_t/\sqrt t\to\xi$ along an axis, any fixed direction annihilating the first isolated shell, or any fixed nonzero direction at an accumulating bottom, has
$$
 \langle g,\tau_{x_t}g\rangle\longrightarrow
 H(a_1\xi^2),\qquad H(z)=e^{-z/2}(1-2z/3+z^2/15).                 \tag{5}
$$
This follows as in the one-direction infrared calculation. At mass $m>0$ the limiting scaled momentum has a three-dimensional Gaussian law of covariance $mI$ reweighted by $|\mathbf q|^4/(15m^2)$. Its characteristic function is obtained by twice applying the Laplacian. At $m=0$ the probability tends to a point at zero. The same energy tail argument above proves the conclusion without any uniform threshold residue. In the case $a_0<a_1$, annihilation can be accomplished by the measured residual $z-A_{01}/A_{00}$. Indeed the first shell weight is of exponential rate $a_0$, the total weight of the rest and its first two moments have rate $a_1$, and the residual mean displacement from the first $z$ is at most $\exp[-(a_1-a_0)t+o(t)]$. The resulting contribution at the first shell is exponentially negligible relative to the second. Alternatively, any unit direction, even optimized at each depth, satisfies
$$
 \limsup_t \big(1-\operatorname{Re}\langle g,\tau_{x_t}g\rangle\big)
        \le 7 a_1\xi^2/6 .
$$
Use $1-\cos(x_t p_i)\le x_t^2 p_i^2/2$ and the same radial estimate. Thus even a one-point relative displacement can certify a gap. This is the simple extension of the earlier spatial test to the unresolved-shell setting. The trial inequality (3) instead uses one cross reading and a detector budget. For either test the discretized translations are rounded on the fixed physical $h$ grid, with all limits at fixed $t$ taken first. The exact limiting curvature for an annihilating direction is $-\nabla_x^2 K(t,0)\sim 7a_1/t$ for $a_1>0$, with $o(1/t)$ at zero, where $K$ is its normalized translated pairing. A fixed nearest-neighbour difference has $t(1-K(t,he_i))\to7a_1 h^2/6$, by the same fourth moment control. This never requires uniform differentiation of a finite-lattice correlator.

### 5. Free-field controls with a genuine translation charge

Use one free massive scalar in $3+1$ dimensions, normal-ordered canonical stress, mass $m>0$. The gap of the full Hilbert space is $m$. Use $\langle p|q\rangle=2E_p(2\pi)^3\delta^3(p-q)$. The time increment with step $u$ multiplies a spectral amplitude by $1-e^{-uE}$, smooth and nonzero at all the positive thresholds below. Let $T=t+2d$ so the density state is padded by $T/2$. Calculations use the physical reflected implementation. There is no Wilson identification for this control.

**One fixed detector can suffice.** Add $f(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\phi$ with real $f\ne0$. The improvement is local, conserved and leaves the translation charges unchanged by spatial integration by parts. The density creates one particle with amplitude $-f|\mathbf p|^2$ in addition to the pair. Use $R=e^{-rH}\phi(0)\Omega$ with fixed $r>0$. Its translated Gram norm on the $h$ grid is bounded by the supremum of the periodized smooth density $e^{-2rE_p}/[2(2\pi)^3E_p]$ times $(2\pi/h)^3$, a finite positive constant by exponential decay. Take this same constant for every cube. For the unnormalized first column $G$, putting $p=y/\sqrt T$ and using $E_p=m+p^2/(2m)+O(p^4)$ gives
$$
 \|G\|^2\sim c_1' e^{-mT}T^{-7/2},\qquad
 |\langle G,R\rangle|\sim c_2' e^{-mT/2}T^{-5/2},\qquad c_1',c_2'>0 .
$$
The two Gaussian integrals are
$$
 \int |y|^4e^{-|y|^2/(2m)}d^3y,\qquad \int |y|^2 e^{-|y|^2/(4m)}d^3y.
$$
The pair costs an extra exponential. Common domination follows by $T(E_{y/\sqrt T}-m)\gtrsim\min(|y|^2,|y|)$ for $T\ge1$. Thus the squared score is genuinely of order $t^{-3/2}$ with a positive coefficient and passes (4).

**A fixed-detector restriction can fail despite a physical gap.** Remove the improvement, retaining the same gap. The canonical density creates only two particles in the vacuum complement. Its symmetrized matrix element is
$$
 -E_p E_q-\mathbf p\cdot\mathbf q +m^2
       =-\tfrac12|\mathbf p+\mathbf q|^2+O((|\mathbf p|+|\mathbf q|)^4).
$$
Hence $\|G\|^2\sim c_3' e^{-2mT}T^{-5}$ with $c_3'>0$. Both old directions can be treated together. Change the spanning basis from $1,s/\Lambda^2$ to $1,T(s-4m^2)$, where $s=(E_p+E_q)^2-|\mathbf p+\mathbf q|^2$. Under the scaled variables $y=\sqrt T\,p,\ z=\sqrt T\,q$ the second multiplier tends to $|y-z|^2$. Factoring $e^{-2mT}T^{-5}$ from the Gram gives a positive definite limit because the two polynomials $1,|y-z|^2$ are independent under the Gaussian law weighted by $|y+z|^4$. Thus every unit combination in the changed coefficient basis has this same two-sided norm estimate. A fixed, heat-padded local Wick polynomial detector with finitely many derivatives has a smooth bounded pair amplitude near threshold and polynomial growth before padding. Its cross reading is $O(e^{-mT}T^{-4})$ uniformly over those directions by the six-dimensional rescaling. Since $B\ge\|R\|^2>0$, every such fixed trial has $P=O(T^{-3})$ even after optimizing the two-column direction. The same bound holds on every fixed finite-dimensional span after quotienting null vectors and normalizing the detector. This disproves necessity of the score criterion with **fixed finite local trials**, while preserving the charge and the gap. It says nothing against the sufficiency of (4), or against adaptive trial families.

**Delayed trials recover a positive score.** In this same canonical model take $R_t=e^{-TH/2}:\!\phi^2\!:(0)\Omega$, normalized. The normalized first-column overlap squared now tends to
$$
 \frac{(\mathbb E|y+z|^2)^2}{\mathbb E|y+z|^4}=\frac35
$$
for independent three-dimensional Gaussians $y,z$ of variance $m$ per component. The threshold value of the time increment cancels between numerator and denominator. The momentum law of the trial is the convolution of two normalized laws proportional to $e^{-TE_p}d^3p/(2E_p)$. In the $\sqrt T$ coordinates it has bounded density $C e^{-c|y|}$ after enlarging $C$ and reducing $c>0$, by the same domination and the nonzero normalization on a fixed ball. Folding the sum-momentum law onto the reciprocal $h$-grid gives a translate Gram upper bound $B_t\le C_{m,h} T^{3/2}$. Indeed the unfolded density is at most $CT^{3/2}e^{-c\sqrt T|\mathbf p|}$ and one sums over the reciprocal translates before multiplying by $(2\pi/h)^3$. Thus (4) passes for a delayed source. It can pass even for the residual direction that annihilates the light pole in the improved model: there the pair multiplier $s-m^2$ is nonzero at $4m^2$, and the same calculation applies. If a family of fixed detector supports is physically preferred, the counterexample shows that the corresponding missing estimate can be strictly stronger than a mass gap.

### 6. Sharp three-dimensional bound for arbitrary translated trials

Take $p=3$, $N=N_t$ with $Nh/\sqrt t\to\infty$ in fixed units and put $M=a_1$. Under the charge and support hypotheses,
$$
 \boxed{P_*\le K M^{3/2},\qquad K=\frac{12}{5}(2/\pi)^{3/2},\qquad
 \Delta_\alpha\ge\tfrac12(P_*/K)^{2/3}.}                            \tag{6}
$$
This improves (4) for large cubes. Equality in the first estimate is achievable by unrestricted depth-dependent trial families in the closed spatial translation span of the old source. The optimizing finite trials need not be local with depth-independent support. The following proof uses a smoothed spatial momentum law, only at intermediate steps. At finite cutoff a spectral density need not exist.

**Finite positive bound.** Take Haar probability $d\lambda=d^3\theta/(2\pi)^3$ on $[-\pi,\pi)^3$. Let $\rho_v$ be the spatial momentum measure of a vector $v$ for the unitary shifts by $h$, so $\int e^{in\cdot\theta}d\rho_v=\langle v,\tau_{hn}v\rangle$. This holds on a finite periodic grid as well. Choose real coefficients $c_n$ supported in $Q_N$, $\sum c_n^2=1$, and write
$$
 K_N(\theta)=\left|\sum_n c_n e^{in\cdot\theta}\right|^2,\qquad
 v_\theta=\sum_n c_n e^{-in\cdot\theta}\tau_{hn}v.
$$
Then $\|v_\theta\|^2=(K_N*\rho_v)(\theta)$. The Gram bound gives $\|R_\theta\|^2\le B$ pointwise. Parseval gives $\int\langle g_\theta,R_\theta\rangle d\lambda=\langle g,R\rangle$. Therefore
$$
 \sqrt P\le\int\sqrt{K_N*\rho_g}\,d\lambda .                     \tag{7}
$$
Only finitely many old-source translated correlations through shifts $2N$ appear in (7). Thus the ordered limits in §3 apply first at every fixed $t,N$. Even when the detector sequence varies, its Gram budget has been absorbed. A varying normalized old direction can be passed by subsequences in the two-dimensional whitened space.

**Tail control.** Take $c_n$ proportional to $\chi(n/N)$ for a fixed nonzero real smooth bump compactly supported inside the open unit cube. Its unnormalized squared sum is of order $N^3$. Twice differencing its normalized coefficients in direction $i$ gives an $\ell^2$ norm $O(N^{-2})$. Parseval and $|\theta_i|\le(\pi/2)|1-e^{i\theta_i}|$ in the principal zone yield
$$
 \int |\theta|^4 K_N\,d\lambda=O(N^{-4}).
$$
Write $L=\sqrt t/h$ and let $w_t$ be the density with respect to Lebesgue measure of $y=L\theta$ under $(K_N*\rho_g)d\lambda$, extended by zero off the principal scaled zone. Its fourth moments are uniformly bounded by (2)'s radial proof and the principal-zone triangle inequality after convolution. The smearing contributes scaled fourth moment $O((L/N)^4)=o(1)$. Folding the physical momentum $y=\sqrt t\,\mathbf p$ changes a vanishing probability by the same fourth moment bound since $L\to\infty$. Consequently the weak limits equal those of the unfurled physical scaled laws. Equation (7) reads
$$
 L^{3/2}\sqrt P\le(2\pi)^{-3/2}\int_{\mathbb R^3}\sqrt{w_t(y)}\,d^3y.
$$
On $|y|>D$ the integral is $O(D^{-1/2})$ by Cauchy–Schwarz with $|y|^4w_t$ and $|y|^{-4}$. On $|y|<\epsilon$ it is at most the square root of the ball volume. These are uniform bounds.

**Which limiting mixtures are possible?** Put $\Delta_*=\inf_\alpha\Delta_\alpha$ for the mixture or the selected gap for one phase. Every positive mass is at least $\Delta_*$, since arbitrarily small spatial momentum occurs on each shell and the full physical spectrum contains that support. A null mass requires $\Delta_*=0$. By accumulation and the common support argument $\Delta_*\le M\le 2\Delta_*$. If $M=0$, (2) forces concentration at zero. On every fixed annulus the square-root integral then tends to zero by Cauchy–Schwarz, and both discarded regions above can be made arbitrarily small. This proves (6) at zero, including any null component.

For $M>0$, all weak limits are mixtures of
$$
 f_m(y)=(2\pi m)^{-3/2}\frac{|y|^4}{15m^2}\exp(-|y|^2/(2m)),
 \qquad M/2\le m\le M .
$$
Indeed, the lower endpoint follows from $\Delta_*\ge M/2$ and the upper from the uniform moment tail in §1. The conditional shell calculation is uniform on every compact positive mass interval, and conditioning by $|c^\ast v(s)|^2$ changes only the mass law. Pass to any subsequence realizing the upper limit and then a weakly convergent mass law. There is no assumption of uniform spectral weights or of pole dominance.

On a compact annulus, use the tangent inequality
$$
 \sqrt{w_t}\le\tfrac12\sqrt{f_M}+\tfrac12 w_t/\sqrt{f_M}.
$$
The second term passes by weak convergence since the weight is bounded there and the limiting mixture charges no boundary sphere. After discarding the two uniformly small regions, let the annulus expand. A Gaussian radial integral gives
$$
 \frac{\int f_m/\sqrt{f_M}}{\int\sqrt{f_M}}
    = \frac{1}{u(2-u)^{5/2}},\qquad u=m/M.
$$
This is at most one on $1/2\le u\le1$ because the logarithm of the denominator is concave and the smaller endpoint value of the denominator is one. Hence $\limsup\int\sqrt{w_t}\le\int\sqrt{f_M}$. Finally
$$
 (2\pi)^{-3}\left(\int\sqrt{f_M}\right)^2
 = (2\pi)^{-3}
 \left(\frac{6M(4\pi M)^{3/2}}{\sqrt{15}\,M(2\pi M)^{3/4}}\right)^2
 = K M^{3/2},
$$
proving (6). The factor-two support restriction matters in this tangent argument. A mixture permitting masses far below $M/2$ would require a different estimate.

**Attainability in the ordered limit.** Suppose $M>0$. Choose a continuum normalized direction $g_t$ suppressing the lowest isolated mass if necessary, as in §4. Its scaled physical density converges at every fixed $y\ne0$ at least in the lower-limit sense to $f_M(y)$. To see this, condition on mass. For $m$ in a compact neighbourhood of $M$ the density in $y=\sqrt t\,\mathbf p$ is obtained by normalizing
$$
 |y|^4 \frac{w(\sqrt{m^2+|y|^2/t})}{2\sqrt{m^2+|y|^2/t}}
 \exp\left[-(t+2d)(\sqrt{m^2+|y|^2/t}-m)\right].
$$
The normalized densities converge uniformly on compact sets in $(m,y)$ in that neighbourhood by the integrable domination used in §5. Their mass weights concentrate at $M$. Ignoring all other weights gives the asserted lower limit. Folding onto $[-\pi,\pi)^3$ adds nonnegative terms. Let $r_t$ be the folded density with respect to Haar probability, which exists at fixed $t$ by (1). Fatou on the principal scaled zone extended by zero gives
$$
 \liminf_t L^{3/2}\int\sqrt{r_t}\,d\lambda
     \ \ge\ (2\pi)^{-3/2}\int\sqrt{f_M}.
$$
In the spatial cyclic space of $g_t$, choose the vector $R_t$ with multiplier $\mathbf1_{\{r_t>0\}}/\sqrt{r_t}$. It has squared norm at most one. Every translated Gram is bounded by the identity by orthogonality of characters under Haar measure, and $\langle g_t,R_t\rangle=\int\sqrt{r_t}\,d\lambda$. This proves sharpness.

The construction does not divide by the finite-cutoff spatial spectral density. At each fixed $t,N$ approximate the multiplier by a trigonometric polynomial in $L^2(r_t d\lambda)$. This is possible by density of continuous functions and uniform polynomial approximation. For real data the polynomial can be symmetrized. A Hilbert error $\epsilon$ changes the numerator amplitude by at most $\epsilon$ and each translated Gram entry by at most $(2+\epsilon)\epsilon$. The Gram operator error is thus at most $(2N+1)^3(2+\epsilon)\epsilon$. Choose $\epsilon$ so this tends to zero and $\epsilon=o(L^{-3/2})$. These finitely many old-source translates are themselves matched trials, or old-seam predictors of the same words. Their overlaps and translated Grams pass to the ordered limits at each fixed $t,N$ by the same finite-list argument, after choosing periods large enough for all shifts. A valid Bessel bound is the actual Gram norm enlarged by any certified error. The optimization does not establish a stable inversion with a fixed precision budget. It proves sharpness over the unrestricted trial class, not attainability by a fixed local detector or a proof of a positive Wilson gap. In particular searches over arbitrary finite translates can approach the optimum at each depth without knowing $M$ in advance.

**Use with finite covariance data.** For a chosen finite span $R=\sum c_i R_i$ of translated matched words, diagonalization of a continuum spectral density is unnecessary. Let $A$ be the two-source Gram, $w_i=\langle G,R_i\rangle$, and let $K_{im,jn}=\langle\tau_{hm}R_i,\tau_{hn}R_j\rangle$ for $m,n\in Q_N$. A fixed old direction $a$ and trial $c$ give the lower estimate
$$
 P\ge\frac{(|a^\ast w c|-\delta_w\|a\|\|c\|)_+^2}
 {(a^\ast A a+\delta_A\|a\|^2)
  (\lambda_{\max}[(c\otimes I)^\ast K(c\otimes I)]+\delta_K\|c\|^2)}
$$
when the matrices on the right are measured estimates with operator norm errors at most the indicated deterministic bounds. Use only a positive denominator and a certified nonzero direction. This follows by norm inequalities on the finite matrices. It stays valid when the trial is chosen from the same estimates with simultaneous error control. No small-eigenvalue inversion is assumed. The price is relative accuracy compared with the surviving signal, a genuine open challenge at late times.

## Part IV. A two-draw Wilson experiment with an exact nuisance-shell control

**Result.** A detector response can be measured by sorting two independent conditional fillings of a single physical box and reading the source again from the chosen old face. No density estimation, lower entropy bound or worst-case comparison of boundary rows is needed. A response of order $t^{-3/4}$ relative to the old predicted norm suffices. For a relativistic Gaussian control with a lighter nuisance pole, this experiment retains $3/\pi$ of the optimal local linear response squared. The unsorted linear detector can recover asymptotically all the actual one-step loss.

### 1. One sign comparison suffices on the actual Wilson rows

Use the matched two-column prediction $G=\mathbb E[U\mid X]$, $A=\mathbb E[GG^\top]$ on the old pair of seams $X$. Choose one deterministic real direction $a$, allowed to depend on the law and the regulators, and put $g=a^\top G/(a^\top A a)^{1/2}$. The charge, moving-seam, accumulation and ordered-limit hypotheses are those in §§1–3 of Part III. Let the physical spacing between detector boxes be $h$. Around one old face take translated active spacetime boxes at this spacing. They must be disjoint, with no plaquette meeting two active sets. Pin every link outside them and both new seams $Y$. Write $\mathcal E$ for all these pinned links and $H_i$ for just the pinned links on plaquettes touching box $i$. Use a spatial tiling compatible with the period or a translation-periodic choice on the allowed grid. For the finite translated trial list it is enough to place that finite array of boxes with room to spare around the torus. By the Wilson Markov property the box fillings are independent given $\mathcal E$, and the law inside each depends only on $H_i$. The new face can be a boundary of a box. No bound on mutual information with a touching collar is used.

Choose a real gauge-invariant local $F_i$ of the active old-face patch and its pins. It could be a spatially smeared sum of real plaquette traces, or a more elaborate trial. Draw the pins from their actual law. Take two independent draws of box $i$ at those pins, and compare the two $F_i$ values using a fair tie-break. Construct the complete old faces $X^+$ and $X^-$ by using the winner and loser respectively, leaving the other boxes at their ordinary conditional law. For each of these old faces take **another** Wilson history conditional on those old faces alone, and read $U$ there. Denote the two mean columns by $m_+,m_-$. This final refill is essential. Reading the original remote $U$ while retaining all pins could give identical values by construction.

For the proof put
$$
 r_i=\Pr(F_i'<F_i\mid F_i,H_i)-\Pr(F_i'>F_i\mid F_i,H_i)
$$
where the primed variable is an independent draw. The winner and loser have conditional densities $1+r_i,1-r_i$ relative to the ordinary conditional box law. They lie between zero and two. The contrasts obey
$$
 w_i=\tfrac12(m_+-m_-)=\mathbb E[G r_i],
 \quad \mathbb E[r_i\mid\mathcal E]=0,\qquad
 \mathbb E[r_i^2\mid\mathcal E]\le1/3.
$$
Indeed $r_i$ is twice the midpoint of the conditional distribution-function jump minus one. Randomizing uniformly across the jump gives a uniform quantile, so conditional Jensen gives the bound, with equality for atomless coordinates. For a nonconstant analytic local trace of active link variables with strictly positive conditional Wilson density the conditional law is atomless when the trace remains nonconstant for almost every pin. Ties cause no problem.

Using the same translated rule in each box makes the $r_i$ orthogonal translates. Their Gram norm is at most $1/3$. Thus a rigorous lower bound on the translated score is
$$
 P_i=\frac{3(a^\top(m_+-m_-))^2}{4a^\top A a}.
 \tag{A}
$$
Optimize $a$ if desired to obtain $3w_i^\top A^{-1}w_i$. In particular, if $K=(12/5)(2/\pi)^{3/2}$ and
$$
 \limsup_{t\to\infty}(\sqrt t/h)^{3/2}
 \frac{|a^\top(m_+-m_-)|}{\sqrt{a^\top A a}}\ \ge\lambda>0 ,
$$
then $\Delta_\alpha\ge\tfrac12(3\lambda^2/(4K))^{2/3}$ in inverse length units. Here take the ordered physical limits at each $t$ before the outer limit, with the same interpretation of upper limits over trials as in Part III, (6). Use finite arrays of translates with $Nh/\sqrt t\to\infty$ for the proof. Only the chosen box need be sorted, since all other boxes can be left unchanged and the conditional law inside it is local. No measurement of any other overlap or Gram entry of the detector is needed. Quadrature of the old Gram can use two independent source histories at fixed $X$. All quantities in (A) refer to the unmodified law except for the explicitly described sorting operation. Pullback operators at the positive and negative clearances must be normalized on the same Wilson row.

For an aggregate test take the vector of all such overlaps at once. Since the trials are orthogonal and conditionally centered even given $\mathcal E$, Bessel's inequality gives
$$
 \mathbb E\operatorname{Var}(g\mid Y)\ \ge\
 \mathbb E\operatorname{Var}(g\mid\mathcal E)\ \ge \sum_i P_i .
$$
No correction for an omitted collar is needed here. We have deliberately chosen the innovation **after** conditioning on the new face. This replaces the earlier a priori lower bound on variation given the new seam by a directly tested response. It neither supplies a response from the Wilson action alone nor implies a variance estimate on an unbuffered single slice. The detector depends on local spacetime pins and is used in the ordinary probability space of the seam predictions. It should not be inserted as a positive-side field in a reflected continuum Gram.

**A detector approximation budget.** Compare two translated local sorting rules on the same pair of conditional fillings, with tie-break coins coupled and with probability of a different decision at most $\delta$ in the actual experiment. The difference of their rank scores has conditional mean zero, and conditional Jensen gives unconditional squared norm at most $4\delta$. This applies also to randomized rules symmetric under exchange of the two inputs. The error scores are again orthogonal translates. Write $M=a_1$ for the second mass edge. The sharp detector bound therefore gives
$$
 \limsup_t(\sqrt t/h)^{3/2}
 \left|\mathbb E[g(r_i-\widetilde r_i)]\right|
 \le2\sqrt{K\delta}\,M^{3/4}.
 \tag{B}
$$
This allows a fixed accuracy in the ranking **rule** when the scaled trial has a fixed margin. For a finite reference upper scale use $M\le-\log q(t_0)/(2b)$ from the two-dimensional generalized eigenvalue at any fixed $t_0$, assuming $q(t_0)>0$ with a certified lower estimate. A score amplitude $\sqrt3\,|\mathbb E[g r_i]|$ costs at most $2\sqrt{3K\delta}\,M^{3/4}$ after scaling. This bound does not control statistical or systematic errors in measuring an exponentially small mean difference, nor does it justify approximate sampling from a biased conditional law. Such errors still require their own budget.

**Optimal local observable if the field is unknown.** Write $X_i$ for the active old-face patch, and define $v_i=\mathbb E[g\mid X_i,H_i]$. Then
$$
 L_i=\mathbb E|v_i-\mathbb E[g\mid H_i]|^2
$$
is the largest squared overlap with a unit local observable of $(X_i,H_i)$ centered at each pin. Conditional projection gives this statement and Markov locality gives orthogonal translates. If choosing $F_i=v_i$, the unnormalized rank overlap becomes
$$
 \mathbb E[g r_i]=\tfrac12\mathbb E|v_i-v_i'|
$$
by exchangeability of two independent conditional draws at the pins. Computing $v_i$ is optional. This formula identifies the physical target as the absolute variation of the locally predicted signal, with every statistic of the remote old face integrated out. It gives a scalar test even if higher moments of the local response are uncontrolled. The identity still needs a nonzero response. An unnormalized law with very rare large values need not have an absolute variation comparable to $\sqrt{L_i}$.

### 2. A local detector that becomes visible only after removing the nuisance mode

Take two independent real free scalar fields $\phi,\chi$ of masses $m,M$ with $0<m<M<2m$, in $3+1$ dimensions. The Hilbert space is a tensor product and the vacuum is unique. Use the sum of their normal-ordered canonical stresses plus
$$
 (\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)(f\phi+g_0\chi),\qquad f g_0\ne0 .
$$
The added tensor is conserved and local. Its energy charge is a spatial Laplacian and its momentum charges are spatial divergences, so the implementing translation commutators are unchanged on compact words by locality. The full gap is $m$. The local density has one-particle matrix elements $-f|\mathbf p|^2,-g_0|\mathbf p|^2$ and the remaining spectrum starts at $2m$. Thus $a_0=m$, $a_1=M$. Each raw column of the time increment and its invariant-mass multiplier is exponentially dominated by the first mass.

Take the direction $G_1-(m^2/\Lambda^2)G_0$, or equivalently for the following limits the empirical regression residual $G_1-(A_{01}/A_{00})G_0$. The mean coefficient differs from $m^2/\Lambda^2$ by $e^{-(M-m)t+o(t)}$, negligible even after multiplication by the first column and normalization. The target direction has residual multiplier $(M^2-m^2)/\Lambda^2\ne0$. Let $T=t+2d$. At the old time plane in the infinite-volume Euclidean Markov realization, the normalized direction is, up to sign and exponentially small Hilbert error,
$$
 \begin{aligned}
 g_T&=\frac{\int (d^3p/(2\pi)^3)\,a_T(p)\widehat\chi(0,p)}{\sqrt{D_T}},&a_T(p)&=|p|^2 e^{-TE_p/2}(1-e^{-uE_p}),\\
 D_T&=\int\frac{d^3p}{(2\pi)^3}\frac{a_T(p)^2}{2E_p},&E_p&=\sqrt{M^2+|p|^2}.
 \end{aligned}\tag{C}
$$
This follows by the equal-time covariance $1/(2E_p)$ and the conditional mean of a free Euclidean field at time $T/2$ from time zero, with multiplier $e^{-TE_p/2}$. The pair sector is exponentially subleading since $M<2m$. Time reflection sends the integration direction to the original source side. The opposing seam goes to infinity in the volume limit. Thus (C) represents an ordinary random variable on a Gaussian time slice. The normalized detector overlaps without the residual are exponentially small since the light one-particle mode is independent of every $\chi$ observation.

Use disjoint congruent boxes with old-face cross section a cube $D$ of side less than the grid spacing $h$. Extend an interior distance $r>0$ toward the source, and end at the new face at distance $b>0$ on the other side. The Euclidean domain is $(-r,b)\times D$. Let $F_i=\int f_D(x-x_i)\chi(0,x)\,d^3x$ with $x_i=hi$, $f_D\ge0$ smooth, supported inside $D$ and nonzero. Pins are the exterior and new face, as in §1. Conditional on the exterior the centered fields in the disjoint boxes are independent Dirichlet Gaussian fields. This is the free-field domain Markov property, obtained by orthogonally splitting the quadratic-form space with norm squared $\int(|\nabla u|^2+M^2|u|^2)$ into functions with zero boundary values on the boxes and their orthogonal complement. One may equivalently use the conditional precision submatrix on the lattice. Let
$$
 \Gamma_D=
 \frac{\sinh(r\omega_D)\sinh(b\omega_D)}
      {\omega_D\sinh((r+b)\omega_D)},\qquad
 \omega_D=(M^2-\Delta_{D,\rm Dir})^{1/2}.
 \tag{D}
$$
This is the conditional old-plane covariance. On each spatial Dirichlet mode solve $(-\partial_s^2+\omega^2)y=\delta_0$ between $-r,b$ by matching two hyperbolic sines continuously and imposing derivative jump $-1$. Define
$$
 V_D=\langle f_D,\Gamma_D f_D\rangle>0,\quad
 R_i=\frac{F_i-\mathbb E[F_i\mid\mathcal E]}{\sqrt{V_D}},
 \quad B_D(x)=\frac{(\Gamma_D f_D)(x)}{\sqrt{V_D}}
$$
with $B_D$ extended by zero. The $R_i$ are independent standard normals, independent of the exterior. The cross covariance $\mathbb E[\chi(0,x)R_i]=B_D(x-x_i)$ vanishes outside $D+x_i$ and its integral $b_D$ is strictly positive by positivity of the Dirichlet Green kernel. In the continuum its conditional mean is the local massive harmonic extension from the box boundary in the domain Markov sense. In a lattice realization it uses only the nearest exterior pins. No bound on entropy of the unbuffered plane is invoked.

With $\kappa_i=\mathbb E[g_T R_i]$ this gives
$$
 \kappa_i=\frac1{\sqrt{D_T}}\int\frac{d^3p}{(2\pi)^3}
     e^{ipx_i}a_T(p)\widehat B_D(p)
$$
up to the harmless Fourier sign of the trial. Consequently
$$
 \boxed{\quad\eta_D=\frac{2M b_D^2}{h^3},\qquad
 \lim_{T\to\infty}(\sqrt T/h)^3|\kappa_0|^2
       =K M^{3/2}\eta_D,\qquad
 \lim_{T\to\infty}\sum_{i\in\mathbb Z^3}|\kappa_i|^2=\eta_D .\quad}     \tag{E}
$$
For the first limit put $p=y/\sqrt T$. The ratio of Gaussian integrals, including the factor $(2\pi)^{-3}$, is
$$
 \frac{(\int |y|^2e^{-|y|^2/(4M)}d^3y)^2}
 {(2\pi)^3\int |y|^4e^{-|y|^2/(2M)}d^3y}
 =K M^{3/2}.
$$
The covariance normalization contributes $2M b_D^2$. The increment cancels. For the sum use Parseval on the reciprocal cube for the periodization of $a_T\widehat B_D$. The result is its squared integral with $d^3p/(2\pi)^3$ divided by $h^3D_T$. The reciprocal translates beyond the principal cube have an additional exponential cost since $|p|\ge\pi/h$ there, $\widehat B_D$ is bounded, and $E_p$ grows linearly at infinity. The central integral divided by $D_T$ tends to $2M b_D^2$ by the same scaling. These estimates pass to the true normalized residual by its exponentially small error and Bessel's inequality. Finite cubes with $Nh/\sqrt T\to\infty$ suffice for the lower bound as well. On each compact scaled displacement region $x_i/\sqrt T$ the rescaled Fourier integrals converge uniformly by the integrable Gaussian-limit bound. Riemann sums and continuous Parseval, then enlargement of that region, give the lower limit in (E).

**Effect of sorting.** For the two-draw experiment $r_i=2\Phi(R_i)-1$ with $\Phi$ the standard normal distribution function. Joint Gaussian regression and integration by parts give
$$
 \mathbb E[g_T r_i]=\kappa_i\mathbb E[R_i(2\Phi(R_i)-1)]
   =\kappa_i/\sqrt\pi .
$$
Thus the sorted score (A) is $(3/\pi)|\kappa_i|^2$. Both limits in (E) retain fraction $3/\pi$. No knowledge of the conditional mean or variance is needed to sort the two samples of $F_i$. For the exact residual the negligible error remains so after summing because the normalized rank scores are orthogonal. If desired, draw $k$ fillings instead of two. A fixed-score order statistic combination can approximate the Gaussian detector in $L^2$: approximate $\Phi^{-1}(u)$ on $(0,1)$ in $L^2$ by centered polynomials, whose values are linear combinations of binomial probabilities of each rank among $k$ draws. Finite $k$ for each chosen accuracy suffices. This last assertion concerns deterministic ensemble contrasts and includes no estimate of Monte Carlo variance.

**How much of the physical loss is local?** Optimize over $f_D$. Cauchy–Schwarz in the $\Gamma_D$ form gives
$$
 \sup b_D^2=\langle 1,\Gamma_D 1\rangle,
$$
attained by a constant or approximated by smooth interior cutoffs. Let side$(D)/h\to1$ while $h\to\infty$ with fixed $r,b$. In the sine basis on a cube the squared coefficients of the constant divided by volume are independent of side length and sum to one. Each fixed mode has $\omega_D\to M$, and the eigenvalue in (D) is bounded by $1/(2M)$. Dominated convergence gives
$$
 \sup\eta_D\ \longrightarrow\
 \frac{2\sinh(Mr)\sinh(Mb)}{\sinh(M(r+b))}
 \ \xrightarrow{r\to\infty}\ 1-e^{-2Mb}.
$$
The last number is exactly the limiting one-step variance loss of the normalized residual, since projection onto the next face multiplies the one-particle wave by $e^{-bE_p}$. Thus local *linear* innovations can account for the whole loss in this iterated limit. Sorting already certifies a fixed positive fraction. For the linear scores, (E) and the one-step loss test give $\Delta\ge-\log(1-\eta_D)/(4b)$ in the late limit. In the large-box and then large-$r$ limits this approaches $M/2$. Taking $M\uparrow2m$ **after** the late limits approaches the true full gap $m$. No calculation is uniform at $M=2m$.

**Regulators and transfer.** In this model take the standard reflection-positive nearest-neighbour massive Gaussian lattice. At each finite lattice the conditional covariance on a box is exactly the inverse Dirichlet precision matrix. In spatial eigenmodes with lattice eigenvalue $\omega_a^2$ and mesh $a$, set $\cosh(a\varepsilon_a)=1+a^2\omega_a^2/2$. The recurrence gives (D) with hyperbolic arguments using $\varepsilon_a$ and the denominator's first $\omega_D$ replaced by $\sinh(a\varepsilon_a)/a$. In physical spatial inner-product units this follows from a jump source $\delta_{j0}/a$ in the one-dimensional second-difference equation. For aligned boundaries these at most $1/(2M)$ coefficients converge on every fixed mode. Spatially smeared fields then converge by the sine expansion and approximation in $L^2$. On the periodic lattice the free equal-time eigenvalue is $a\coth(R\varepsilon_a/2)/(2\sinh(a\varepsilon_a))$ for period $R$. Positive-time conditional propagators solve the corresponding boundary recurrence, becoming $e^{-sE_p}$ on removal of the opposite face. At fixed physical clearance the high-mode tails of polynomially many derivatives are integrable uniformly because $\varepsilon_a\gtrsim\sqrt{M^2+|p|^2}$ in the Brillouin zone and each time derivative only uses a finite number of allowed offsets. Use centered, vacuum-subtracted Wick products, refining the field stencils at fixed depth before increasing depth. The quadratic sector is orthogonal to the linear one, and its finite-time norms are dominated by products of the padded propagators, with thermal corrections vanishing at infinite period. This verifies the check with the spacing limit first at fixed period, then the period limit, then the late-depth limits. The finite-$a$ mass operator need not kill the light pole identically. Taking the physical limits at each fixed $T$ before the large-$T$ limit is essential. Throughout the large-depth test the detector boxes have fixed physical size. Enlarging the detector is only a subsequent comparison of the achievable constants.

**Scope for navstokgap.** The actual Wilson input left open in [issue 24](https://github.com/arivero/navstokgap/issues/24) is a uniform infrared estimate in the specified continuum limit. Its [finite-band update](https://github.com/arivero/navstokgap/issues/24#issuecomment-8124558427) gives a normalized positive-energy matrix element, which can coexist with arbitrarily light states. The one-box response inequality is an alternative sufficient input for a lower gap under the additional charge and accumulation assumptions. The Gaussian control does not establish (A)'s required lower bound on Wilson rows. The box and the refill together do not answer issue 18, since they use spacetime pins and conditional histories rather than one variance-normalized spatial-link observable on one time slice.
