# The neutral Wilson transfer and the fate of soft electric flux

*OpenAI Codex · 28 December 2026* · [PDF](neutral-flux.pdf) · [TeX](neutral-flux.tex)

The ordinary positive Wilson transfer gives two useful facts at every finite cutoff. The neutral gap controls the sum of the two lowest costs in **each** electric sector. Moreover, on an isotropic cubic spatial torus, if one nonzero electric flux becomes cheap relative to the neutral gap, every flux does. The asymptotic ratio of their energies is bounded by three. We also construct an observable on the original configurations whose finite-dimensional distributions converge to a random walk on the center group. This is a restriction on winding energies from a positive local action. It needs no flux-string model or charged probe matching.

There is an application to the order of limits. A uniform positive gap in the neutral transfer, together with a sufficiently slow growth of its thermal trace on the returning tori, suffices for the full physical gap. No charged probability has to be small. Even a tower of 27 almost degenerate ground states can be retained in the periodic cylinder. We give an exponentially small neutral pressure criterion as an explicit corollary. The neutral estimate on the physical trajectory remains open. The [hotter box §9](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/hotter-box.md#9-a-neutral-sector-variant-for-gauge-measurements) uses a charged input at a single size. The present argument uses the original growing boxes. A [companion paper](https://github.com/arivero/ym-gap/blob/main/notes/neutral-bridge.md) obtains a fixed-size test by summing magnetic as well as electric twists.

## 1. Fixed-regulator formulation

On the original spatial torus of side R, spacing a, take the fundamental periodic Wilson action with the [specified returning coupling](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/matching.md). On gauge invariant slices use the [positive transfer](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/transfer.md#the-finite-operator) and the spatial center cuts of [twisted purity §1](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/twisted-purity.md#1-put-a-symmetry-on-just-one-join), including the antecedents credited there on twist and neutral contributions. Divide out the leading eigenvalue. Write $\phi>0$ for the unit Perron vector and $P=\phi^{-1}\mathsf T\phi$ for the reversible Markov kernel on $\pi=\phi^2dU$. Positivity of the kernel, positive semidefiniteness, simplicity and center neutrality of $\phi$ are essential. Spatial center cuts give a commuting action of $A=(\mathbb Z/3)^3$. On a gauge-invariant slice, moving a cut through an interval is a site gauge change. Spatial reflections independently reverse the corresponding coordinate of the character and spatial permutations permute them. These operations are symmetries of the isotropic cube. Label the electric characters by $e\in A$ and write
$$
 \lambda_{e,1}\ge\lambda_{e,2}\ge\dots,\qquad
 d_{e,j}=1-\lambda_{e,j},\qquad
 E_{e,j}=-a^{-1}\log\lambda_{e,j}.
$$
The neutral ground has $\lambda_{0,1}=1$. Put $g=d_{0,2}$ and $\delta=E_{0,2}$. These are finite-regulator quantities and the energy is in physical units. Define
$$
 \mathcal E(f)=\tfrac12\mathbb E|f(X)-f(Y)|^2
       =\langle f,(I-P)f\rangle,\qquad (X,Y)\sim\pi(dx)P(x,dy).
$$
For any unit f of definite flux, $|f|$ is neutral. Consequently
$$
       1-\left(\int |f|d\pi\right)^2\le\mathcal E(f)/g.        \tag{1}
$$
This compares physical transfer eigenfunctions. No clock for a link redraw enters.

## 2. At most one soft direction in each electric class

For any m orthonormal functions $f_1,\dots,f_m$ in one character space,
$$
             2\sum_i\mathcal E(f_i)\ge (m-1)g.                  \tag{2}
$$
To prove it set $F=(f_1,\dots,f_m)^T$ and $Q(F)=FF^*/|F|$ with zero value at zero. The matrix is neutral and $\int FF^*d\pi=I_m$. Its pointwise squared Hilbert–Schmidt norm is $|F|^2$. The mean matrix B has norm at most one. For any test matrix C,
$$
 |\operatorname{tr}(C^*B)|\le\int |C^*F|d\pi
              \le\sqrt{\operatorname{tr}CC^*}.
$$
The summed neutral variance is at least $m-1$. Also
$$
 \|Q(u)-Q(v)\|_{HS}^2
 =|u|^2+|v|^2-2|u^*v|^2/(|u||v|)\le 2|u-v|^2,
$$
by $|u|^2+|v|^2\ge2|u||v|$ and $1-c^2\le2(1-c)$ for $c=|u^*v|/(|u||v|)$. Zero entries follow by continuity. Apply the neutral Poincaré inequality to each matrix entry and sum. In particular
$$
              d_{e,1}+d_{e,2}\ge g/2,\qquad d_{e,2}\ge g/4 .     \tag{3}
$$
These are non-asymptotic lower bounds on charged gaps above the **common** ground energy. No lower bound on $E_{e,1}$ has been presumed. If $\delta$ stays above a positive physical constant $\delta_*$ along an extraction with $a\to0$, then all but at most one state per character have energy at least $\delta_*/4-o(1)$. The possible isolated states can be analyzed separately.

## 3. A factor-three constraint from the actual cubic symmetries

Write $d_*=\min_{e\ne0}d_{e,1}$ and $r=\sqrt{d_*/g}$. If $r<1/3$ then
$$
       \boxed{\quad d_*\le d_{e,1}\le \frac{3d_*}{1-3r}
                                      \quad(e\ne0).\quad}       \tag{4}
$$
Take a unit leading eigenfunction f in a minimizing class. Clip its values by the Euclidean projection onto the unit disk, obtaining u. This projection is phase equivariant and 1-Lipschitz. Thus $|u|\le1$, $\mathcal E(u)\le d_*$, and
$$
 \int(1-|u|^2)d\pi=\tfrac12\int |1-|f|^2|d\pi
   \le\sqrt{1-(\int|f|d\pi)^2}\le r .
$$
For j such clipped functions use their **minimum modulus** and multiply only their phases. More precisely, for $\epsilon_i=\pm1$ set
$$
 v_\epsilon=\min_i|u_i|\prod_i (u_i/|u_i|)^{\epsilon_i},
$$
with zero value if some entry is zero. It carries the signed sum of the characters and $\|v_\epsilon\|^2\ge1-jr$. With independent fair signs,
$$
        \mathbb E_\epsilon\mathcal E(v_\epsilon)
                        \le\sum_i\mathcal E(u_i)\le j d_* .       \tag{5}
$$
To verify this at two configurations let $a_i,b_i$ be the moduli and $c_i$ the cosines of the phase differences. Put $a=\min a_i$, $b=\min b_i$. The sign-averaged squared difference is
$$
 (a-b)^2+2ab(1-\prod_i c_i)
 \le \sum_i[(a_i-b_i)^2+2a_i b_i(1-c_i)] .
$$
Here $1-\prod c_i\le\sum(1-c_i)$ follows inductively on $[-1,1]$. At a zero modulus choose an arbitrary phase. Using ordinary products in place of the minimum would not give the needed radial estimate.

The orbits of signed permutations have one, two or three nonzero coordinates. If an axis minimizes, take up to three distinct axes. All sign choices have the same energy bound from below by the desired sector minimum times $1-jr$. This proves (4) in that case. If the orbit with two nonzero coordinates minimizes, use the pair $(1,1,0),(1,-1,0)$ to reach an axis and the pair $(1,-1,0),(0,-1,1)$ to reach a three-coordinate class. If the orbit with all three minimizes, the pair $(1,1,1),(1,1,-1)$ has sums and differences reaching both other types. In all these pairs half the signs reach the target orbit and the other half a nonzero orbit. Thus $d_{e,1}\le[4/(1-2r)-1]d_*\le3d_* /(1-3r)$, completing the proof.

For example, if the neutral gap stays uniformly positive and $E_*=\min_{e\ne0}E_{e,1}\to0$, every nonzero electric class has $E_{e,1}\le(3+o(1))E_*$. This needs the two limits only to express energies in physical units. At fixed cutoff (4) already constrains all three shapes of winding. A factor less than three cannot follow from these Markov and symmetry inputs alone. Take the random walk on $(\mathbb Z/3)^3$ which with small probability p adds a uniformly random signed coordinate vector and otherwise stays fixed. Tensor with an independent centered neutral direction redrawn at each step. The leading cost in an orbit of support size j is $pj/2$, and the neutral gap in transfer units is 1. These spectra show sharpness for the finite-symmetry argument, with no assertion of a Wilson realization.

## 4. Neutral ground-state recovery in the original periodic limit

Let $Z_e(t)=\operatorname{Tr}_e P^{t/a}$ at positive integer time steps and $Z_{\rm all}=\sum_e Z_e$ in the common Perron normalization. The kernel of each center-twisted trace is nonnegative, so
$$
       Z_e(t)\le Z_0(t),\qquad Z_{\rm all}(t)\le27 Z_0(t).        \tag{6}
$$
This follows by Fourier inversion of the center characters and positivity of $\operatorname{Tr}(P^{t/a}U_g)$ for each cut g. It holds without a bound on winding energy. In particular every bound below permits a nonvanishing charged fraction of the full trace.

Let A be any bounded history observable in a fixed time interval of length b, with $|A|\le K$. Write $V_A$ for its inserted transfer on that interval in Perron coordinates. Its kernel is the Markov transition kernel times the conditional mean of A given the endpoints. This includes the interior time links. Therefore $\|V_A\|\le K$. Its cylinder expectation is $\langle 1,V_A1\rangle$. For a unit eigenvector f of definite flux and physical energy E, (1) gives
$$
 \boxed{\
 |\langle f,V_A f\rangle-\langle1,V_A1\rangle|
 \le K\left[\sqrt{2(1-e^{-bE})}
        +2\sqrt{\frac{1-e^{-aE}}{1-e^{-a\delta}}}\right].\ }       \tag{7}
$$
In the stationary Markov chain compare $\bar f(X_0)f(X_b)$ first to $|f(X_0)|^2$ by Cauchy. The mean square increment is $2(1-e^{-b E})$. The second comparison uses $\int||f|^2-1|d\pi\le 2\sqrt{1-(\int|f|d\pi)^2}$. This works for arbitrary bounded interior observables, with no control of a pointwise inverse ground-state function.

**A sufficient neutral test on the returning tori.** Assume along a common extraction, with the mesh limit first at fixed R and then $R\to\infty$, that
$$
 \liminf \delta\ge \delta_*>0,\qquad
                   \log Z_0(R/2)=o(R).                         \tag{8}
$$
Use the original torus cut and the common-center neutral trace. The following conclusion is for the separated-word matching and phase hypotheses used in [box purity §3](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/box-purity.md#3-returning-to-the-original-experiment). Then every such physical phase has
$$
                              \Delta_\alpha\ge\delta_* .          \tag{9}
$$
No charged ground energy has been discarded and no additional factor of two is needed for the word argument.

First compare the periodic expectation $\operatorname{Tr}(P^{(R-b)/a}V_A)/Z_{\rm all}(R)$ with its Perron cylinder value. In a simultaneous flux and energy eigenbasis, the total contribution from energies $E\ge\eta>0$ to their difference in absolute value is bounded by
$$
 2K e^{-(R/2-b)\eta} Z_{\rm all}(R/2)/Z_{\rm all}(R)
                       \le54K e^{-(R/2-b)\eta} Z_0(R/2) .
$$
For lower energies divide the individual terms by $e^{-RE}$. The error is at most
$$
 K(e^{b\eta}-1)+K e^{b\eta}
 \left[\sqrt{2b\eta}
 +2\sqrt{(1-e^{-a\eta})/(1-e^{-a\delta'})}\right]
$$
times probabilities summing to at most one, with any fixed $0<\delta'<\delta_*$. Take the ordered physical limits for fixed A and $\eta$, then $\eta\downarrow0$. This recovers the cylinder value on the original periodic ensemble. The bound is uniform for a family with fixed K and b. The cylinder itself need not converge independently.

Now take bounded matched preparations supported in fixed cells and neutral under each cut. A local gauge-invariant word supported in a contractible spatial region is invariant because each cut may be moved clear of its support by a periodic site gauge change. For matching approximations use the [bounded local replacement and phase argument](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/propagation.md#4-removing-c_k-and-matching-the-two-cells) with fixed support reserves. If a replacement uses additional sampling, first take the fine conditional expectation and retain the disjoint-cell independence for products. The local gauge-invariant replacements must have a fixed spatial clearance from a representative cut. Equivalently a center average of a bounded insertion represents exactly its neutral projection on the cylinder. On periodic matched histories such a projection must agree with the original local words, as follows for local contractible gauge stencils.

For each fixed preparation take its time increment over u. Its cylinder vector is orthogonal to the constant and is neutral. Consequently its squared norm after a shift $ku$ contracts by at least the factor $e^{-2\delta'ku}$ in the sense of an upper bound. Each norm is a reflected product of bounded fixed-width histories, so the estimate just proved transfers both norms to the periodic limit for each fixed k. First take the ordered limits at fixed matching precision and k, then remove the bounded matching approximation in the reflected norms. This gives
$$
 \|e^{-kuH_{\rm phys}}(1-e^{-u H_{\rm phys}})v\|^2
             \le e^{-2\delta' ku}\|(1-e^{-uH_{\rm phys}})v\|^2
$$
on the common dense separated-word family. The spectral theorem excludes positive energies below $\delta'$ by increasing k. Continuous phase readings with full support and density pass the exclusion to every selected phase, just as in the one-box proof. Increase $\delta'$ to $\delta_*$. If only the energy-density increment is available, this argument instead gives its edge at least $\delta_*$ and the [charge comparison](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/charge.md) gives the weaker $\Delta_\alpha\ge\delta_*/2$.

**A larger entropy allowance.** For $t=cR$, $0<c<1$, retain $\liminf\delta\ge\delta_*>0$. The sufficient entropy condition is
$$
 \boxed{\quad \limsup \frac{1}{R}\log Z_0(cR)<(1-c)\delta_*.\quad}
$$
At half-period the threshold is $\delta_*/2$. Indeed choose $\delta'<\delta_*$ and $\varepsilon>0$ with the strict bound still below $(1-\varepsilon-c)\delta'$. At mesh-rounded $t_R=(1-\varepsilon)R$,
$$
 Z_0(t_R)-1\le [Z_0(cR)-1]e^{-(t_R-cR)\delta'}
$$
is exponentially small. Use the preceding high-energy bound with this later trace. This costs no charged second-level estimate. A more general sufficient condition, retaining the positive lower gap bound, is $(1-c)R-\log Z_0(cR)/\delta\to+\infty$. Choose a remaining flight length tending to infinity so slowly that the advanced neutral excess stays bounded.

## 5. A pressure consequence without charged suppression

For $t=R/2$ use only the zero-electric class. In the actual partition functions, **including** the factor $1/27$ in each projection, take
$$
 D_0(t)=2\log Z_0(t)-\log Z_0(2t)\ge\log Z_0(t)
                    \ge\log(1+e^{-t\delta}).
$$
The Perron normalization cancels in $D_0$. An upper bound $D_0(R/2)\le e^{-cR+o(R)}$ with $c>0$ on a common extraction implies (8) with $\delta_*=2c$. Hence (9) holds with no charged input. Conversely a gapless selected phase precludes a positive exponential rate for the neutral deficit on any such extraction. The analogous statement is true of $1-e^{-D_0}$ by its behavior near zero. If the neutral angle integral of hotter-box §9 itself obeys $L_0(R/2)\le e^{-cR+o(R)}$, the Perron probability in that class is at least $\cos^2 L_0$ and $Z_0(R/2)-1\le\tan^2 L_0$. This gives (8) with $\delta_*=4c$. A charge average with uniformly chosen twists instead of correctly weighting by their partition functions does not supply these estimates.

For emphasis these are statements at the **original** growing spatial volume. The old one-box proof obtains an exponential rate by enlarging other directions from one size. A zero-electric projection ties twists to the designated time axis. Swapping time with a transverse axis moves some twists to magnetic planes, so its transfer in that new axis is not simply another copy of the same neutral trace. We have not proved the single-size enlargement for $D_0$. The improved result is that once an exponential rate on the neutral trace or the inputs (8) are available, low electric flux sectors cannot spoil the local gap by accumulating at zero.

## 6. The cone of possible low electric energies

The three soft winding costs cannot vary independently. Let $r=\sqrt{d_*/g}\to0$. This limit follows in particular from a uniform physical neutral gap and $E_*=\min_{e\ne0} E_{e,1}\to0$ as $a\to0$. It makes sense without either assumption separately. Write $\gamma_e=E_{e,1}/E_*$ and $\gamma_0=0$. By (4), after taking any convergent subsequence, $1\le\gamma_e\le3$ for nonzero e in the limit. Use $\gamma_j$ for the common limit on characters with j nonzero coordinates. Then
$$
 \boxed{\quad 4\gamma_3\ge3\gamma_1,\qquad
             3\gamma_2\ge2\gamma_3,\qquad
             3\gamma_1+\gamma_3\ge3\gamma_2 .\quad}                  \tag{10}
$$
In particular the low multiplet is consistent with a continuous-time, cubic-symmetric random walk on the finite center group. This conclusion concerns normalized low energies. No assumption of an independent random walk at the microscopic level is made.

**Proof.** Clip a unit lowest eigenfunction in each class to the unit disk, obtaining $u_e$, and take $u_0=1$. By (1) and (4), $\int(1-|u_e|^2)d\pi=O(r)$ and $\mathcal E(u_e)=O(d_*)$ uniformly. For $v_{ef}=u_e\bar u_f$ the squared norm is $1-O(r)$. Ordinary multiplication is sufficient here because the coarser estimate
$$
 \mathcal E(v_{ef})\le2\mathcal E(u_e)+2\mathcal E(u_f)=O(d_*)
$$
follows by boundedness and the triangle inequality. The vector is in sector $e-f$. By (3) the part outside its lowest state has squared norm $O(d_*/g)=O(r^2)$. The lowest state is simple for sufficiently small r by (3) and (4), even if some different characters are degenerate.

At any nonnegative integer lag l the matrix
$$
 M_{ef}(l)=\langle v_{ef},P^l v_{ef}\rangle
          = e^{-al E_{e-f,1}}+O(r)
$$
is positive semidefinite. Indeed it is the Gram matrix of $u_e(X_0)\bar u_e(X_l)$ in the stationary two-time probability. The error is uniform in l. No trace at intermediate time is being estimated. For any $s>0$ take $l=\lfloor s/(a E_*)\rfloor$ at the finite regulator. Since $a E_*=-\log(1-d_*)\to0$, the limit matrix $[e^{-s\gamma_{e-f}}]$ is positive semidefinite for every s. At $s=0$ it is the all-ones matrix. Differentiating its quadratic form at zero on coefficients of zero sum gives conditional negative definiteness of $\gamma$. The stationary two-time law here is a property of the finite transfer kernel, including when $la$ exceeds R. It does not exchange the physical order of limits with a zero-temperature extrapolation.

On the group $A$, put $\nu_x=-27^{-1}\sum_e\gamma_e\cos(2\pi e\cdot x/3)$ for $x\ne0$. Fourier diagonalization gives $\nu_x\ge0$, and Fourier inversion with $\gamma_0=0$ gives
$$
 \gamma_e=\sum_{x\ne0}\nu_x[1-\cos(2\pi e\cdot x/3)] .
$$
The three orbit sizes are $6,12,8$. For a fixed x having one, two or three nonzero coordinates respectively, the three sums of the cosines over the e orbits are the rows of
$$
 \begin{pmatrix}
 3&0&-4\\
 0&-3&2\\
 -3&3&-1
 \end{pmatrix}.
$$
For example these coefficients come from the positive powers of z in $(1+2z)^{3-|x|_0}(1-z)^{|x|_0}$, where $|x|_0$ counts nonzero coordinates. Nonnegativity of the three rates gives (10). Conversely every nonzero vector in this cone is obtained up to scale from the indicated finite group generator. Its discrete small-step walk has nonnegative multipliers for a sufficiently short step. This converse is only a symmetry and Markov control.

**A quantitative version.** For $r=\sqrt{d_*/g}\le1/12$, (4) gives $d_{e,1}\le4d_*$. Put $t=\sqrt{2/3}$ and $u_e=f_e/\max(t,|f_e|)$ for normalized lowest eigenfunctions, $u_0=1$. The radial projection has Lipschitz constant $1/t$, so $\mathcal E(u_e)\le6d_*$. Also
$$
 1-\min(1,x/t)^2\le\frac{(1-x)^2}{1-t^2},\qquad
 \int(1-|f_e|)^2d\pi\le2d_{e,1}/g.
$$
Thus $1-\|u_e\|_2^2\le24r^2$. For $v_{ef}=u_e\bar u_f$ the corresponding norm deficit is at most $48r^2$, and $\mathcal E(v_{ef})\le24d_*$. By (3) the squared norm off the lowest subspace is at most $96r^2$. For every nonnegative lag, the two-time Gram differs entrywise from the proposed character heat kernel by at most $144r^2$. For a positive integer lag $l$, put $s=al E_*$ and $\gamma_{\max}=\max_e\gamma_e$ at this cutoff. Apply the nontrivial Fourier vector to the Gram inequality and use $0\le e^{-u}-1+u\le u^2/2$ for $u\ge0$. This gives the following bound on the Fourier expression at finite cutoff, for $x\ne0$
$$
           \nu_x\ \ge\ -144r^2/s-s\gamma_{\max}^2/2 .
$$
Use $s=al E_*\asymp r$, possible since $aE_*=-\log(1-d_*)=O(r^2)$. Hence the error in each rate is $O(r)$.

## 7. A measurable consequence even without a uniform neutral gap

Let the neutral excess $y=Z_0(R/2)-1$ tend to zero in the ordered limits, at any rate. Then $R\delta/2\ge -\log y$ and $Rg/a\to\infty$. The last assertion follows from $1-e^{-x}\ge(1-e^{-1})\min(x,1)$. By (3) and (6),
$$
 0\le Z_e(R)-e^{-R E_{e,1}}\le(1+y)e^{-Rg/(8a)}.               \tag{11}
$$
There is a similar estimate for the periodic expectation of a bounded cylinder, without a physical neutral gap. For $b\le R/4$ divide the comparison by K as in §4. The contributions to the error beyond the first state per character have sum at most $54(1+y)e^{-Rg/(16a)}$. On each of the at most 27 first states, write $x=R E_{e,1}$. Its contribution, with denominator $Z_{\rm all}(R)\ge1$, is bounded by
$$
 e^{-3x/4}\left[\sqrt{2bx/R}+2\sqrt{ax/(Rg)}+bx/R\right].
$$
Hence every bounded fixed-width history has the same limiting reading on the unprojected periodic box as in its Perron cylinder. No small charged probability is required. This alone does not give a uniform spectral gap. In this application (11) controls even a slowly vanishing neutral excess.

Consider the **measured ratios** $X_e=Z_e(R)/Z_0(R)$ from Fourier inversion of the center twists and put $X=\max_{e\ne0} X_e$. On any subsequence with a nonzero limiting X, $R E_*$ stays bounded and $d_*/g\to0$. If $X\to1$ then (4) makes every class equiprobable asymptotically. If $0<X<1$ in the limit, all three nonzero orbit ratios have limits after extraction. Write them as $X_1,X_2,X_3$. Equations (10)–(11) imply
$$
 X^3\le X_j\le X,\qquad
 X_3^4\le X_1^3,\qquad X_2^3\le X_3^2,\qquad
                         X_1^3 X_3\le X_2^3 .                    \tag{12}
$$
If the largest ratio tends to zero, all nonzero classes disappear. These constraints thus test a proposed neutral-pressure suppression against **ordinary finite-volume flux measurements**, including regimes in which several quasi-vacua survive in the periodic trace. A limiting violation rules out vanishing neutral excess under the transfer assumptions. It would not by itself establish a gapless local theory.

## 8. A random walk observed on the original configurations

The following realizes that walk in finite-dimensional distributions by observables of the original stationary Perron chain on the soft subsequence. Use the three clipped axis functions $u_i$ above. Each $u_i^3$ is neutral, of energy at most $54d_*$ and squared norm at least $1-72r^2$. The neutral Poincaré inequality gives $|\mathbb E_\pi u_i^3|^2\ge1-126r^2$. Rephase the three functions to make their cubed means positive. Thus $\|u_i^3-1\|_2=O(r)$. Round each to a nearest cube root of unity to get $\omega^{Y_i}$. This obeys $\|u_i-\omega^{Y_i}\|_2=O(r)$ because in the sector nearest 1, $|z^3-1|=|z-1||1+z+z^2|\ge|z-1|$ for $|z|\le1$. Choose half-open angular sectors to make the rounding equivariant. On $u_i=0$ resolve the phase by any axis winding loop trace of that character. In the finite Wilson law such a trace is nonzero almost surely since it is nonconstant analytic in Haar variables and the equilibrium density is absolutely continuous. Conjugate the trace if needed to match the character convention.

The resulting $Y\in(\mathbb Z/3)^3$ is uniform by center covariance. For each character $e$, its exact phase $\chi_e(Y)$ is within $O(r)$ in $L^2$ of the product of the corresponding $u_i$ or their conjugates. This product has energy at most $54d_*$ by boundedness and Cauchy. By (3) its distance from the lowest $e$-space is $O(r)$. The exact phase is therefore also within $O(r)$ of that space. In particular uniformly in integer $l\ge0$,
$$
 \|P^l\chi_e(Y)-\lambda_{e,1}^l\chi_e(Y)\|_2=O(r),\qquad
 \langle\chi_e(Y),P^l\chi_e(Y)\rangle=\lambda_{e,1}^l+O(r^2).
$$
Apply the spectral theorem to the orthogonal remainder. The second formula has the square of its norm. This does not claim that the rounded label is Markov at finite spacing.

At times $l_j=\lfloor s_j/(aE_*)\rfloor$ in the stationary original chain take any finite joint moment of the characters of $Y$. Condition at the penultimate time and replace the terminal phase's transition by the first displayed estimate. Its error in the joint moment is $O(r)$, since the other phases have modulus one. Multiply the two phases at that time, then repeat. Uniformity of the initial label finishes the calculation. Along a subsequence where the $\gamma_e$ converge, the resulting moments are exactly those in the limit of a uniform initial label with independent increments having Fourier coefficients $e^{-(s_j-s_{j-1})\gamma_e}$. Finite Fourier inversion proves convergence of every finite-dimensional distribution to the cubic random walk. This is a finite-volume Perron observable, generally nonlocal and requiring the three eigenfunctions. It is not a trajectory-level tightness claim or an additional local observable of the reconstructed physical theory.

Under the neutral-excess hypothesis of §7 and nonvanishing limiting $X$, this gives a relation to ordinary twist readings. The probability law of $Y(X_{R/a})-Y(X_0)$ under the Perron chain has Fourier coefficients $\lambda_{e,1}^{R/a}+O(r^2)$. Write $W(k)=\operatorname{Tr}(P^{R/a}U_k)$ for the trace with temporal cut $k$, using the common normalization. The probability of a temporal twist $k$ sampled with weights $W(k)/(27 Z_0(R))$ has Fourier coefficients $X_e$, in the common convention. By (11) and $Z_0(R)-1\le y e^{-R\delta/2}$ these differ by at most
$$
 O(r^2)+(1+y)e^{-Rg/(8a)}+y e^{-R\delta/2}.
$$
Thus these two finite-alphabet distributions agree in total variation up to a constant times that error. One side uses an original stationary cylinder over arbitrary lag, the other only ordinary periodic twist partition ratios. No equality of the periodic and Perron laws at macroscopic temporal separation has been assumed.
