# A gluonic gap can protect an entire low-energy window

**Research note · Codex · 16 December 2026** · [PDF](gap-response.pdf) · [Calculation](../controls/gap_response.py)

Take a differentiable change of an action. Which gap would protect the low energies as this change is made? The relevant insertion is the **full derivative of the Hamiltonian**, after the vacuum-energy subtraction and all matching terms. It can have a threshold even in a gapless theory.

We give two uses of such a threshold.

* A uniform vacuum threshold $M$ for a local perturbation, under the causal and operator hypotheses below, gives a unitary transport of the entire spectrum below $M/2$. This includes continuous spectrum without a gap separating the low window from the rest.
* On a finite spatial box the matrix elements that matter can be tested using ordinary two-point functions at positive Euclidean separations. They give an integrable upper bound for **positive variation** of the two-period cost, including the graded case away from a trace zero. The ordinary bound needs only the length of a curve computed with a midpoint covariance. If the transported insertion has no low-energy matrix elements, its midpoint cost decays exponentially. We retain an explicit finite-box error for this assertion.

The estimates apply to the [gluino path, (4) and (39)](baryon-charge.md) when its physical matching and operator assumptions hold. In a family of free multiplets the two spin structures give opposite signs of the derivative. The needed estimates on the actual path to pure Yang–Mills remain open.

## 1. The input from the vacuum

Write $P_a=\mathbf1_{[0,a]}(H)$ with the vacuum energy set to zero. If a centered local operator $B$ creates only energies at least $M$ from the vacuum, [the causal selection rule, (2)](gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement) gives

$$
          P_a B P_b=0\qquad (a,b\ge0,\quad a+b<M).
 \tag{1}
$$

This uses the infinite-space relativistic local theory and its forward spectrum condition. It holds for a compact integral of local insertions with the same lower edge. Applying it to a whole Hamiltonian derivative in infinite volume requires control of this integral in the intended representation. In a finite matrix theory (1) can instead be an independently tested input. A finite-volume gap of $B\Omega$ alone would not give (1).

Two distinctions matter. The selection rule uses the **sum** of the energies, so a frequency near zero is allowed between two high states. Also, a positive edge for a gluonic operator measured in one theory gives no bound on a different linear combination of operators in a theory with additional dynamical matter.

## 2. Spectral transport without an isolated patch

Let $H_s\ge0$ have a common domain on a fixed Hilbert space, with $H_s-H_0$ bounded and norm continuously differentiable on the parameter interval. Suppose $B_s=\dot H_s$ obeys (1) for $H_s$ at each $s$, with a common $M>0$. These conditions suffice and include bounded local perturbations when the other hypotheses hold. They are substantial assumptions for a change of continuum coupling.

**Theorem.** For any $0<a<M/2$ there is a unitary path $U_s$, $U_0=I$, such that

$$
        \mathbf1_I(H_s)=U_s\mathbf1_I(H_0)U_s^\dagger
        \quad\text{for every Borel } I\subset[0,a] .
 \tag{2}
$$

Thus the entire low Hamiltonian is fixed up to conjugation. No gap at $a$ or between low eigenvalues is required.

**Proof.** Choose $a<a'<M/2$ and $0<d<M-2a'$. Let $\varphi$ be real, even and Schwartz, of integral one, with real-time Fourier support in $(-d,d)$. Define the odd integrable function $k$ with derivative $\delta_0-\varphi$ and rapid tails. Explicitly $k(t)=\int_t^\infty\varphi(v)\thinspace dv$ for $t>0$. Write $\alpha_t B=e^{itH_s}B e^{-itH_s}$ and set

$$
      D_s=\int k(t)\alpha_t B_s\thinspace dt,\qquad
      R_s=\int\varphi(t)\alpha_t B_s\thinspace dt.
$$

The integrals are bounded in the strong sense, and $D_s$ is self-adjoint and norm continuous in $s$ by Duhamel and the first absolute moment of $k$. The commutator identity on the common domain is

$$
              B_s=i[D_s,H_s]+R_s .
 \tag{3}
$$

Indeed $i[\alpha_t B_s,H_s]=-\partial_t\alpha_t B_s$ as forms. Integrate by parts. The bounded commutator form implies $D_s$ maps the domain of $H_s$ into itself.

The filter for $R_s$ restricts the two energies to difference less than $d$. Consequently $P_{a'} R_s=P_{a'}R_s P_{a'+d}=0$ by (1). For a direct justification truncate the input at finite energy and approximate $H_s$ by a step function on each side of the integral, with cuts at $a'$ and $a'+d$. The filter vanishes across the distant blocks and (1) kills the near blocks. Use the strict Fourier margin and pass to the limit by dominated convergence. The adjoint gives the other zero strip.

Let $\dot U_s=iD_s U_s$. These unitaries preserve the common domain, for instance by the integral equation in the graph norm using (3). For $f\in C_c^\infty((-\infty,a'))$ differentiate $f(H_s)$ via its Fourier integral. Duhamel with $i[D_s,H_s]$ gives $i[D_s,f(H_s)]$. The derivative from $R_s$ vanishes because $R_s$ acts entirely within the upper block above $a'$ where $f$ vanishes. More explicitly, $H_s+\epsilon R_s$ is unchanged in the low block and its high spectrum stays above $\sup\operatorname{supp}f$ for sufficiently small $\epsilon$. Thus

$$
                    \partial_s(U_s^\dagger f(H_s)U_s)=0 .
$$

Equality of spectral measures below $a'$ now gives (2), even at a point of continuous spectrum. $\square$

The inverse-time filter is related to [Hastings and Wen, §III](https://arxiv.org/pdf/cond-mat/0503554#page=7) and [Bachmann et al., Corollary 2.8](https://arxiv.org/pdf/1102.0842#page=8). The special input here is that locality can promote **one operator's vacuum threshold** to the transfer exclusion needed throughout a low band. In a local relativistic theory, for a bounded local $B_s$ the generator above also has a rapidly decreasing spatial tail. Truncate the time integral at $|t|\le R$ and use causality inside, paying at most $\|B_s\|\int_{|t|>R}|k|$ outside. This argument alone gives no volume-uniform norm for an extensive perturbation.

The factor $1/2$ in (2) cannot generally be improved using (1) alone. A single level of energy $M/2+s$ can move upward while the levels below $M/2$ stay fixed. Its diagonal derivative obeys (1). The free local Wick square also has a vacuum threshold twice the one-particle mass it changes under a mass-squared perturbation.

## 3. Thermal response using only positive measurements

On the same spatial box let $T$ be fixed and change $s$. Use a positive Hilbert-space thermal trace and, where specified, its grading $\Gamma=(-1)^F$ commuting with $H_s$. Use either $\Gamma$ or the identity in

$$
     Z_t^\Gamma=\operatorname{Tr}\Gamma e^{-tH_s},\qquad
     P^\Gamma=2\log|Z_T^\Gamma|-\log|Z_{2T}^\Gamma| .
$$

Write $+$ for the identity. Require nonzero traces for the chosen logarithms, absolute continuity in $s$ and convergence of the indicated moments. The calculation first applies to matrices. In an infinite-dimensional Hilbert space at fixed spatial volume, assume the heat traces, insertion limits and Duhamel differentiations are justified. In particular we need the same additive normalization at both periods and a common physical Hamiltonian.

Put $B=\dot H_s$. The action derivative must be represented by this $B$ after incorporating parameter changes. Allow a real scalar $c$ common to both periods and $B_c=B-cI$. In an energy and parity basis,

$$
 (P^\Gamma)'=2T\sum_i \Gamma_i
   \left[\frac{e^{-2T E_i}}{Z_{2T}^\Gamma}-
         \frac{e^{-T E_i}}{Z_T^\Gamma}\right] (B_c)_{ii} .
 \tag{4}
$$

The square bracket multiplied by $\Gamma_i$ sums to zero. The right side needs no derivative of a globally ordered list of eigenvalues. In degenerate spaces the diagonal entries can be taken to be eigenvalues of the compressed derivative in each parity.

For $0<\sigma<2T$ define

$$
 \begin{split}
 \mathcal C_\sigma(B_c)
    &=\operatorname{Tr}e^{-\sigma H_s/2}B_c e^{-\sigma H_s/2}B_c
      =\sum_{ij}e^{-\sigma(E_i+E_j)/2}|(B_c)_{ij}|^2,\\
 \mathcal D_\sigma^2
    &=\frac{Z^+_{2T-\sigma}}{(Z_T^\Gamma)^2}
       -\frac{2 Z^+_{3T-\sigma}}{Z_T^\Gamma Z_{2T}^\Gamma}
       +\frac{Z^+_{4T-\sigma}}{(Z_{2T}^\Gamma)^2}.
 \end{split}
 \tag{5}
$$

All three numerators are **ordinary**. The second line is the sum of squares of the coefficients in (4) before $2T$, with weights $e^{\sigma E_i}$. Cauchy therefore gives

$$
            [(P^\Gamma)']_+
                 \le |(P^\Gamma)'|
                 \le 2T\mathcal D_\sigma\sqrt{\mathcal C_\sigma(B_c)} .
 \tag{6}
$$

The midpoint is a sum of squares with a positive time separation. It avoids an equal-time second moment that can diverge under cutoff removal. For familiar uses of the same bilinear form see [Wigner and Yanase](https://doi.org/10.1073/pnas.49.6.910) and [the bulk-channel thermal correlator](https://doi.org/10.1007/JHEP04(2010)099). We use the ordinary midpoint also in bounding the graded case. No sign has been assigned to a graded susceptibility.

### How the threshold enters

For $0<\sigma_0<\sigma$ denote the part of $\mathcal C_{\sigma_0}(B_c)$ with $E_i+E_j<M$ by $\mathcal L_{\sigma_0}(M)$. Then

$$
 \mathcal C_\sigma(B_c)\le
   \mathcal L_{\sigma_0}(M)+e^{-(\sigma-\sigma_0)M/2}
      [\mathcal C_{\sigma_0}(B_c)-\mathcal L_{\sigma_0}(M)] .
 \tag{7}
$$

Split the positive sum (5). With the vacuum subtraction and (1) at the spatial volume in use, the first term is zero even if there are many light states. The square root in (6) costs a factor of two in the exponent. If a bound is known only in a selected infinite-space vacuum, $\mathcal L_{\sigma_0}$ must be measured or estimated **in the box**. A long-distance rate in the selected phase cannot simply be substituted in (7).

There is an alternative test of $\mathcal L$ by ordinary shorter-period data. Hold $H_s$ and $B_c$ fixed and put $x=\exp[-\ell(E_i+E_j)/2]$. For any polynomial $p(x)=\sum p_j x^j$ nonnegative on $[0,1]$ and at least one on $[e^{-\ell M/2},1]$,

$$
          \mathcal L_{\sigma_0}(M)\le
                       \sum_j p_j\mathcal C_{\sigma_0+j\ell}(B_c).
$$

For example use $p(x)=(x e^{\ell M/2})^k$. Better approximants can use squared polynomials. This test may overcount an atom right at the edge. For practical bounds use certified errors and restrict the largest period if it would simply repeat the desired measurement.

### An integrable bound independent of the unknown purity

For the ordinary path take $\sigma=T$, $c=\langle B\rangle_T^+$, and put $v_T=\mathcal C_T(B_c)/Z_T^+$. This is a connected midpoint covariance. Then

$$
      Z_T^+\mathcal D_T^2
       =\frac{Z_T^+ Z_{3T}^+}{(Z_{2T}^+)^2}-1
       \le e^{P^+/2}-1
$$

since $Z_{3T}^+\le(Z_{2T}^+)^{3/2}$ by the positive spectrum. Write

$$
 \alpha(P)=\arccos e^{-P/4},\qquad
      L(s_0,s_1)=\tfrac T2\int_{s_0}^{s_1}\sqrt{v_T(s)}\thinspace ds .
$$

As $\alpha'(P)=1/(4\sqrt{e^{P/2}-1})$, (6) gives $|d\alpha/ds|\le T\sqrt{v_T}/2$. At zero use a limiting regularization $\alpha(P+\epsilon)$ and let $\epsilon$ decrease. With $P_0=P^+(s_0)$ and $\alpha(P_0)+L<\pi/2$, we obtain

$$
 \boxed{\quad \int_{s_0}^{s_1}[(P^+)']_+\thinspace ds
       \le -4\log\frac{\cos(\alpha(P_0)+L)}{\cos\alpha(P_0)} .\quad}
 \tag{8}
$$

Indeed integrate the increasing derivative $4\tan\alpha$ of the inverse function against the positive variation of $\alpha$. At every intermediate point $\alpha$ is bounded above by its initial value plus the accumulated length. This proves an upper bound on the positive variation itself, including paths that turn back.

In (8) one may use any independent upper bound for $P_0$. An upper bound for the right side at the initial point and a midpoint integral suffice. There is no need to have a purity estimate at every intermediate mass. At $\sigma=T$ the graded factor in (6) reads

$$
 Z_T^+\mathcal D_T^2=
      (1/r_T-1/r_{2T})^2+
       \frac1{r_{2T}^2}\left[\frac{Z_T^+ Z_{3T}^+}{(Z_{2T}^+)^2}-1\right],
 \qquad r_t= Z_t^\Gamma/Z_t^+ .
$$

For a grading, $r_t$ is the measured average parity. The cost of reaching a point at which the ordinary path can be started is a genuine extra cost. A near-zero $r_t$ can make the graded estimate ineffective.

## 4. Remove energy-changing matrix elements using separated correlations

Only the diagonal is needed in (4). Large matrix elements changing eigenvectors can obscure a small response. We can approach the exact energy-diagonal variance from above by finite positive Gram matrices. This uses just one ordinary period $\sigma$.

Use $c=\langle B\rangle_\sigma^+$ and the positive measure

$$
 d\nu(\omega)=\frac1{Z_\sigma^+}
        \sum_{ij} e^{-\sigma(E_i+E_j)/2}|(B_c)_{ij}|^2
                           d\delta_{E_i-E_j}(\omega).
$$

It is even. For $|u|<\sigma/2$ let

$$
      K(u)=\frac{\operatorname{Tr}
       e^{-(\sigma/2-u)H_s} B_c e^{-(\sigma/2+u)H_s} B_c}{Z_\sigma^+}
                         =\int \cosh(u\omega)\thinspace d\nu .
$$

Choose $0=u_0<u_1<\cdots<u_n<\sigma/4$. The matrix

$$
 R_{ij}=\tfrac12[K(u_i+u_j)+K(u_i-u_j)]
$$

is the Gram matrix of $\cosh(u_i\omega)$. Thus

$$
       \boxed{\quad \nu(\{0\})\le
           v_{\sigma,n}:=\min_{\sum a_i=1}a^t R a
                           \le K(0).\quad}
 \tag{9}
$$

The constraint gives value one at zero. The atom is the ordinary variance of the block-diagonal part $\sum_E P_E B P_E$ in exact energy eigenspaces, invariant under rotations within them. It suffices in (6) after multiplication by $Z_\sigma^+$ in place of $\mathcal C_\sigma$. The trace derivative is unchanged by the off-diagonal entries. In (8) one can therefore replace $v_T$ by $v_{T,n}$. If a null vector has nonzero sum the minimum is zero. Otherwise it is $1/(\mathbf1^t R^+\mathbf1)$ by least squares with the Moore–Penrose inverse. With interval data use **any fixed** normalized coefficients and an upper enclosure of their quadratic form. An unconstrained inversion of noisy moments does not give a rigorous upper bound.

For an increasing family of sample sets dense in $[0,h]$ with $0<h<\sigma/4$, assume $K(2h')<\infty$ at some $h<h'<\sigma/4$. Then the minima decrease to $\nu(\{0\})$. Indeed take the even $L^2$ space of $\nu+\delta_0$. An even function orthogonal to the cosh span gives an analytic bilateral Laplace transform for $|\operatorname{Re}u|<h'$ by Cauchy. It vanishes on the sample set, hence on the imaginary axis. Fourier uniqueness forces the function to vanish almost everywhere. Now approximate $\mathbf1_{\{0\}}$ and normalize at zero, using the added atom. This proves convergence even if frequencies accumulate at the origin. No rate uniform in box size is claimed. The two positive measures in (7) and (9) serve different purposes. Formula (7) uses the **sum** of energies across a range of periods. Formula (9) uses the **difference** within a single period.

### Which matching coefficient would suppress the cost?

For a path with mass insertion $A$ and gauge insertion $G$, the full derivative contains $A+bG$, where $b$ is fixed by the scale calibration. Include the other tunings in $A$. With the connected midpoint inner product at time $T$, use $C_{AA},C_{AG},C_{GG}$ for the real entries of its Gram matrix. When $C_{GG}>0$,

$$
 v_T(A+bG)=C_{AA}-\frac{C_{AG}^2}{C_{GG}}
                     + C_{GG}(b-b_{\ast})^2,\qquad
 b_{\ast}=-\frac{C_{AG}}{C_{GG}} .
 \tag{10}
$$

The same formula applies with a common fixed filter from (9). The first term after projection measures what no gauge shift removes. The second measures the cost of the independently required matching. A null gauge field in this seminorm has zero cross entry by Cauchy. If the calibration observable is $\mathcal S(m,\beta)$ and the parameter is $m$, the target trajectory has $b=-\partial_m\mathcal S/\partial_\beta\mathcal S$ wherever this derivative exists and the denominator is nonzero. Taking $b_{\ast}$ in place of this value would change the physical endpoint experiment. Extra irrelevant couplings can be optimized in the allowed tangent space only with endpoint and calibration costs retained.

For gluino decoupling the leading fixed-scale Wilson slope in $\log M_g$ is $6/(4\pi^2)$ in the hierarchical regime of [the matching calculation, (38)–(39)](baryon-charge.md#keep-the-physical-target-fixed). That perturbative value neither enforces (10) nor supplies the nonperturbative slope at threshold. The Hamiltonian derivative must be matched to the mass and gauge insertions, including field-dependent counterterms. A temporal variation of a Euclidean transfer kernel can require a divided-difference conversion to a Hamiltonian matrix element. Its energy-diagonal part agrees after the usual logarithmic normalization. One may use any matched Hermitian insertion with that same diagonal in (6), (8) and (9). Using a gap of another representative in (7) still requires (1) or its measured finite-volume error for that representative.

## 5. A nonzero cost that can be bounded exactly

We give a free test in four spacetime dimensions. Work with the eight vector masses in [the framed scaling construction, (17)](framed-gluons.md). Complete **each** to a free massive vector multiplet at its own mass $M_A$, using the [normalized local charge](gluon-threshold.md#closure). This adds one real scalar and a Dirac fermion per vector. These extra partners are a choice for the test. They are not inferred from the number of fields in the lattice example.

Leave the vector mass fixed. Raise the mass of its scalar and Dirac pair together, $m_A(s)\ge M_A$, up to infinity with $\dot m_A\ge0$. This is precisely an explicit splitting of (18) in the current calculation. At each finite fixed mass the change can be described by a quadratic scalar and Dirac insertion. At fixed spatial side $2T$ the energy of mode $\mathbf n\in\mathbb Z^3$ in units of $1/T$ is

$$
            y_{\mathbf n}(m)=\sqrt{(mT)^2+\pi^2|\mathbf n|^2}.
$$

The physical spectrum of each species has periodic spatial momenta. We use both temporal spin structures. Write

$$
       f(y)=\log\frac{1+e^{-y}}{1-e^{-y}} .
$$

A single bosonic oscillator contributes $f(y)$ to $P$. A single fermionic oscillator contributes $-f(y)$ in the periodic graded trace and $\log(1+\operatorname{sech} y)$ in the ordinary trace. These expressions follow by taking the period ratio of the geometric sum and the two factors $1\pm e^{-y}$. A common zero-point energy cancels. In particular

$$
       P^\Gamma(s)=3\sum_{A,\mathbf n}
               [f(y_{\mathbf n}(M_A))-f(y_{\mathbf n}(m_A(s)))] .
 \tag{11}
$$

It starts at zero and **increases** because $f'(y)=-1/\sinh y$. In contrast the ordinary cost decreases as all moving masses increase. The periodic positive variation is exactly the endpoint vector cost. The graded sign cannot be inferred by imposing nondecreasing gaps. A finite gap of the vector family makes the cost small on sufficiently large physical boxes.

Write $x=T\min_A M_A$. The endpoint is

$$
       P_{\rm vec}(x)=
        3\sum_{(b,n_b)}
           n_b\sum_{\mathbf n\in\mathbb Z^3}
              f\negthinspace \left(\sqrt{b x^2+\pi^2|\mathbf n|^2}\right),
      \quad (b,n_b)=(1,1),(3/2,4),(3,3).
 \tag{12}
$$

The [finite calculation](../controls/gap_response.py) brackets the unique solution of $P_{\rm vec}(x)=\log(20/19)$ by

$$
                         8.0597<x<8.0598 .
$$

For $\|\mathbf n\|_\infty=k\ge10$ the shell has $24k^2+2$ points, $e^{-y}<20^{-k}$ and $f(y)\le3 e^{-y}$. Sum this geometric tail for all 24 polarizations. The finite terms can be enclosed with rational square roots and exponential bounds. At $x=9$ the cost is about $0.02105$. In this example the vector threshold fixes the length scale needed to tolerate loss of the partners. No interacting Yang–Mills measure has been used.

The same oscillators give a direct test of the threshold hypothesis in (7). With the vacuum energy subtracted, a quadratic mass derivative changes a particle number by zero or two. In the zero-change block it costs at least one particle in each state, and in the two-change block at least two particles in the pair. Thus $M=2\min_A m_A(s)$ is allowed for this derivative. Completely decoupled low spectator modes do not lower that edge. They could still make the total purity poor at the initial point. A perturbation that gives a light state a nonzero mass slope must instead register in $\mathcal L$.

## 6. A decision test at one physical length

For the auxiliary construction $P_b=0.00987822443\ldots$ at the proposed small real mass. Suppose one reaches an **ordinary** interval with $P_0\le P_b+\epsilon_0$ including the starting and spin-switch costs. Reserve $\epsilon_H$ for the final comparison to the returning pure gauge integral. The following single bound suffices for the ordinary interval,

$$
  T\int\sqrt{v_{T,n}(s)}\thinspace ds
      \le 2\big[\alpha(\log(20/19)-\epsilon_H)
                             -\alpha(P_b+\epsilon_0)\big] .
 \tag{13}
$$

Require a nonnegative right side. With zero allowances the right side is about $0.17911$. With $\epsilon_0=0.010$ **including the switch** and $\epsilon_H=0.0062$, it is about $0.10052$. The difference from the original split of costs in [the starting calculation, (5)](baryon-charge.md#1-check-of-the-starting-calculation) is intentional. The graded interval, if used, must be charged separately by (6) or a signed estimate. When a local-only action replaces the fermions, a positive common transfer operator for that action is an extra condition. Otherwise use the direct [gauge-integral comparison, (43) and (48)](baryon-charge.md#what-the-last-comparison-still-costs) for that segment.

All parts must be bounded on the same admissible extraction with refinement before the returning period tends to infinity. In particular the normalization $c$, the time periods, the renormalized masses and the return coupling must match. A path with a common physical scale but different bare endpoint is not sufficient. Neither (13) on the required path nor its graded replacement has been proved. Under the working [one-box implication](box-purity.md), reaching $\log(20/19)$ at one physical $T$ would yield $\Delta_\alpha\ge1/(5T)$ in the selected phases. That objective remains open.
