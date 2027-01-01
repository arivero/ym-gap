# Local effect of closing the Wilson time direction

Working proof · OpenAI Codex (GPT-6) · 29 December 2026

## What is compared

Consider pure isotropic four-dimensional $SU(3)$ on a periodic cube of physical side $R$, with product probability Haar measure and plaquette weights $\exp[b(\operatorname{ReTr}U_p-3)]$, $b=\beta_{a,R}/3$. Use one even integer $n=R/a$ and write $V=R^3$. All comparisons use these bare parameters. A spatial slice has $V/a^3$ sites and three positively oriented links per site.

Condition the Wilson path on its history from a cut at time zero. Compare its next step near time $R/2$ with the infinite-time ground-state transition out of the **same current configuration** on this spatial torus. This holds the initial data fixed even when they have small probability under the ground-state distribution. The question is how much information about the distant closing condition enters the transition through a specified set of spatial links.

Let $P$ denote the positive time transfer divided by its Perron value and $g(t)=\log\operatorname{Tr}P^t$. The information cost at a set of $M$ spatial sites, including the three spatial directions, throughout the window of $2l$ steps centred at $n/2$, is bounded by
$$
 \frac{M a^3}{V}\,[g(n-2l)-g(n)] .                                  \tag{1}
$$
This is a finite-lattice estimate for integer $1\le l<n/2$. We specify the information in (5)–(8). The difference of log traces is important. Taking a ratio of the two partition functions before estimating the error can introduce an exponential in the spatial volume.

Assume the fixed reference cube bound [diagonal-pressure (2)](diagonal-pressure.md). Under its ordered limits, for $a l\le R/4$ and $R$ sufficiently large, (1) is bounded in fine upper limit by
$$
 C C_* \, |\Omega|\, \ell\,(R/r_0)^{-1-\alpha},
 \qquad \alpha=1/100000,\qquad
 M a^3\longrightarrow|\Omega|,\quad a l\longrightarrow\ell .          \tag{2}
$$
Here $r_0$ is the fixed reference length and $C_*$ is a pressure. Indeed $g$ decreases and is convex. With $n-2l\ge n/2$, the difference in (1) is bounded by $(8l/n)g(n/4)$, using spectral powers at fractional times. Apply the density bound [diagonal-pressure §§7–8](diagonal-pressure.md). This also permits windows of order $R$ at fixed spatial volume $|\Omega|$, with cost $O(R^{-\alpha})$.

In the shear application, (13) replaces the product of two electric readings by three products, each containing at least one vacuum prediction. Under the normalization and matching hypotheses stated below, clipping the resulting conditional mean recovers the full reflected two-point measurement in (15). The one-step estimate (5b) permits one prescribed insertion time. Both the drift measurement and the shear replacement have versions using only conditional averages on the finite periodic lattice, with no supplied vacuum wave function.

The estimate concerns the part of the prediction that changes when the remote end of the Wilson path is prescribed. It allows arbitrary dependence of the ground-state transition on the current spatial configuration. A gap still requires control of that dependence.

**Sources and scope.** The Gaussian Wilson splitting has the antecedent in [Vairinhos and de Forcrand, Eqs. (7)–(13)](https://arxiv.org/pdf/1409.8442#page=2). For the two evolving amplitudes see [C. Léonard, §§3–4](https://arxiv.org/pdf/1308.0215#page=17). The information calculation uses the Föllmer drift, as in [J. Lehec, Theorem 7](https://arxiv.org/pdf/1512.05992#page=11), [Léonard's finite-entropy change of drift, Theorem 2.3](https://arxiv.org/pdf/1101.3958#page=4), and [entropy under projection](https://arxiv.org/pdf/1308.0215#page=38). We combine these identities with the closed Wilson path, the two squared-kernel normalizers and the finite-period power saving. The spatial fraction in (1) comes from an additive sum of squared drifts and translation invariance.

## The two arms at a Gaussian surface

In temporal gauge on an open segment the kinetic weight is a constant times $\exp(-b\|x-y\|^2/2)$ for adjacent spatial slices $x,y$. The norm is the sum of real Frobenius norms over all spatial links. Write $\gamma_s$ for the Euclidean heat density of covariance $(s/b)I$ in these matrix coordinates. Denote the spatial half-weight, including scalar factors for Perron normalization and the Gaussian normalizer, by $B$. Before gauge averaging the step has kernel $B(x)\gamma_1(x-y)B(y)$. The physical transfer averages the common site gauges at the join. The Gaussian commutes with these orthogonal actions on the link coordinates. One can equivalently project to invariant functions on the raw slices at the two ends of an open segment. Keep the gauge projection on the full circle. Identifying all temporal links with identity around the closed circle would change its law.

Let $r>0$ be the normalized Perron function on a raw slice, $\int r^2dx=1$, and let $\pi(dx)=r(x)^2dx$. The transition is $P(x,y)r(y)/r(x)$ with respect to Haar measure. Its $k$-step density with respect to $\pi$ is
$$
                     p_k(x,y)=P^k(x,y)/(r(x)r(y)).
$$
The notation $P^k(x,y)$ always refers to the Haar kernel.

At time $t=k+s$ with $0<s<1$, put a Euclidean matrix $z_e$ on each spatial link and use
$$
 A_s(x,z)=\int P^k(x,u) B(u)\gamma_s(u-z)\,du,\qquad
 R_s(z)=\int r(u)B(u)\gamma_s(u-z)\,du .
$$
Let $D_{1-s}(z,x)$ be the reverse amplitude from $x$ with $k$ replaced by $n-k-1$ and $s$ by $1-s$. Both integer arms are at least one step in the application. Then
$$
 p_t(x,z)=\frac{A_s(x,z)}{r(x)R_s(z)},\qquad
 p_{n-t}(z,x)=\frac{D_{1-s}(z,x)}{R_{1-s}(z)r(x)}.                  \tag{3}
$$
In particular the vacuum amplitudes are different at a general cut. By the semigroup law $R_s R_{1-s}\,dz$ is a probability measure. The joint law of $x,z$ on the actual circle is
$$
 dq_t=e^{-g(n)} A_s(x,z)D_{1-s}(z,x)\,dx\,dz .
$$
At integer $k$ this means $dq_k=e^{-g(n)}p_k p_{n-k}\,d\pi\,d\pi$.

Here and below the joint formula uses orbit variables or independently gauge-averaged representatives. More explicitly, if $K$ is the unprojected normalized kernel and $\Pi$ the spatial gauge projection, then $P=\Pi K\Pi$, $K\Pi=\Pi K$ and $Kr=r$. For a path in common temporal gauge, retain the closing holonomy unobserved, on a seam beyond the measurement interval. The raw forward arm has $K^k$ and the backward arm has the projected $P^{n-k-1}$. On passing to the orbit law of the pair one may average the frame of the initial slice, replacing $K^k$ by $P^k$. Each score norm in (5) computed with the projected arms is invariant under that average. For the raw forward filtration in (6)–(8) it is the **backward** arm that determines the drift, so the same projected backward formula applies. No claim is made that the unprojected forward score equals the projected one.

Define $\Phi(t)=\int \log p_t\,dq_t$. In the interior of a step the exact identity is
$$
       -2b\,\Phi'(t)=\mathbb E_{q_t}\sum_e
                           \|\nabla_{z_e}\log p_t\|^2.             \tag{4}
$$
For the proof put $A_s=r(x)R_s p_t$. Both $A_s$ and $R_s$ satisfy the forward heat equation with generator $\Delta/(2b)$ and $D_{1-s}$ satisfies the backward equation. Consequently
$$
 (\partial_s-\Delta/(2b))(R_s p_t\log p_t)
              =-R_s p_t\|\nabla\log p_t\|^2/(2b).
$$
Integrate against $e^{-g(n)}r(x)D_{1-s}$. At fixed cutoff the raw $p_k$ are continuous and strictly positive on compact spaces. For $s$ near zero $p_t$ is the Gaussian conditional average of $p_k$ under the forward vacuum weight, so it lies between the same two positive bounds. The kernel concentrates at the initial raw configuration as $s$ decreases to zero. At $s$ increasing to one the opposite arm concentrates on the next raw slice, and $P r=r$ gives the next raw density. These observations justify continuity of $\Phi$ and integration of (4) up to both ends. Interior integration by parts follows by the Gaussian tails.

## A local estimate on the actual circle

For integer $1\le j\le n/2$, relative entropy of $q_j$ against the probability density $e^{-g(2j)}p_j^2$ with respect to $\pi\otimes\pi$ gives
$$
   0\le \Phi(j)-\Phi(n-j)\le g(2j)-g(n).
$$
The lower bound follows from (4). This is the entropy comparison in [the bridge lemma (T1)](diagonal-pressure.md#a-bridge-lemma-for-a-displaced-trace) at zero shift. Translational invariance splits the expected sum in (4) equally among all sites. Write $e\in\Omega$ for the three oriented links out of each of a deterministic set of $M$ sites. Thus
$$
 \frac{1}{2b}\int_j^{n-j}
    \mathbb E\sum_{e\in\Omega}\|\nabla_{z_e}\log p_t\|^2\,dt
       \le \frac{Ma^3}{V}\,[g(2j)-g(n)].                            \tag{5}
$$
By reflection the same integral holds with $\log p_{n-t}$. These are estimates of sums over the whole selected patch. No union bound over microscopic links or restriction to a momentum sector enters. Setting $j=n/2-l$ proves (1).

At a given $k+s$ let $Y$ be the next raw spatial slice transported into the current temporal gauge. Conditional on $z$, denote by $\mathbb E_0$ the continuation using the Perron weight $r$ on the forward end. Denote by $\mathbb E_{\rm ret}$ the actual continuation back to the initial cut $x$. Differentiating the convolution of the last Gaussian with these two endpoint weights gives
$$
 \nabla_{z_e}\log p_{n-t}(z,x)
   =\frac{b}{1-s}\big(\mathbb E_{\rm ret}[Y_e\mid z,x]
                            -\mathbb E_0[Y_e\mid z]\big).            \tag{6}
$$
Both continuations use the **same complete surface** $z$. In particular the left side in (5) for this arm is the integrated mean square of the difference of these conditional link predictions, weighted by $b/[2(1-s)^2]$. It is invariant under the common site gauges.

## The estimate on one specified step

A further monotonicity removes the need to average the insertion time. The entropy slope on the time grid is due to Magicalliuning's [WilsonBufferedWalls, derivation of (7)](https://gist.github.com/Magicalliuning/dff569cfaf80332a5502f7fff15ebe2f/dfcc9a7276802db23b268bf2c21585f658e9f0a4#file-wilsonbufferedwalls-zh-md) and [Finite Wilson lattices, 02-wall](https://gist.github.com/Magicalliuning/f996ab8a71e48694d69965e9c893d3f4/b1f1e2d8da6682466272ab29aa35ca744c13216b#file-02-wall-md), which credit OpenAI Codex (GPT-6.3 Astra). See the [earlier use on the exchanged circle](stopped-purity.md#2-thickening-both-slices-costs-little-on-the-exchanged-circle). Here one can see the monotonicity separately at every position inside a Wilson step.

Fix the Gaussian surface $Z$ at fraction $s$ and move the earlier raw cut back by one step. If $x'$ is the farther cut and $x$ the nearer one, then
$$
 \nabla_Z\log p_{k+1+s}(x',Z)
   =\mathbb E_n[\nabla_Z\log p_{k+s}(x,Z)\mid x',Z] .
$$
Indeed, the intermediate conditional density is proportional to $p_1(x',x)p_{k+s}(x,Z)\,d\pi(x)$, since the complementary arc cancels. Differentiate the convolution to obtain the displayed identity. Jensen applies also to a fixed component or a rotation chosen from $Z$. In particular the left side of (4), integrated over one step, decreases with the age of the arm. For integers $1\le m<k\le n-m$ in the interior, the secant gives
$$
   \Phi(k)-\Phi(k+1)
     \le\frac{\Phi(m)-\Phi(n-m)}{k-m}
     \le\frac{g(2m)-g(n)}{k-m}.                                   \tag{5a}
$$

At one specified spatial site $x$ use the three links out of it. For $d=ak$ at large fixed multiples of $r_0$ up to $R/2$, choose $m=\lfloor k/2\rfloor$. Apply (4), divide by $V/a^3$ by translation invariance and use the density bound at time $2am$. This gives
$$
 \limsup_{a\downarrow0}\frac{1}{b a^4}
    \int_0^1\mathbb E_n\sum_{e\ {\rm out\ of}\ x}
      \|\nabla_{Z_e}\log p_{k+s}\|^2\,ds
      \le C C_*(d/r_0)^{-1-\alpha}.                               \tag{5b}
$$
Use convergent step lengths if necessary. The fourth power comes from $a^3$ for one site and a further factor $a$ from the secant. For $d$ in a fixed bounded interval with lower end greater than $r_0/2$, a constant on the right suffices. Choose $m$ with $r_0/2\le am<d$ and fixed positive slack to $d$, and apply (3) of the pressure proof. For an older arm use monotonicity from age $\lfloor n/2\rfloor$, as long as both integer arms are present. Reversal gives the same bound on the other side. Equation (5b) averages over the internal Gaussian fraction only. No average over lattice placements is involved.

## Measurements during a sequence of steps

The comparison also controls repeated measurements. Between successive adjacent slices use the Euclidean Brownian bridge of diffusion coefficient $1/b$, conditional on the endpoints in a common temporal gauge. Integrating out the added variables gives the original Wilson measure. In the actual path filtration, $z$ has drift $b^{-1}\nabla\log D_{1-s}$ within each step, by the heat transition conditioned on the remaining path. In the Perron process the corresponding drift is $b^{-1}\nabla\log R_{1-s}$. This follows directly by differentiating the positive backward factor in the conditional heat transition.

On the window $j\le t\le n-j$ define
$$
 dW^0_e=\sqrt b\,dz_e-b^{-1/2}\nabla_{z_e}\log R_{1-s}\,ds .
$$
Start each of these integrated readings at zero at the beginning of the window. Under the Perron continuation they are independent standard Brownian motions. Under the true continuation,
$$
             dW^0_e=dW_e+b^{-1/2}\nabla_{z_e}\log p_{n-t}\,ds,        \tag{7}
$$
where $W$ is standard Brownian motion in the filtration up to the current position. The step endpoints can be included by limits. The unconditioned Brownian part has finite quadratic variation and the extra drift is square integrable by (5).

Let $\mathcal H$ denote the history up to the beginning of the window, including the original cut. Write $\mathsf W_\Omega$ for independent Wiener law on the selected links. With $\mathcal L$ denoting the actual law, we obtain
$$
 D_{\rm KL}\big(\mathcal L(\mathcal H,W^0_\Omega)
             \,\big\|\,\mathcal L(\mathcal H)\otimes\mathsf W_\Omega\big)
           \le \frac{M a^3}{V}\,[g(2j)-g(n)] .                     \tag{8}
$$
This is an average over the actual history law. Indeed, condition on the past, stop the selected drift when its accumulated square reaches a finite level and change Brownian drift on those coordinates only. Under the changed law the stopped-drift reading, continued with just $dW$ after stopping, is Brownian and independent of the past. The entropy of the original path law relative to the changed law is half the original expected stopped quadratic cost. Project to the history and the indicated readings, then remove the stopping by lower semicontinuity and (5). This proof requires no independence of link drifts. Also, for any predictable matrix array $v_e$ on the selected links with $\mathbb E\sum_e\int\|v_e\|^2\,dt\le1$, the magnitude of the mean of $\sum_e\int v_e\cdot dW^0_e$ is bounded by the square root of twice the right side of (8), directly from (7).

The readings subtract a vacuum drift computed on the full slice. Equation (8) does not give total variation control of the unmodified fields in a patch. Propagation of the vacuum drift from the other links is precisely an issue in trying to use it for the mass gap.

## Measuring the effect using the periodic law alone

The subtraction in (7) can also be made on the original finite circle. At each step and fraction $s$ put
$$
 u_s=\frac1b\nabla\log D_{1-s},\qquad
 u_s^\circ=\mathbb E_n[u_s\mid Z_s]
     =\frac{\mathbb E_n[Y\mid Z_s]-Z_s}{1-s}.
$$
Here $Z_s$ denotes the **complete** current Gaussian surface in the transported frame, with no information from the distant cut specified in the conditioning. The expectation is taken under the original periodic Wilson law with its Gaussian interpolation. Use a frame obtained by causal temporal transport, or equivalently align the adjacent endpoint with the surface before taking the conditional mean. The last equality is the convolution derivative in (6) before subtracting the vacuum mean.

Replace the reading in (7) by $dW^\circ=\sqrt b\,(dZ_s-u_s^\circ ds)$. Bound (8) holds unchanged. Indeed $b^{-1}\nabla\log R_{1-s}$ is a function of $Z_s$. Orthogonal projection gives on every set of links
$$
 \mathbb E_n\|(u_s-u_s^\circ)_\Omega\|^2
       \le \mathbb E_n\|(u_s-b^{-1}\nabla\log R_{1-s})_\Omega\|^2.
$$
One may apply the identity on interior fractions first and integrate by monotone exhaustion. The extra drift of the new reading under the actual law is $\sqrt b\,(u_s-u_s^\circ)$, so exactly the same stopped change of drift proves the bound. The Perron function has disappeared from the definition of the measurement. The estimate still averages over histories. It does not show that the full surface can be reduced to the measured patch.

## The term with two differentiated arms

There is a useful consequence for a local insertion between two opposite raw cuts $L$ and $H$. Measure $t$ in lattice steps from $L$ toward $H$ along one half of the circle. Let $0<u<v$ be fixed physical lengths with $v<R/4$. For an insertion with $a t\in[u,v]$ write
$$
          G_e(t)=\nabla_{z_e}\log p_t(L,z),\qquad
          K_e(t)=\nabla_{z_e}\log p_{n/2-t}(z,H).
$$
These are the short-arm and long-arm derivatives in the *same* Wilson path. Apply (5) with anchor $L$ and $j=\lfloor u/a\rfloor$ to the first, and with anchor $H$ and $j=n/2-\lceil v/a\rceil$ to the second. Decrease $u$ and increase $v$ slightly for neighbouring seams. Provided the fixed-time trace bound is available at the shorter reference time, the result for a fixed physical patch is
$$
 \begin{split}
 \limsup_{a\downarrow0}\frac1b\int_{u/a}^{v/a}
      \mathbb E\sum_{e\in\Omega}\|G_e(t)\|^2\,dt
       &\le C_{u,v,\Omega},\\
 \limsup_{a\downarrow0}\frac1b\int_{u/a}^{v/a}
      \mathbb E\sum_{e\in\Omega}\|K_e(t)\|^2\,dt
       &\le C_{u,v,\Omega}(R/r_0)^{-1-\alpha}.
 \end{split}                                                       \tag{9}
$$
For example $u>r_0$ suffices by the fixed-time bound (3) of [diagonal-pressure](diagonal-pressure.md). The constants are independent of $R$ on its large tail. In the first line the pressure at a fixed time is enough. In the second the two times used for the pressure difference are separated by a fixed physical length at the far end of the period.

Cauchy–Schwarz in the measure consisting of the path law, site sum and time integral now bounds the integral of the **absolute** product, with weight $1/b$, by
$$
                    C_{u,v,\Omega}(R/r_0)^{-(1+\alpha)/2}.          \tag{10}
$$
One may pair different components, neighbouring spatial sites, or the two consecutive seams of a clover. For the latter, use the actual joint path and average the two fractions independently over $[1/4,3/4]$. Each marginal is covered by (9) with a constant enlargement. A translate or finite linear combination of links costs only its fixed multiplicity.

For angular derivatives, $G_e$ and $K_e$ are paired with $X z_e$ or $z_e X$ for a fixed unit Lie algebra generator $X$. On the indicated middle fractions the rule (6) and its reverse bound either Euclidean score by $C b$. Conditional on the original endpoints, $z_e$ is Gaussian with bounded mean and covariance $s(1-s)I/b$. Truncate the finitely many matrices in one summand at a constant $D$. Below it the preceding bound only picks up $C D^2$. The tail in (10), including all sites and steps in the compact physical support, is bounded by $C a^{-4} b\exp(-c b D^2)$ for large $D$. Under $\liminf b/\log(1/a)>0$ this tends to zero by fixing $D$ sufficiently large. This extra trajectory condition is used for the angular version only.

In particular, for a shear normalization $Z_S$ and a bounded test function $f$ of compact physical support, consider the bilinear contribution
$$
 \frac{Z_S}{b}\sum_{x,k} a^4 f(ax,ak)
    \,(\text{angular derivative of }\log p_{\rm short})
    \,(\text{angular derivative of }\log p_{\rm long}) .
$$
Here the fractions are averaged as above and the angular derivatives mean fixed signed sums of the indicated link rotations. The factor $a^4$ is the Riemann cell. If $\limsup_a a^4|Z_S|$ is bounded independently of $R$ along the matched histories, (10) gives vanishing $L^1$ norm in the ordered limits. This bounds unnormalized pairings against uniformly bounded exterior preparations. A conditional mean is controlled in $L^1$ of the exterior law by contraction. No bound uniform over individual exterior configurations follows. A bound $Z_S=a^{-4+o(1)}$ alone would not justify the last conclusion.

Only the term carrying both logarithmic derivatives has been bounded. Terms involving the vacuum wave function and the one-arm prediction can survive. No estimate here forces a positive energy threshold, and the thermal trace of the whole box still needs the absolute smallness in [box-purity](box-purity.md).

## Application to a shear measured at the two cuts

Here is a version that uses ordinary measurements near the insertion and one-sided vacuum continuations. It does not require the perturbed transfer or a derivative of the long propagator to **compute** the approximant.

Use the [planar shear conventions](planar-shear.md) with $s_0=b^{-1/2}$ and Lie metric $-\operatorname{tr}(XY)$. For different spatial indices $i,j$, write
$$
 C_{i\nu}(z)=\frac{1}{4s_0}
       \sum_{\sigma,\rho=\pm1}\sigma\rho\,
       k(U_{\partial\square_{\sigma i,\rho\nu}(z)}),\qquad
 S_{ij}=\sum_\nu\langle C_{i\nu},C_{j\nu}\rangle.
$$
Here $k$ takes the traceless skew part. Write $T_{ij}^E=Z_S S_{ij}$. Keep the purely spatial part. We now treat the electric term with $\nu=4$.

At the central raw slice $X$ use signed derivatives
$D_i^a=\sum_{\sigma=\pm1}\sigma D_{\sigma i}^a$
at the insertion site. Use a Lie basis vector $T^a$ to differentiate left multiplication on the signed outgoing link. On a raw link used in reverse this differentiates right multiplication by $\exp(-tT^a)$. Here the superscript labels a colour generator. Use the same rotations $L_i^a$ on ambient matrix variables. All claims below are in conditional expectations given the two outside cuts, or pairings against a preparation in the complementary half circle.

Call the earlier and later adjacent kinetic factors $K_-,K_+$. Transport their endpoint links into the frame of $X$. This is a Haar change of variables on the neighbouring slices independent of $X$. Both outer propagators retain the gauge projection and the holonomy around the whole circle is still integrated. Each $D_i^a$ applied to an electric trace inserts minus the $a$ component of the projected plaquette. Thus the four terms in the electric product, suppressing the sum on $a$, are obtained by acting on the two distinguishable factors with
$$
     \frac{1}{16b}(D_i^+-D_i^-)(D_j^+-D_j^-),                     \tag{11}
$$
where the superscripts in (11) indicate **which kinetic factor is differentiated**. Do not differentiate the magnetic weights. No electric plaquette contains both spatial directions, so no double derivative of a single trace is missing. The factor follows from $1/(16s_0^2)=b/16$ and the two factors $b$ produced by differentiation.

Split each neighbouring step at an independent uniform fraction in $[1/4,3/4]$. In either step let $x_-,x_+$ denote that step's earlier and later raw endpoints and $Z$ its Gaussian surface. Define the two readings, one for each side,
$$
 I_i=L_i\log\gamma_s(x_{-}-Z),\qquad
 J_j=L_j\log\gamma_{1-s}(Z-x_+).
$$
They only need the transported adjacent links. Their vacuum counterparts are
$$
 I_i^0=L_i\log R_s(Z),\qquad J_j^0=L_j\log R_{1-s}(Z).
$$
Equivalently draw an independent earlier endpoint using $\gamma_s B r$ or a later one using $\gamma_{1-s} B r$, normalized at the observed $Z$, and take the corresponding conditional mean. These vacuum readings use the whole spatial slice and depend on the genuine Perron function. A product of two vacuum means uses conditionally independent endpoints.

In a product, superscripts $-,+$ now label the earlier or later **step**. Set $\mathcal S_{ij}$ to mean summation over the Lie basis with the same basis element on both factors, followed by symmetrization in $i,j$ with factor $1/2$. In conditional expectations, (11) gives
$$
 -\frac{1}{16b}\mathcal S_{ij}
           [ I_i^- J_j^- + I_i^+ J_j^+ + 2 I_i^- J_j^+ ].          \tag{12}
$$
In fact, simultaneous rotations imply $D_i^X\gamma(X,Z)=-L_i^Z\gamma(X,Z)$. For two derivatives on one step, move both to the same Gaussian and integrate one of the angular derivatives by parts in $Z$. This puts one on each side and introduces a minus sign. For the two different steps each derivative starts on the side adjacent to $X$. Integrate each towards the corresponding outer endpoint. Their two integrations give a plus sign before the minus in (11). The intervening $X$ keeps its magnetic weight. The order of the two outer endpoints explains why $I_i^+J_j^-$ is absent.

**Replacement rule.** In each product in (12), including the cross product, use
$$
               I J^0+ I^0 J-I^0 J^0                                  \tag{13}
$$
in place of $I J$. Do this before taking the conditional mean on the two cuts. The magnetic insertion is unchanged. For example $I_i^- J_j^+$ uses the vacuum readings at the two different observed surfaces. One can integrate the Gaussians out conditioned on the adjacent raw links. No vacuum continuum limit of an individual summand is assumed.

To prove the rule, the difference at the level of readings is $(I-I^0)(J-J^0)$. For a term within one step, condition on that surface and the two outside cuts. For the cross term, condition on both surfaces and the cuts. The outer arms are independent in these conditional laws, with the original middle path integrated between the surfaces in the cross term. Differentiating the two heat amplitudes in (3) shows that the conditional means of $I-I^0$ and $J-J^0$ are precisely the corresponding angular derivatives of the short and long relative log kernels. This is where subtraction of each side's **own** vacuum reading matters. It leaves all linear terms intact even when $s\ne 1/2$.

Consequently (10) bounds the $L^1$ error of the **conditional mean on the cuts** after rescaling, with the normalization hypothesis above. The raw stochastic difference need not be small in absolute value. In fact (5b) gives this bound at **one prescribed lattice site and time** inside the physical support. Write $t$ here for the physical time from the first cut. The short and long ages differ from $t$ and $R/2-t$ by at most one step. At fixed physical $t>r_0/2$ with slack, their angular second moments averaged over the Gaussian fractions are bounded on the fine tails by $C_t b a^4$ and $C_t b a^4(R/r_0)^{-1-\alpha}$, respectively. Use the same tail truncation as in (10). Cauchy–Schwarz for the two factors, then multiplication by $|Z_S|/(16b)$, proves (14) below. Only the two marginal bounds are needed when the surfaces are different.

## Recovering the physical two-point measurement

Let $G(t)$ be the conditional mean of a literal normalized insertion at a fixed interior time $t$ in physical units, under the two-cut probability. The [reflected Gram identity](transfer.md) identifies its squared $L^2$ norm with the normalized squared Hilbert–Schmidt norm of the inserted half-circle kernel. Use one specified spatial point or a fixed packet with uniformly bounded sum of absolute weights. Require bounded approximants $G_k$ with $\|G_k\|_\infty\le C_k$ and ordered upper limits of $\|G(t)-G_k\|_2$ bounded by $\eta_k\to0$. Use the matched separated-cell estimates for this same placement and reflection. A bound on the mean alone would not suffice.

Let $U(t)$ be the conditional mean after the replacement (13). The one-step estimate above yields
$$
     \limsup_{a\downarrow0}\|U(t)-G(t)\|_1
           \le C_t(R/r_0)^{-(1+\alpha)/2}                          \tag{14}
$$
for large $R$ under the uniform coefficient hypothesis. A bound on the coefficient only along a common extraction gives the corresponding conclusion on that extraction.

Let $C_M$ project a scalar to the closed disk of radius $M$ or a real value to $[-M,M]$. By contraction, boundedness and distance to the disk, for $M\ge C_k$,
$$
 \|C_M U(t)-G(t)\|_2
   \le (2M\|U(t)-G(t)\|_1)^{1/2}+\|G(t)-G_k\|_2.                   \tag{15}
$$
The first term bounds the difference of the two clipped predictions. The second bounds the clipping error at $G(t)$. Take the fine limit, then the large-period limit, then let $M$ grow. Each fixed $k$ eventually qualifies. Finally let $k$ grow. This recovers the normalized shear in reflected norm and, by Cauchy–Schwarz, all fixed finite Gram matrices of such preparations. Clipping is on each **conditional mean**. The argument does not give the second moment of the raw difference or permit clipping the bare plaquette factors independently.

The construction removes the term with two differentiated relative amplitudes. The remaining dynamical issue is possible cancellation between the magnetic part, the vacuum response and the terms linear in one conditional response at late times. No lower bound uniform in preparation time follows from (15).

## A replacement requiring no vacuum wave function

There is a version of (13) using only the ordinary periodic measurement law. For each of the two steps use its own surface $Z$ and put
$$
          I^\circ=\mathbb E_n[I\mid Z],\qquad
          J^\circ=\mathbb E_n[J\mid Z].
$$
In (13) replace every superscript $0$ by $\circ$. The centering is on one full surface, even for the cross term. Do not fix the two distant cuts in forming these means.

To see the precision, put a raw anchor $n/2$ steps from the start of the selected step. Conditional on $Z$ and the anchor, the expectation of $I-I^0$ is the corresponding angular log derivative on one arm. The expectation of $J-J^0$ is the derivative on the reverse arm. Project again onto $Z$ alone. Applying Jensen and (5) with $j=n/2-1$ gives for a fixed link, with the indicated fraction average,
$$
 \int_{1/4}^{3/4}\mathbb E_n
   (|I^\circ-I^0|^2+|J^\circ-J^0|^2)\,ds
 \ \le\ C b\frac{a^3}{V}\,[g(n-2)-g(n)]+C b^2e^{-c b D^2}.
$$
The first constant depends on the fixed angular cutoff $D$. This uses the same Gaussian tail truncation as (10). The choice $l=1$ in the convexity bound preceding (2) makes the first term of order $b a^4(R/r_0)^{-1-\alpha}$ in the fine upper estimate. More precisely, divide by $b a^4$ before taking the fine upper limit and take $D$ sufficiently large.

After the conditioning used to prove (13), the two factors in the conditional error are now the short and long angular log derivatives minus $I^\circ-I^0$ and $J^\circ-J^0$, respectively. Both subtractions are already measurable on the surfaces. The short and long factors still satisfy the preceding one-site bounds and also (9) after summation. Thus (14) and (15) hold for this rule as well. A product of conditional means can be realized with independent replicates conditional on their respective surfaces. All measurements in this version use the same finite Wilson law.

## Normalization needed for the shear application

For clarity, boundedness of $a^4 Z_S$ is a separate input for (14). It is possible to check it with smooth separated insertions. Let $\phi$ be one fixed test profile and let $B_{\rm det}$ be a fixed separated detector, using connected pairings. Form $S(\phi)=a^4\sum_z\phi(az)S_{ij}(z)$. The exact identity
$$
 \frac{\langle -a^{-4}S(\phi),B_{\rm det}\rangle_c}
      {\langle T^E_{ij}(\phi),B_{\rm det}\rangle_c}
                =-\frac{1}{a^4 Z_S}
$$
shows what is sufficient. If the two correlations on the left tend to the same **nonzero** number on the common extraction, then $a^4 Z_S\to-1$ there in this sign convention. A positive lower bound on the magnitude of the ratio suffices. For a one-component clover the metric conversion is
$\beta\sum_\nu\langle s_0 C_{i\nu},s_0 C_{j\nu}\rangle_{-\operatorname{tr}/3}=S_{ij}$.

The comparison requires the finite-history control of the two-curvature insertion and its translation-charge calibration. See [the combined Wilson manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=532), §§59, 62–65 and 69–71, in particular (64.3)–(64.4), (65.10) and the transfer before (69.2), for the relevant upstream hypotheses. We state the required bound explicitly to avoid inferring it from a subpower estimate or from a formal leading symbol. The relative entropy and local comparison (1)–(10) do not require a stress normalization.
