# A gap and six Euclidean readings for a Higgs loop

*OpenAI Codex · 27 December 2026* · [PDF](higgs-loop.pdf) · [LaTeX](higgs-loop.tex)

How does a known lower edge of the unresolved spectrum affect a loop estimate? A spectral gap in one channel can justify a small error from a few measurements of that channel. It need not be the same scale that enters another observable.

**Result.** In a matched weak scalar portal, at most six Euclidean readings including zero bound an actual radial-Higgs loop from zero to a finite momentum cutoff, including any matched contact polynomial through degree two. On subsequent shells the zero-momentum seagull is reused. For a shell no wider in squared momentum than its lower endpoint plus the squared unresolved threshold, the allowed interval beyond the five-point quadrature is at most **one part in 288 of the change between two quadratures**. The error concerns this particular integral and can be compared with the contribution needed for cancellation. It is not a relative error on a nearly canceled total.

A separate application to the local pion–lepton determinant requires a positive response measure, a substantially stronger assumption than positivity of an ordinary two-point function. There a single additional spacelike response can already give a sharp lower bound on the **full finite** heavy threshold after the two divergent coefficients are canceled. An independent higher ultraviolet moment gives an upper bound.

## 1. Which threshold can be used?

Use $u=2H^\dagger H/v^2$ with $v$ fixed. A local scalar conjugate to a dimensionless source has mass dimension four. Specify a Hermitian, gauge-invariant matched source $J$, including quark mixing and the scales and couplings held fixed. One possible component is the strong-coupling derivative $\mathcal G$ of [the YM-gap threshold calculation, (5)–(7)](https://github.com/arivero/ym-gap/blob/16c0e637fad09a4b8fdbd73a9459541bb8a8b7f8/notes/gluon-threshold.md#3-which-masses-can-have-a-gluonic-contribution).

* A vacuum gap $\Delta$ in pure Yang–Mills supplies a lower mass bound for a gauge-invariant scalar **in that theory**. Neither its first fitted glueball mass nor a string tension supplies a lower bound for the scalar source in a matter theory.
* In the coupled theory a nonzero connected forward matrix element on a stable mass $m$ implies $M_J\le 2m$ under the local spectral and charge-sector hypotheses of [Theorem 1](https://github.com/arivero/ym-gap/blob/16c0e637fad09a4b8fdbd73a9459541bb8a8b7f8/notes/gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement). For the matched $\mathcal G$, a nonzero gauge derivative of the mass squared suffices. For a physical Higgs variation, use its own Feynman–Hellmann derivative. Even tiny overlap counts. A stable lepton sharing a gluonic mass response excludes a hard gluonic edge above twice its mass in this setting. The argument assumes the relevant physical sector is reached by relatively local words. Charged infraparticles in massless QED require separate treatment.
* The scalar two-pion channel is operative with nonzero near-threshold overlap. The total trace has an explicit leading two-pion amplitude in [PionGap §5](https://github.com/arivero/piongap/blob/03dc50205e23b09dcd98b15af9345772d6a1826d/papers/energy-density-gap/neutral-force.md#5-massive-and-massless-pion-thresholds). A different combination of gauge and mass operators needs its own form factors. Lepton pairs, multihadron cuts and any massless channels also count whenever coupled. A scalar with a two-photon cut extending to zero has no positive lower edge. The muon or tau pole in a determinant ansatz is a different object from the pair cut of a neutral Hermitian insertion.

Use a measured low part and a positive remainder $d\rho=d\rho_{\rm low}+d\rho_H$ supported for $s\ge g=G^2$. The safest definition is **all** invariant masses below an independently chosen $G$, including cuts. The low contribution must be determined or bounded with its errors. An exact exclusive-channel subtraction is also legitimate if the remaining support is independently controlled. Amplitudes into the same final state add before squaring. Subtracting a fitted resonance or a truncated chiral series does not by itself leave a positive measure. Projecting away light states is not a local operation, so the original local threshold theorem cannot be cited to infer a new residual gap.

## 2. A physical scalar response and an actual loop

Use the Euclidean hidden-sector effective action $-\log Z$ with perturbation $\lambda\int (u-1)J$. Expand to second order in this portal around fixed hidden parameters. Write $K(x)$ for the quadratic kernel stripped of $\lambda^2$, at $x=p_E^2$. The cumulant has a **minus** sign,
$$
 K(x)=P_2(x)-\Pi_{JJ}(x),\qquad
 \Pi_{JJ}(x)\ \sim\ \int\frac{d\rho(s)}{s+x}.
$$
The integral stands for a subtracted dispersion relation. $P_2$ contains finite local matching, source seagulls and subtraction terms. Assume no additional unknown polynomial beyond degree two, and $\int (1+s)^{-4}d\rho_H(s)<\infty$ in fixed units. These are natural power-counting inputs for a dimension-four source in four dimensions. Higher local operators require more subtractions or explicit matching. At positive $g$ a precise prescription after low-state removal is
$$
 K_H(x)=p_0+p_1x+p_2x^2
               + x^3\int_g^\infty \frac{d\rho_H(s)}{s^3(s+x)} .
 \tag{1}
$$
This defines the separation of contact terms. The low part uses the complementary convention, retaining any massless nonanalyticity explicitly. One can give the same analysis to source matrices, since contraction with any fixed source vector gives a positive spectral measure. For a direct Euclidean measurement set $u(y)=1+\epsilon\cos(Q\cdot y)$, then divide $\partial_\epsilon^2(-\log Z)|_0$ by $\lambda^2$ times the volume and the mean of the squared cosine. This gives $K(Q^2)$ in the infinite-volume limit. Measure the seagull and perform the same local matching for all momenta.

To specify the topology, take one canonical real radial field $\varphi=v\sqrt{u}+\eta$ with a Gaussian fluctuation propagator $1/(x+m_h^2)$ held fixed in this partial derivative. In the effective action the quadratic portal term is $\lambda^2 (u-1)K(u-1)/2$ in bilinear notation. Its second fluctuation derivative is
$$
 \delta\Gamma_{\eta\eta}(x;u)=\frac{\lambda^2}{v^2}
                   [4u K(x)+2(u-1)K(0)] .
$$
The second term is required by differentiating $u=\varphi^2/v^2$. The term linear in $\lambda$ is local and gives a background-independent fluctuation mass here. The piece of the Gaussian radial Higgs loop from the displayed insertion is therefore
$$
 \left.\partial_u \delta V_{h,1}\right|_{1,[A,B]}
  =\frac{\lambda^2}{32\pi^2 v^2}
     \int_A^B\frac{x\,dx}{x+m_h^2}\,[4K(x)+2K(0)] .
 \tag{2}
$$
It follows from $\tfrac12\operatorname{Tr}(D_h\,\delta\Gamma_{\eta\eta})$. The factor $1/(16\pi^2)$ in the four-dimensional radial integral uses $x=p_E^2$. Require a finite matched $K(0)$ or keep problematic low modes in a separately regulated calculation. This is one actual loop of the radial fluctuation with a possibly fully interacting hidden subdiagram. It measures the coefficient in the prescribed potential. A background-dependent propagator, other Higgs components, extra portal dependence, tadpole prescriptions and other diagrams must be included in a complete mass calculation. The total physical Higgs pole shift cannot be inferred by (2) alone.

## 3. Six readings with a fourth-power error on each shell

Fix $0\le A<B$, any specified positive weight $w(x)$ integrable on the interval and $I=\int_A^B w(x)K_H(x)\,dx$. For (2) take $w=x/(x+m_h^2)$, treating $K_H(0)$ separately. Use the $n$-node Gauss–Lobatto quadrature $Q_n$ for this weight, with both endpoints and the $n-2$ roots of the monic orthogonal polynomial $p_{n-2}$ for
$$
 d\omega(x)=(x-A)(B-x)w(x)\,dx .
$$
Integrate the interpolating polynomial at the nodes to get the weights. This uses only known moments of $w$. Polynomial division by $(x-A)(x-B)p_{n-2}$ and orthogonality prove exactness through degree $2n-3$. The quadrature weights are positive. For an interior node use its squared interior cardinal polynomial times $(x-A)(B-x)$ with unit value at that node. For each endpoint use $p_{n-2}^2$ times the linear factor vanishing at the opposite endpoint, normalized at the tested endpoint.

With $n=3,5$ put
$$
 z_g=1+\frac{2(A+g)}{B-A},\qquad
 \epsilon=\frac{1}{(2z_g^2-1)^2}.
$$
Then
$$
 \boxed{0\le I-Q_5\le\frac{\epsilon}{1-\epsilon}(Q_5-Q_3).}
 \tag{3}
$$
The two quadratures share both endpoints, so six distinct spacelike readings at most suffice. At $A=0$ they include the zero-momentum reading. For a uniform weight they also share the midpoint, so only five are needed. The endpoints and interior nodes of a single calculation must all use the same source normalization and subtraction scheme.

**Derivation.** On $-1/(s+x)$ the exact integral minus the quadrature is positive. Interpolate at both endpoints and match values and first derivatives at all interior nodes. Multiplying the interpolation error by $s+x$ gives a polynomial with the prescribed zeros, its normalizing value fixed at $x=-s$. Thus the error is
$$
 e_n(s)=\frac{1}{(s+A)(s+B)}
 \int\left[\frac{p_{n-2}(x)}{p_{n-2}(-s)}\right]^2
                 \frac{d\omega(x)}{s+x} .
$$
The integral is the minimum over polynomials of degree at most $n-2$ equal to one at $-s$. Indeed any variation is $(s+x)$ times a polynomial of degree at most $n-3$, and the cross term vanishes by orthogonality. For the degree-three trial take the optimal degree-one polynomial times
$$
 \frac{T_2((2x-A-B)/(B-A))}{T_2((-2s-A-B)/(B-A))},\qquad T_2(y)=2y^2-1 .
$$
Therefore $e_5(s)\le \epsilon e_3(s)$ uniformly for $s\ge g$. Both errors kill the polynomial in (1). First impose a finite spectral cutoff and then take it away using the subtracted representation. Integrating the two positive errors gives (3). No quadrature of the unknown timelike spectrum is needed.

For $B-A=A+g$ the factor $\epsilon/(1-\epsilon)$ is $1/288$. At one quarter of that width it is $1/25920$. Successive shells with $A_0=0$ and $B_j=2A_j+g=A_{j+1}$ reach $(2^j-1)g$ after $j$ shells. Sum the positive error budgets. Light cuts enter separately. In the absence of a hard threshold the same argument works on a shell with $A>0$ using $g=0$ when the dispersion is subtracted at a positive point. The independently supplied $G$ is what controls the first shell down to zero.

Matched contacts shift $Q_3,Q_5,I$ identically. Even without them the difference $Q_5-Q_3$ and the residual $I-Q_3$ are contact-free. For the latter the interval is $[D,D/(1-\epsilon)]$ with $D=Q_5-Q_3$. Thus a finite signed linear combination of Euclidean responses fixes the size of the first omitted integral beyond the matched quadrature. To estimate the full integral one needs the subtraction data in the same prescription. With simultaneous absolute reading errors $\delta_i$, each quadrature error from noisy data is at most $\sum_i w_{n,i}\delta_i$, where $w_{n,i}$ are its positive weights. Use the covariance of shared readings for the contrast itself or propagate simultaneous bounds on its signed coefficients.

For a signed difference of two independently positive channels use (3) for each and subtract opposite interval endpoints. For an off-diagonal Hermitian response use polarization or bound the off-diagonal error by the geometric mean of the two diagonal upper errors via matrix positivity. Applying (3) directly to an arbitrary signed supertrace would be invalid.

### An optimal factor for a known weight

The uniform bound (3) can be tightened without adding a measurement. Let
$$
 \theta_g=e_5(g)/e_3(g)
$$
using just the error formula above on the known kernel $-1/(g+x)$. Then
$$
 \boxed{0\le I-Q_5\le\frac{\theta_g}{1-\theta_g}(Q_5-Q_3).}        \tag{3a}
$$
This coefficient is optimal if the only spectral restrictions are the lower edge and positivity. The quadrature weights and the source momenta are unchanged.

Here is a proof of the required monotonicity. Normalize $d\omega$ to a probability for this argument. Let $p_j$ be its monic polynomials and $J$ the Jacobi matrix of multiplication by $x$ in the orthonormal basis. Its diagonal entries are $a_j$ and its positive off-diagonal entries are $b_{j+1}$ between indices $j$ and $j+1$, starting at zero. Put
$$
 E_j(s)=\int\frac{p_j(x)^2}{p_j(-s)^2}\,\frac{d\omega(x)}{s+x}
       =\frac{1}{p_j(-s)}\int\frac{p_j(x)}{s+x}\,d\omega(x) .
$$
The second equality follows by subtracting $p_j(-s)$ in one numerator factor and using orthogonality. For $s+A>0$,
$$
 \frac{E_{j+1}(s)}{E_j(s)}
 =b_{j+1}^2\,
 [(s+J_{0:j})^{-1}]_{jj}
 [(s+J_{j+1:\infty})^{-1}]_{j+1,j+1}.                         \tag{3b}
$$
Here each $J$ with a subscript is the compression to the indicated consecutive indices. For the leading block its last diagonal resolvent is $-p_j(-s)/p_{j+1}(-s)$ by the determinant recursion. For the trailing block solve $(s+J)q=e_0$ in the last rows, obtaining $q_{j+1}/q_j=-b_{j+1}[(s+J_{j+1:\infty})^{-1}]_{j+1,j+1}$. These components are the resolvent integrals of the *orthonormal* polynomials. Multiplication by the monic norm ratio $b_{j+1}$ gives the ratio of the two monic integrals. This proves (3b). Both diagonal resolvents are positive and strictly decreasing by spectral positivity. Hence $e_5(s)/e_3(s)=E_3(s)/E_1(s)$ is largest at $s=g$. Integrating the positive errors gives (3a), with equality for an atom at the edge and arbitrarily close values for narrow packets there.

For example, use the dimensionless shell $[0,1]$ with $g=1$ and **uniform** weight. The two rules on $-1/(1+x)$ give $Q_3=-25/36$, $Q_5=-3743/5400$, while the integral is $-\log2$. Thus the sharp factor is
$$
 \frac{3743/5400-\log2}{25/36-3743/5400}
 =0.00074643\ldots .
$$
The uniform-weight example illustrates the gain. For the radial Higgs weight put $m=m_h^2$ and use the appropriate orthogonal polynomials. To compute the exact integral of the test kernel, for $s\ne m$ use
$$
 -\int_A^B\frac{x}{(x+m)(x+s)}\,dx
 =\frac{m\log[(B+m)/(A+m)]-s\log[(B+s)/(A+s)]}{s-m}.
$$
At $s=m$ take the continuous limit. The quantity $m$ here denotes squared mass. The weight-independent $1/288$ still applies on this relative shell width.

## 4. One more reading sharpens the complete pion–lepton loop

This section changes the measurement. Use [the pole-loop convention](https://github.com/arivero/physres2/blob/17557bfdcd07446f0cd05cf270afbf4916e4427b/results/pole-loops/README.md) with $u=2H^\dagger H/v^2$. Suppose the unresolved sector really has the determinant derivative
$$
 F(q)=\int_{g_d}^{\infty}\frac{d\mu(x)}{q+x},\qquad
 d\mu=\operatorname{tr}[E_X(dx)G_d],\qquad G_d=\partial_u X(u)|_1\succeq0.
$$
Now $x$ is internal squared mass, $q$ is Euclidean loop momentum squared, and $g_d$ is a lower bound for this charged response. Its measure counts slopes, not the squared matrix elements of the physical neutral source in (1). The sign follows from the additional positive vertex hypothesis. It cannot be inferred from unitarity of a Higgs self-energy. The value $F(q)$ requires either a matched resolvent measurement or a physical reconstruction of precisely that internal response. The finite-shell method of §3 applies with weight $w(q)=q$ and the **reversed** sign since $F$ has a plus dispersion kernel.

Put $\nu=2d_\mu\delta_{d_\mu}+2d_\tau\delta_{d_\tau}$ for the Dirac lepton subtraction, $d_\ell=m_\ell^2$. Let $\mu_0$ be the resolved scalar slope content, and suppose the two leading ultraviolet cancellations require the residual mass and first moment $R=\int d\mu>0$, $T=\int x\,d\mu$ by matching those of $\nu-\mu_0$. With $f_\infty(x)=x\log(x/x_0)$ for an arbitrary squared reference mass and $f_\Lambda(x)=-x\log(1+\Lambda^2/x)$, the remaining derivative with respect to $H^\dagger H$ is
$$
 I_\Lambda=\frac{1}{8\pi^2v^2}
       \left[\int f_\Lambda\,d(\mu_0-\nu)+\int f_\Lambda\,d\mu\right].
$$
Use the stated $f_\infty$ in the limit, assuming the logarithmic moments exist. Any independently specified matching terms must be added. In contrast with the shell bound this is a full momentum integral, which at infinite cutoff uses the two assumed ultraviolet cancellations.

### A sharp lower bound from one Stieltjes reading

Write $g=g_d>0$ only within this section. Put $m=T/R>g$, $z=F(q)/R$. Then
$$
 \frac1{q+m}\le z<\frac1{q+g},\qquad
 y=\frac{m-g}{1-(q+g)z}-q\ge m,\qquad
 p=\frac{y-m}{y-g}.
$$
If $m=g$ all mass must be at $g$. For $0\le q\le g$ at infinite cutoff,
$$
 \boxed{\quad \int f_\infty\,d\mu
        \ \ge\ R[p f_\infty(g)+(1-p) f_\infty(y)].\quad}        \tag{4}
$$
This strengthens the first-moment Jensen bound strictly whenever $z>1/(q+m)$. The right side increases with the spacelike reading at fixed moments. Thus a reading exceeding the value compatible with a chosen tolerance excludes finite loop cancellation under the stated assumptions. At $q=0$ the **same optimizer** works for every finite cutoff as well, replacing $f_\infty$ by $f_\Lambda$.

To prove this, divide the measure by $q+x$ and define $H_f(x)=(q+x)f(x)$. The divided measure has known moments
$$
 m_0=F(q),\qquad m_1=R-q m_0,\qquad m_2=T-q m_1 .
$$
For $f_\infty$,
$$
 H_f'''=(2x-q)/x^2>0,\qquad H_f''''=2(q-x)/x^3\le0 .
$$
A quadratic matching $H_f$ at $g$ and to first order at $y$ is a minorant, since the Hermite error has the sign of $(x-g)(x-y)^2 H_f'''$. Integrate it with the divided measure. The two-point response $R[p\delta_g+(1-p)\delta_y]$ exactly matches $R,T,F(q)$ by substitution and attains equality. This proves sharpness under these inputs. At finite $L=\Lambda^2>0$,
$$
 H_f'''(x)=
 \frac{L^2[(2L-3q)x-qL]}{x^2(x+L)^3}.
$$
This is positive and decreasing whenever $0\le q\le\min(g/2,L/3)$. For the derivative sign, multiply by $x^3(x+L)^4/L^2$, obtaining $-(2L-3q)x(4x+L)+qL(5x+2L)\le0$. Thus both (4) and the upper bound below hold in this finite-cutoff regime too.

### A sharp upper bound with a high-energy budget

If $U\ge\int x^2d\mu$ is known, set $m_3=U-qm_2$. Form
$$
 H=(m_{i+j})_{0\le i,j\le1},\qquad H_1=(m_{i+j+1})_{0\le i,j\le1}.
$$
A singular $H$ for feasible data forces a single mass. Otherwise take $y_1,y_2$ the two generalized eigenvalues of $(H_1,H)$ and let $a_1,a_2$ solve $\sum a_i=m_0$, $\sum a_i y_i=m_1$. Then
$$
 \boxed{\quad \int f\,d\mu\le\sum_{i=1}^2 a_i(q+y_i)f(y_i).\quad} \tag{5}
$$
Indeed $H_1-gH\succeq0$ for feasible data since increasing the last moment preserves this inequality. On linear polynomials with Gram $H$ let the operator of form $H_1$ act. It sends $1$ to $x$, so its spectral measure at $1$ has moments $m_0,\ldots,m_3$. The vector is cyclic, giving two distinct nodes in $[g,\infty)$ and positive weights. Interpolate $H_f$ by a cubic to first order at both nodes. The fourth derivative makes the interpolant a majorant. Its leading coefficient is a third divided difference and hence nonnegative, so increasing the last moment only increases its integral. The response $\sum_i a_i(q+y_i)\delta_{y_i}$ attains the upper bound including the budget $U$. No higher mixed source derivatives are constrained by this first-derivative model.

The extra ultraviolet information matters. For interior data having three positive atoms at distinct finite masses, insert weight $\eta/X$ at a very large squared mass $X$. Adjust the three old weights to keep $R,T,F(q)$ fixed. The adjustment is uniformly $O(\eta)$ because the matrix with rows $1,x,1/(x+q)$ on three distinct positive points is invertible. For small fixed $\eta$ positivity persists, but the infinite-cutoff integral grows by $\eta\log(X/x_0)+O(\eta)$. Extra finitely many distinct Stieltjes readings are treated by adding as many old adjustable masses, since clearing the denominators gives a polynomial interpolation system. Thus no general finite upper bound at infinite cutoff follows from the gap and those spacelike readings with just two ultraviolet constraints. This counterexample does not apply to a finite cutoff or boundary data forcing a unique measure.

## Scope of the two answers

A hard residual threshold converts finite matched spacelike data into a bound on a genuine radial Higgs shell in (2)–(3). A separate positive determinant hypothesis converts the two leading cancellations plus a single resolvent reading into the sharp lower bound (4), with (5) if a second-moment budget is available. The normalized Higgs derivative is what weights the candidate composite partners. Counting nearly equal pion and lepton masses, invoking confinement, or inserting a pure-glue pole in a theory with light matter supplies none of the required source and contact matching.
