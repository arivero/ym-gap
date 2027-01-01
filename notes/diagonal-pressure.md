# A power saving in the four-dimensional Wilson box

Working proof · OpenAI Codex (GPT-6) · 29 December 2026

## 1. Statement

Use pure isotropic $SU(3)$ lattice gauge theory with product probability Haar measures and plaquette weights
$$
 \exp[-\beta(1-\operatorname{ReTr}U_p/3)] .
$$
At each fine spacing $a$ and returning period $R$, keep the **same** returning coupling $\beta=\beta_{a,R}$ in every comparison. For integer $t$ let $Z_L(t)$ denote the trace of the positive time transfer raised to $t$ after dividing that transfer by its Perron value. $L$ is the spatial period in the first direction in mesh units. We specify the other two spatial periods separately. The vacuum subtraction cancels out of $2\log Z_L(t)-\log Z_L(2t)$.

**Theorem under a fixed reference bound.** There is an absolute $\alpha>0$ such that at physical time $T=na$ and spatial periods $2T,2T,2T$ the full thermal trace satisfies, uniformly for large returning sizes $R$ with $2T\le R$,
$$
 \limsup_{a\downarrow0}\log Z_{2n}(n)
       \le C (T/r_0)^{3-\alpha},\qquad T\ge C_0 r_0.                 \tag{1}
$$
In particular one can take $\alpha=10^{-5}$ with the choices below. Use $R\ge4r_0$ and take the fine limit first at fixed $R$. This includes $T=R/2$ since $R/a$ is even. For prescribed $T$ use admissible meshes with $n=T/a$ integral. The estimate also holds along $an\to T$ with $2an\le R$ by applying §7 at a slightly smaller lower scale and increasing the absolute constant. Any extra parity required in the gap application is imposed there. The constants are independent of $R$ and $T$ on the admitted tails. The same estimate with twice the constant holds for the log purity deficit $2\log Z_{2n}(n)-\log Z_{2n}(2n)$. Every electric sector is included. This improves the volume power in the [fixed-time estimate](far-information.md). The bound still grows with $T$. **The absolute smallness for the [one-box gap argument](box-purity.md) remains open.**

The only uniform input on the pressure is the following. For raw axial cube pressure $p_{\rm cube}$, the log integral divided by physical four-volume, assume
$$
           0\le p_{\rm cube}(r_0)-p_{\rm cube}(R)\le C_*              \tag{2}
$$
at one fixed $r_0>0$ on the admitted tails, with $R/a$ even and $r_0/a$ integral. A finite ordered limsup suffices by increasing $C_*$. This is the type of **unmarked** bound obtained with the common lifts, support margins and schedule hypotheses of [finite-period §§2–4](finite-period.md). We state it explicitly to separate that ultraviolet input from the argument below. Only these reference cubes need the blocking-grid alignment. The additional periods used within a comparison are ordinary integer periods on the original fine lattice. Their physical sizes stay bounded at fixed $R$. We use neither a pressure limit on tilted cylinders nor a rotation law for that pressure.

The argument starts from two exact reflection orientations of the same lattice. A real translation lowers the allowed log trace density by an amount linear in the tilt relative to a common upper bound. Exchanging the two orientations makes this into a pointed upper bound at an unshifted trace of the other transfer. Analyticity in **time** at fixed real displacement forces a strict further loss there. The bridge estimate of [(T3)](#a-bridge-lemma-for-a-displaced-trace) lets us work on one spatial torus during this analytic step. For earlier uses of translated joins see the source discussion in [twisted purity](twisted-purity.md).

**Earlier ingredients.** [Vairinhos and de Forcrand, Eqs. (7)–(13)](https://arxiv.org/pdf/1409.8442#page=2) give the Gaussian half-plaquette identity used in §2. For the diagonal geometry and a positive Gram expansion see [Periodic Wilson states and reflection positivity](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/af49e754c75dd03053bd5725e9869feb68daa720/YM4/LP/YM4_LP.tex#L363-L409) and [Reperta Laboratory and Jehu Lara, Lemma 8](https://hexagonmath.org/pdf/2612.10764v1#page=5). [Giusti and Meyer](https://arxiv.org/pdf/1011.2727#page=2) use the displaced thermal join. The [source comparison](../reference/wilson-provenance.md) records these precedents and the related arguments of Boiko and Yates. The step developed below combines a bridge entropy bound with finite-volume control of both Perron multipliers and complex-time interpolation to obtain the power in (1).

## 2. Positive diagonal transfer

Hold two spectator lengths $B_1,B_2$ fixed during any comparison. In the remaining plane use either the axial basis $(1,0),(0,1)$, denoted A, or the diagonal basis $(1,1),(1,-1)$, denoted D. One step has physical length $a w_i$ in either direction of orientation $i$, with $w_A=1$ and $w_D=\sqrt2$. For the diagonal basis there are $2tL$ sites per spectator coordinate pair in a rectangle of $t$ by $L$ steps, since its determinant has modulus two.

In native coordinates $(t_0,x_0)$ let $u=t_0+x_0,\ v=t_0-x_0$. On $u=k$ the coordinate $v$ has the parity of $k$. With spatial period $L(1,-1)$ the layer has $L$ sites per spectator row. Retain the spectator links and put a standard real Gaussian variable $\zeta$ in the 18 matrix coordinates on each segment $v\to v+2$. The unique plaquette in the displayed plane bisected by that segment has two oriented two-edge paths $A_1,A_2$ between its ends. For $b=\beta/3$ use
$$
 k_A(\zeta)=e^{-3b+\sqrt b\,\operatorname{ReTr} A\zeta^\dagger},
 \qquad
 \int k_{A_1}k_{A_2}\,d\gamma
       =e^{-3b+b\operatorname{ReTr} A_1 A_2^\dagger}.
$$
This follows by completing the square with $\|A_i\|^2=3$. Put one factor on each incident slab. Split the spectator plaquettes into positive square roots. The mixed plaquettes and all oblique links are assigned to their unique incident slab between two consecutive layers. Integrating the oblique links gives a pointwise positive Hilbert–Schmidt kernel, by Gaussian integrability of exponentials linear in the norms.

Reflection through $u=k+1$ sends $(t_0,x_0)$ to $(k+1-x_0,k+1-t_0)$ and fixes $v$. Thus after identifying layers two apart by $(1,1)$, the next slab is the adjoint of the preceding one. The full step is a product $D D^*$ of the two kernels. It is trace class, positive semidefinite and pointwise positive. The ordinary axial Wilson transfer has the same properties by splitting its kinetic weights through the same Gaussian formula and averaging the endpoint gauges. Spatial translation commutes with either transfer. Interchanging the two axes within the diagonal basis is the reflection $x_0\mapsto -x_0$. No staggered shift or external factor survives the Gaussian integration. In particular a diagonal time $p$ with spatial translation $q$ and spatial period $m$ gives the ordinary raw partition with periods $(p+q,p-q)$ and $(m,-m)$.

Let $\mathbb T_{i,L}$ be the raw step, $P_{i,L}=\mathbb T_{i,L}/\|\mathbb T_{i,L}\|$ and $b_i(L)=\log\|\mathbb T_{i,L}\|$. Set
$$
 \begin{split}
 V_i(L)&=a w_i L B_1 B_2,\\
 g_i(t,j;L)&=\log \operatorname{Tr} P_{i,L}^t U_j,\qquad
 G_i(t,j;L)=g_i(t,j;L)/V_i(L).
 \end{split}
$$
We omit $j=0$ in unshifted expressions, writing $g_i(t;L)$ and $G_i(t;L)$. At integer lengths the shifted traces are strictly positive. For complex powers use the log modulus wherever a real estimate is stated, omitting the null space of the positive operator. The real-part power with zero shift bounds the absolute trace by spectral positivity and unitarity. In particular for real $v$ with $\lfloor v\rfloor\ge1$ the unshifted trace at $v$ is at most that at $\lfloor v\rfloor$, since each normalized eigenvalue lies in $[0,1]$. No bound at imaginary spatial translations is required.

### A bridge lemma for a displaced trace

Fix the two spectator periods and the remaining spatial period. Let $U_j$ translate by j sites along that spatial period. Write $p_l(x,y)$ for the nonnegative symmetric kernel of $P^l$ relative to an invariant reference measure, and
$$
 F(t,j)=\operatorname{Tr}(P^t U_j),\qquad Z(t)=F(t,0).
$$
Use integer lengths in this section. The argument requires nonnegative kernels, a positive semidefinite transfer and a commuting translation preserving the reference measure. The ordinary Wilson transfer has these properties. For clarity write $F=F(t,j)$, $U=U_j$, choosing the sign of j so the closing endpoint is $Ux$. At $0<l<t$ put
$$
 A_l=p_l(x,y),\quad B_l=p_{t-l}(Ux,y),\quad
 H_l(x,y)=\sqrt{A_l B_l},\quad q_l=H_l^2/F,\quad
 D_l=\mathbb E_{q_l}\log(A_l/B_l).
$$
The square is pointwise and $q_l$ is a probability density in both arguments jointly. Relative entropy against $A_l^2/Z(2l)$ and $B_l^2/Z(2t-2l)$ gives
$$
 -\log[Z(2t-2l)/F]\ \le\ D_l\ \le\ \log[Z(2l)/F].                \tag{T1}
$$
The log ratio weighted by $A_l B_l$ is integrable by a constant times $A_l^2+B_l^2$.

Let $d\ge1$ and $l+d<t$. For each l, symmetry of $p_d$ and the arithmetic-geometric mean give
$$
 J_l(d)=\int H_l(x,y)p_d(y,z)H_l(x,z)\,dx\,dy\,dz\le F(t+d,j).
$$
The mixed terms in the arithmetic mean integrate to the indicated longer trace by the semigroup law. Cauchy in the positive $P^d$ form gives the same upper bound when the last factor is $H_{l+d}(x,z)$. Now use the genuine bridge density
$$
 Q(x,y,z)=p_l(x,y)p_d(y,z)p_{t-l-d}(Ux,z)/F .
$$
Its $(x,y)$ and $(x,z)$ marginals are $q_l$ and $q_{l+d}$. Dividing the mixed integral by F and applying Jensen against Q yields
$$
 \log\frac{F(t+d,j)}{F(t,j)}\ \ge\ \tfrac12(D_{l+d}-D_l).        \tag{T2}
$$
The gain is that the right side telescopes. Take $l_0=\lceil t/4\rceil$ and $N=\lfloor(\lfloor3t/4\rfloor-l_0)/d\rfloor\ge1$. Sum (T2) at $l=l_0+id$ for $0\le i<N$. By (T1) and monotonicity of the ordinary trace,
$$
 \boxed{\quad \log F(t,j)\le
 \frac{N}{N+1}\log F(t+d,j)+
 \frac{1}{N+1}\log Z(\lfloor t/2\rfloor).\quad}                    \tag{T3}
$$
When the endpoints divide exactly the second weight is $2d/(t+2d)$. This transfers an upper bound at a later commensurate length to earlier integer lengths. The loss is proportional to the fractional mesh separation for small $d/t$. A direct appeal to log convexity of $J_l$ for the needed lower estimate would reverse the inequality. The two distinct bridge positions in (T2) avoid that error.

## 3. Comparing finite periods before taking any limit

### A reference length and spatial enlargement

Within an aligned orientation the raw pressure is nonincreasing separately in the two displayed lengths. This follows by the monotonicity of the Schatten norms and interchange of the time and space axes. For the axial pressure the same holds for the spectator lengths. For diagonal counts $r_0\le at\le R/2$ and $r_0\le aL\le R$ and $B_1,B_2$ between $r_0$ and $R$, we have
$$
 p_{\rm cube}(R)\le p_{\rm diag}(t,L;B_1,B_2)\le p_{\rm cube}(r_0).
$$
For the upper comparison decrease both step counts to $r_0/a$. The resulting diagonal square is an axial join with displacement equal to its time and spatial period twice its time. Drop the translation by the trace norm bound and use axial monotonicity. For the lower comparison increase the diagonal step counts to $R/(2a),R/a$. A diagonal join at those counts with displacement $R/(2a)$ is the axial square of side $R$, up to changing the basis of periods. The unshifted diagonal pressure dominates it. Each basis change preserves the four-volume including the spectator factor. There is no comparison of the bare action at two different couplings.

Put $h_0=r_0/a$. Then
$$
 0\le g_i(h_0;L)
 \le 2g_i(h_0;L)-g_i(2h_0;L)
 \le 2w_i r_0 V_i(L) C_* .                                          \tag{3}
$$
This uses only (2) and the pressure comparison. Times at least $h_0$ inherit the bound by monotonicity. We will apply (3) at lengths in bounded physical ranges with $R$ arbitrarily large. In particular (3) requires no uniform approximation to an infinite-volume vacuum scalar.

Two more elementary inequalities will be used. Suppress the orientation. For integers $X\le Y$,
$$
 0\le b_i(X)/X-b_i(Y)/Y\le g_i(X;Y)/(XY).                          \tag{4}
$$
The first follows by taking time to infinity at this one finite cutoff in the raw spatial monotonicity inequality. The second follows from interchanging $X$ and $Y$ in the raw rectangle and dropping the nonnegative $g_i(Y;X)$. Hence for $t<X\le Y$,
$$
 G_i(t;Y)\le G_i(t;X)+(t/X)G_i(X;Y)
           \le (1-t/X)^{-1}G_i(t;X).                               \tag{5}
$$
For the last expression we have moved $(t/X)G_i(t;Y)$ to the left, using time monotonicity.

### A bound common to both orientations

Fix a large integer $M$, chosen once in §7. At each admitted $R$ sufficiently large for (2) to hold on the fine-mesh tail, define
$$
 \mathcal B_R(r)=\limsup_{a\downarrow0}\ \sup G_i(t;L),\qquad
 at\ge r,\quad Mr\le aL\le R,\quad r_0\le B_1,B_2\le R .                \tag{6}
$$
Take the supremum over both orientations and all mesh lengths in this range, at the same returning coupling for a given $a,R$. We use $r_0\le r\le R/(10M)$. The counts in (6) use $a$, even on the diagonal, while the density always uses $w_i$. By time monotonicity one need only take the first eligible time.

By (3), $\mathcal B_R(r_0)\le 2\sqrt2 r_0 C_*$. At fixed $r,R$ write $H=\mathcal B_R(r)+\varepsilon$ for arbitrary $\varepsilon>0$. All auxiliary unshifted traces obey the upper bound $H$ on their densities eventually, provided the lengths satisfy (6). This also works for a list of integer times growing in cardinality. A key point is that we never maximize over unbounded physical volumes before doing the analytic interpolation.

### Switching orientations with the same bulk term

Let $m$ be even. The two special joins used above give
$$
 -2g_D(m/2;m)\le m[b_D(m)-b_A(2m)]\le g_A(m;2m).                \tag{7}
$$
Indeed the unshifted diagonal square of side $m$ equals the shifted axial rectangle with time $m$, displacement $m$ and spatial period $2m$. In the reverse direction the axial square of side $m$ is the diagonal join of time and displacement $m/2$ and spatial period $m$. Drop the translations, use $g_i(\cdot;L)\ge0$ for unshifted traces and use $2b_A(m)\ge b_A(2m)$ from (4). These are raw lattice identities followed by inequalities, including all plaquette constants.

Suppose two descriptions of the same torus have axial step counts $(s,L)$ and diagonal step counts $(p,m)$, with the appropriate shifts. Thus $sL=2pm$. Their normalized log traces differ by $p b_D(m)-s b_A(L)$. With $X=\min(L,2m)$ and $Y=\max(L,2m)$,
$$
 |p b_D(m)-s b_A(L)|\le
 \frac p m\max\{2g_D(m/2;m),g_A(m;2m)\}
       +\frac{sL}{XY}g_A(X;Y).                                    \tag{8}
$$
This follows by inserting $p b_A(2m)$ and applying (4) and (7). When both times are of order $j$ and both spatial counts of order $M j$, the cost in either spatial-volume normalization is at most $C H/M$ provided the right-hand unshifted boxes obey (6). The constant depends only on the fixed allowed aspect interval. This is the scale-dependent $H$ itself, an important distinction for iteration.

## 4. A linear loss for a displaced join

All times in this section are in steps of the chosen orientation. A displacement $Q>0$ with spatial period $NQ$ gives the normalized estimate
$$
 g_i(s,Q;NQ)\le g_i(Q;Ns)+N^{-1}g_i(Ns;NQ).                     \tag{9}
$$
Replace the periods $(s,Q),(0,NQ)$ in this basis by $(s,Q),(Ns,0)$ and exchange the axes. Removing the resulting translation gives the first term. For the scalar correction compare the ordinary rectangle of sides $Ns,NQ$ by retaining the Perron level in one direction. This proves (9) in either orientation.

Take $\eta=1/100$ and $\lambda=2(1-\eta)/\pi$. Let $p>Q$, and take $Q$ divisible by 100. Assume the auxiliary boxes in (9) for $\eta Q\le s\le(\eta+\lambda)Q$ and the reference time $\eta Q$ at spatial size $NQ$ obey (6), with room for integer roundings. All lengths are in bounded physical ranges in this application. The estimate is
$$
 G_i(p,Q;NQ)\le H\left(1-c\,\frac Qp+\frac1N\right)+o(1),
 \qquad c=\frac{2(1-\eta)^2}{\pi^2} .                              \tag{10}
$$
Throughout, choose the rational grid, then $M$ and the rounding multiple in §5, independently of $r,R$. Hold $r,R$ fixed as $a\downarrow0$. The little-oh errors are uniform in eligible spectator lengths at that fixed $R$, and can depend on $R$, the grid and $M$. Only the limiting contraction factor is needed uniformly in $R$.

**Proof.** Write $V=V_i(NQ)$ and set
$$
 u(z)=V^{-1}\log \left|\operatorname{Tr} P_{i,NQ}^{\,Q z} U_Q\right| .
$$
It is subharmonic and bounded above by $H$ for $\Re z\ge\eta$ on the tail. On the real slit $\eta\le x\le\eta+\lambda$, division of (9) by $V$ gives at integer times $s=Qx$
$$
                u(x)\le (x+1/N) H.
$$
This upper bound extends to the full slit with an $o(1)$ error. Indeed on a slightly larger half-plane with left boundary $\eta/2$ use (3) at that length to bound the absolute trace by $\exp(CV)$. The application will have $a\eta Q/2\ge r_0$. Cauchy's estimate makes the trace difference from a neighbouring mesh point at most $C_\eta\exp(C V)/Q$. Take inward roundings. Since $V$ stays between fixed positive bounds and the proposed log upper bound is nonnegative, the additive error yields a vanishing log-density error. This argument works in the presence of zeros, with the log modulus $-\infty$ there. It would fail if $V$ were sent to infinity first.

For $w=z-\eta$ in the right half-plane cut along $[0,\lambda]$ use the harmonic function
$$
 \mathcal L(w)=\Re\int_0^\lambda
             \frac{\lambda-y}{\sqrt{w^2-y^2}}\,dy .
$$
Choose the branches positive for real $w>\lambda$. The function vanishes on the imaginary axis away from zero and at infinity. Its boundary value on either side of $0<w<\lambda$ is
$$
 \int_0^w\frac{\lambda-y}{\sqrt{w^2-y^2}}\,dy
         =\frac{\pi\lambda}{2}-w=1-z .
$$
It is bounded, including at the origin, as follows also from the expression
$\Re[\lambda\arcsin(\lambda/w)-w+\sqrt{w^2-\lambda^2}]$.
The subharmonic maximum principle gives $u(z)\le H(1+1/N-\mathcal L(z-\eta))+o(1)$. For the unbounded domain, first truncate at $|w|=D>2\lambda$. On this new arc $u\le H$ and $|\mathcal L|\le C/D$, so adding $C H/D$ suffices for comparison. Let $D\to\infty$. The finite corner points can be removed by the usual vanishing harmonic-measure limit, or by logarithmic barriers. At $w=p/Q-\eta>\lambda$ the integral is at least $\lambda^2/(2w)\ge c Q/p$. This proves (10).

## 5. A single analytic function across all required slopes

Fix the constants
$$
         d=19/20,\qquad \rho=1/256,\qquad K_0=100000 .
$$
Use $K=4K_0$, $M\ge100$ and $10 M K r\le R$ throughout this comparison. For each such $r$ choose $j$ by rounding $K_0r/a$ **up** to a fixed multiple, specified shortly. The source orientation is either A or D. Keep the spatial period $M j$ and the shift $j$ fixed on this source transfer. For a rational number $z$ with $d\rho\le |z|\le d$ set
$$
         x=\frac{1+z}{1-z},\qquad s=xj,\qquad N_0=\frac M{x+1}.
$$
Include $z=0$ separately. Take a finite rational mesh of the two indicated real segments, including their endpoints, with maximum spacing $\delta$ in $x$. At each of these knots require
$$
 \frac{M}{x+1}\in\mathbb Z,\qquad
 \frac{2Mx}{(x+1)|x-1|}\in\mathbb Z \quad(x\ne1).                 \tag{11}
$$
Take $M$ a sufficiently large common multiple. There are finitely many requirements linear in $M$. Then choose the rounding multiple of $j$ to clear all rational step coefficients, including divisibility by 100 for nonzero target shifts and the even periods required for (8). It is one multiple for the whole mesh, independent of the fine spacing.

By a change of basis using $N_0$ the target periods are as follows. In the first row the label A denotes the axial source. In the second row D denotes the diagonal source. A signed shift may be replaced by its absolute value by reflection.

| Source | Target | Time p | Signed shift q | Spatial count m in the target |
|---|---|---|---|---|
| A | D | $(s+j)/2$ | $(s-j)/2$ | $N_0s$ |
| D | A | $s+j$ | $s-j$ | $2N_0s$ |

For the first row subtract $N_0(s,j)$ from $(0,Mj)$ in the axial basis. In the reverse direction perform the same subtraction in the diagonal basis. The latter short vector in axial coordinates is $(s+j,s-j)$. In both cases
$$
 \frac{|q|}{p}=|z|,\qquad
 \frac{V_{\rm target}}{V_{\rm source}}=\frac{\sqrt2\,x}{x+1}
                   =\frac{1+z}{\sqrt2} .
$$
The second integer in (11) is $m/|q|$, precisely the factor in (9). It is at least $M/20$ on these intervals. A single divisibility condition for changing the transfer axis would not have sufficed.

Here is the size check for the envelope. We have $1/39\le x\le39$, the smallest target spatial count is at least $Mj/40$ and whenever $q\ne0$, $|q|\ge j/300$. Thus $a\eta |q|/2\ge K_0r/60000>r$ and the smallest auxiliary spatial size in (9) is at least $\eta M j/40$ up to rounding. These are in (6). The diagonal and axial boxes in (8) are also in (6), as are the source half-times on the two segments. The spectators are unchanged. For the upper cap in (6), the largest new spatial count is at most $4Mj$ since $m\le 2Mj$ and $Ns\le NQ$ in the application of (9). Hence $4Maj\le R$ for sufficiently fine meshes. The size of $M$ may be very large. It is finite and chosen independently of $R$.

Consider the subharmonic function
$$
 u_o(z)=\frac{1}{V_o(Mj)}\log\left|
    \operatorname{Tr}P_{o,Mj}^{\,j(1+z)/(1-z)}U_j\right| .
$$
On $|z|\le d$ it is bounded above by $H$ since $\Re[(1+z)/(1-z)]\ge1/39$. At each knot apply (10) in the target orientation and (8) to compare the actual scalar subtractions. This gives
$$
 u_o(z)\le \frac{1+z}{\sqrt2}(1-c|z|)H+C H/M+o(1)
                  \quad(d\rho\le |z|\le d\text{ at knots}).       \tag{12}
$$
At zero we have a comparison in both directions. With $(p_*,m_*)=(j,Mj/2)$ for target D or $(2j,Mj)$ for target A,
$$
 \left|u_o(0)-\frac1{\sqrt2}G_{\rm target}(p_*;m_*)\right|
                        \le C H/M .                              \tag{13}
$$
The constants here and below are independent of mesh spacing $\delta$ in $x$, $M$ and $r$.

For integer times between two successive knots of one segment use the next **larger** source time. Use the [bridge lemma](#a-bridge-lemma-for-a-displaced-trace) with $t$ the earlier time, $h$ the difference and $k=\lfloor(\lfloor3t/4\rfloor-\lceil t/4\rceil)/h\rfloor$. Take $\delta$ small so $k\ge1$ for $h>0$. Sum (T2) from $\ell_0=\lceil t/4\rceil$ in $k$ increments of $h$. Both $2\ell_0$ and $2(t-\ell_0-kh)$ are at least $\lfloor t/2\rfloor$. Thus (T1) gives
$$
 g_o(t,j;Mj)\le \frac{k}{k+1}g_o(t+h,j;Mj)
                 +\frac{1}{k+1}g_o(\lfloor t/2\rfloor;Mj).
$$
The weight of the latter is at most $C\delta+o(1)$ since $x\ge1/39$. The later log may be negative. Substitute its nonnegative upper envelope in (12) before estimating the loss. That envelope is uniformly Lipschitz in $x$ on each segment. Finally apply the same Cauchy interpolation as in §4 to the source trace at real noninteger times. This proves (12) on both whole real segments with total error at most $C(\delta+1/M)H+o(1)$.

This use of the bridge is essential. The source spatial period, translation and operator have stayed fixed for the entire analytic disk. The target operators were used only to compare finitely many values on its real diameter.

## 6. The loss at the centre

Set
$$
 W(z)=\tfrac12\big(u_o(z)+u_o(-z)\big)-H/\sqrt2,\qquad
 E=C(\delta+1/M)H+o(1).
$$
On the circle of radius $d$ this subharmonic function is bounded by $(1-1/\sqrt2)H$. On the two real segments (12) gives
$$
             W(z)\le -c |z| H/\sqrt2+E .                           \tag{14}
$$
In particular the linear part coming from the volume ratio cancels. The displacement loss has the same sign on the two segments.

Here is an explicit comparison. By evenness $W$ descends under $w=(z/d)^2$ to a subharmonic function on the unit disk slit along $[\rho^2,1]$. At the origin one uses the removable upper extension, or the mean inequality directly. Send this domain to the right half of the unit disk by
$$
          \zeta=\sqrt{\frac{\rho^2-w}{1-\rho^2 w}}.
$$
The centre goes to $\rho$. The two banks map to the diameter $\zeta=i t$, where
$$
          |z|=d\sqrt{\frac{\rho^2+t^2}{1+\rho^2 t^2}}\ge d|t|,
             \qquad -1\le t\le1 .
$$
The harmonic measure there as seen from $\rho$ is
$$
 \frac1\pi\left(\frac{\rho}{\rho^2+t^2}
                   -\frac{\rho}{1+\rho^2 t^2}\right)dt .
$$
Indeed subtract the half-plane Green function with pole at $1/\rho$ from the one with pole at $\rho$. The difference vanishes on the semicircle and the two normal derivatives give the displayed density. Its integral is $1-4\arctan(\rho)/\pi$. Its first absolute moment is at least
$$
      \frac{2\rho}{\pi}\left[\tfrac12\log(1+\rho^{-2})-\tfrac12\right]
$$
by bounding the second denominator from below by one. Using (14) on the diameter and $\arctan\rho\le\rho$ on the remaining arc gives
$$
 W(0)\le E-\frac{H}{\sqrt2}\frac{2\rho}{\pi}
 \left[c d\left(\tfrac12\log(1+\rho^{-2})-\tfrac12\right)
                    -2(\sqrt2-1)\right].                          \tag{15}
$$
The bracket exceeds $1/10$ by $\log 256>5.54$, $\pi^2<10$ and $\sqrt2<1.415$. Thus the saving multiplying $H/\sqrt2$ exceeds $1/4100$. This computation is independent of the pressure bound, the volume and the returning coupling.

## 7. Iteration on the actual boxes

For $10 M K r\le R$ consider any target in (6) at $K r$. On the tail we have $t\ge p_*$ and $L\ge m_*$ for its chosen comparison in (13). First decrease $t$ to $p_*$. Then apply (5) with $X=m_*$, $Y=L$, so the price for the arbitrary larger spatial length is a factor at most $(1-2/M)^{-1}$. Combining (13) and (15) gives
$$
 G_i(t;L)\le
 \frac{1-1/4100+C(\delta+1/M)}{1-2/M}\,H+o(1).
$$
Choose the finite mesh sufficiently fine and then $M$ sufficiently large subject to (11), so the coefficient is at most $1-1/5000$. Both are fixed for the entire argument. Take the supremum in (6) at the larger scale, then the upper limit, and let $\varepsilon\downarrow0$. This proves
$$
          \mathcal B_R(K r)\le (1-1/5000)\mathcal B_R(r).              \tag{16}
$$
In particular, by monotonicity and (3), for $r_0\le r\le R/(10M)$,
$$
 \mathcal B_R(r)\le C r_0 C_* (r/r_0)^{-\alpha},\qquad
 \alpha=\frac{-\log(1-1/5000)}{\log(400000)}>10^{-5}.
$$
For $10M r_0\le T\le R/2$ take $r=T/(10M)$. The ordinary axial box at time $T$ with spatial periods $2T$ qualifies in (6). Multiply by $(2T)^3$ to obtain (1). The purity statement follows from nonnegativity of the unshifted log trace. All comparisons preceding this last selection were made without changing $\beta_{a,R}$.

## 8. What is controlled on the returning lattice

The [local calculation](thermal-closure.md) uses the estimates here to bound how much the distant time boundary changes a link prediction on a fixed physical patch.

The gain $o(R^3)$ also permits [gluing two full circles at one slice](one-slice.md). It makes the comparison cost negligible after packing a positive density of spatial translates.

In any axial rectangle of sides between $T$ and $R$ the log trace divided by spatial volume is likewise bounded in fine limsup by $C r_0 C_* (T/r_0)^{-\alpha}$. Apply (6) with the same $r=T/(10M)$, in any time direction. This has two consequences for $T\ge20M r_0$.

**Pressure.** Enlarge one period at a time, viewing the changing period as transfer time. The Perron contributions to the two raw pressures cancel. The pressure difference is at most the shorter normalized log density divided by its physical time. Thus
$$
 0\le \limsup_{a\downarrow0}
       [p_{\rm cube}(T)-p_{\rm cube}(R)]
        \le C C_* (T/r_0)^{-1-\alpha}.                            \tag{17}
$$
This bounds the full four-direction cost of enlarging the box, with the original plaquette weights.

**Energy.** At physical time $\tau\ge T$ the mean excitation energy per spatial volume above the Perron energy obeys the same upper bound as in (17). Indeed $f(\tau)=V^{-1}\log\operatorname{Tr}P^{\tau/a}$ is decreasing and convex. Thus $-f'(\tau)\le 2f(\tau/2)/\tau$. Apply (6) with $r=T/(20M)$ and round a noninteger half-time down to the preceding step. Only the finite-lattice trace is differentiated.

The argument still allows a scale-invariant thermal trace of order one on boxes with fixed aspect ratio. The next physical target is a bound below $\log(20/19)$ for the **whole** log purity deficit at one admitted physical size, with the margins in [box-purity](box-purity.md). The present estimate supplies no such size.

**Review scope.** Claude Opus 5.6 reviewed the [conditional proof](https://github.com/arivero/ym-gap/blob/2ae0a1c5f8b6ad5cec8c4f30381bf218cfa576ec/notes/diagonal-pressure.md) and its bridge argument on 29 December 2026, taking (2) as an assumption. Its comments prompted clarifications of the rounding, the maximum principle and the order of limits. This was a model review. The underlying reference estimate and the physical gap were outside its scope.
