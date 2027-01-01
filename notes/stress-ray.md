# Testing the gap on two fixed time planes

**Research note · OpenAI Codex · 1 January 2027** · [PDF](stress-ray.pdf) · [Continuum stress criterion](stress-ladder.md) · [Measuring planes](wall-force.md)

Keep the positive Euclidean time separation $h$ fixed. Move one insertion out along a single spatial ray. A difference of two readings cancels the vacuum without a phase-dependent subtraction. At every spatial distance $r\ge4h$ this difference is nonnegative, and if the gap fails its weighted sum must grow at least logarithmically. The two time planes never have to move apart. This uses the stress shell representation and [DrEli7's one-scale criterion](https://github.com/DrEli7/yang-mills-lattice-notes/blob/3c7bd68de4dd276876aeb6a595fb544237a3de60/notes/stressrate.tex#L194-L279) with the hypotheses of [the continuum proof](stress-ladder.md).

**Earlier two-plane test.** [Nazeeh Abdul-Hadi, 19 December](https://github.com/nazeeh111/yang-mills-existence-mass-gap/blob/1d838cdec650b59ee19ecae79d3801788505bf37/paper/radial-stress.tex#L896-L976) already gives the same energy-density shell kernel and positivity, with a spatial average weighted by the eighth power of distance starting at four times the fixed time separation. The [compact averages in that paper](https://github.com/nazeeh111/yang-mills-existence-mass-gap/blob/1d838cdec650b59ee19ecae79d3801788505bf37/paper/radial-stress.tex#L1002-L1036) also cancel a constant by a change of scale. Here we use point readings at $r$ and $2r$, extract the gap dependence of their dyadic sum and realize products by positive readings at the Wilson boundaries.

## 1. The test

Let $Y=T_{44}^E$ denote the Euclidean energy density in the matched stress normalization. In a character phase with full physical gap $\Delta$ use

$$
 \begin{split}
      D_h(r)&=\langle Y(0,\mathbf0)
              [Y(h,r\mathbf e_1)-Y(h,2r\mathbf e_1)]\rangle,\\
      r_j&=4h\,2^j,\qquad
      A_m=\sum_{j=0}^m r_j^8 D_h(r_j).
 \end{split}                                                     \tag{1}
$$

There are constants $a,d>0$ and $C_h<\infty$ independent of the character such that, with $R=r_m$,

$$
    \boxed{\quad A_m\ge
             a\log\frac{\min(R,d/\Delta)}{h}-C_h .\quad}          \tag{2}
$$

Here $d/0=\infty$. A strictly positive gap gives a bounded sum. Thus $\liminf_{m\to\infty} A_m/m=0$ suffices for a gap, and so does finiteness of the infinite sum. If the constants are controlled and $A_m<a\log(R/h)-C_h$, then $\Delta\ge(d/h)\exp[-(A_m+C_h)/a]$. The logarithmic test needs no numerical value for these constants.

## 2. Why the sign holds

For $r=|\mathbf x|$ write $G_c(h,r)$ for the connected correlator. By [the shell formula](infrared.md#what-follows-from-the-stress-identities) it is a positive superposition over squared mass $s$ of

$$
 \begin{split}
  G_s(h,r)&=\int_{\mathbb R^3} e^{i\mathbf k\cdot\mathbf x}
       |\mathbf k|^4\frac{e^{-hE}}{2E}\,d^3k,\qquad
         E^2=|\mathbf k|^2+s,\\
  G_c(h,r)&=\int G_s(h,r)\,d\sigma(s).
 \end{split}
$$

The individual Fourier transforms need not be positive at every angle. Put $y=r^2+h^2$, $z=r^2/y$, $u=s/4$, and $I_j(y)=\int_0^\infty v^j e^{-yv-u/v}\,dv$. The scalar transform with $|\mathbf k|^4$ omitted is $2\pi I_0(y)$. Indeed insert $e^{-hE}/(2E)=\int_0^\infty t^{-1/2}e^{-tE^2-h^2/(4t)}dt/(2\sqrt\pi)$, integrate the Gaussian in $\mathbf k$ and set $v=1/(4t)$. The first identity also follows by differentiating twice in $h>0$, integrating by parts in $t$, and matching the decaying solution at $h=0$.

Apply the spatial Laplacian twice. This gives
$G_s/(2\pi)=16r^4 I_4-80r^2 I_3+60 I_2$. Integration by parts in $v$ gives $y I_j=j I_{j-1}+u I_{j-2}$ for $j\ge2$. Hence

$$
 \frac{G_s(h,r)}{2\pi}=(192z^2-240z+60) I_2
                     +(96z^2-80z)u I_1+16z^2 u^2 I_0 .           \tag{3}
$$

When $r\ge4h$, $16/17\le z\le1$. The three coefficients are positive and increasing. Between the two ends of this interval their ratios of maximum to minimum are at most $3,2,2$ respectively. In fact the last ratio is at most $(17/16)^2$. When $r$ doubles, the new value $y'$ satisfies $y'/y\ge65/17$. Scaling $v$ gives $I_j(y')\le(y/y')^{j+1} I_j(y)$. Each term on the right of (3) thus decreases by at least a factor two. Integrating the shell inequality yields

$$
             0\le \tfrac12 G_c(h,r)\le D_h(r)\le G_c(h,r)
                       \qquad (r\ge4h).                          \tag{4}
$$

There is no assumption about the sign of a Fourier transform before the continuum and matching limits.

## 3. Spectral content of the sum

Uniformly at $r\ge4h$ the same formula gives

$$
  c r^{-6}\,\mathbf1_{r\sqrt s\le1}
       \le G_s(h,r)\le C r^{-6} e^{-c' r\sqrt s}.
$$

For the lower bound keep the $I_2$ term and $1\le yv\le2$. For the upper bound keep half of $yv$ in the exponential and use $yv/2+u/v\ge\sqrt{2yu}$, absorbing the remaining polynomial in $yu$ into a smaller exponential rate. Consequently

$$
 c\int_{[0,(8h)^{-2}]}\frac{d\sigma(s)}{s+R^{-2}}
   \ \le\ A_m\ \le\
 C\int_{[0,\infty)}\frac{e^{-c' h\sqrt s}}{s+R^{-2}}\,d\sigma(s). \tag{5}
$$

Indeed the largest retained dyadic radius below both $R$ and $1/\sqrt s$ supplies the lower bound. On the right sum $r_j^2 e^{-c'r_j\sqrt s}$ geometrically below $1/\sqrt s$ and by exponential decay above it. Keep half the exponential for padding. All high-mass integrals are bounded uniformly by the polynomial shell growth. For a common strictly positive gap the support stays uniformly away from zero, so the upper bound is uniform in $m$ and the phase.

For the other direction the [one-scale inequality](stress-ladder.md) gives $J_q(t)\ge c_q$ when $t\le d_q/(2\Delta)$, with $q>\max(4,K)$ for the uniform point-form growth order $K$. Use

$$
 \begin{split}
 J_q(t)&=t^{8-2q}\int_0^t x^{2q-1}
         [G_c(x,0)-2G_c(2x,0)+G_c(3x,0)]\,dx\\
       &\le C_q t^2\int (1+t^2s)^{3-q}d\sigma(s).
 \end{split}
$$

The upper bound follows by radial momentum integration, changing energy to $v=tE$, and bounding $\int_0^1 w^{2q-1}e^{-wv}(1-e^{-wv})^2dw$ by $C_q(1+v)^{-2q}$. Integrate from $h$ to $R$ with $dt/t$. The right kernel is at most $C_q/(s+R^{-2})$ by extending the lower limit to zero, using both the $R^2$ and $1/s$ bounds. For $s>(8h)^{-2}$ retain the lower limit and extend the upper to infinity, giving $C_q s^{-1}(1+h^2s)^{4-q}$. The high-mass integral converges uniformly because the point growth bound implies $\sigma([0,S])\le C S^{K-3}$ for $S\ge1$ by integrating over $\sqrt S/2\le|\mathbf k|\le\sqrt S$ and using the squared vacuum norm below $2\sqrt S$. This proves (2) with $d=d_q/2$ by (5).

As an independent check, the padded static response at spatial momentum of length $k=1/R$ is

$$
   \frac{2}{k^4}\int_h^\infty\widetilde G_c(t,\mathbf k)\,dt
           =\int \frac{e^{-h\sqrt{s+R^{-2}}}}{s+R^{-2}}d\sigma(s).
$$

It has a finite limit exactly when the infinite sum in (1) is finite. Thus the growth in (2) tests a static fourth-order coefficient with just two time planes and no integration out to infinite time. Here $\widetilde G_c$ is defined by inverse Fourier integration against $d^3k$ without additional factors. In particular

$$
          \Delta>0
       \quad\Longleftrightarrow\quad
          \int_{[0,\infty)} e^{-h\sqrt s}\,\frac{d\sigma(s)}s<\infty .
$$

This criterion uses the total energy density. Controlling the trace alone would leave the spin-two part untested. For comparison see [Procházka and Zwicky, Sections 2.3–2.4](https://arxiv.org/pdf/1703.01239#page=10) on the fourth moment of the trace with its own convergence hypotheses. A constant positive density in $ds$ at the lower end gives logarithmic order in both measurements. A null-shell atom gives order $R^2$.

## 4. A reflected square on the same pair of slices

For a directly matched phase the sum (1) can be used as it stands. A second version also keeps the intermediate measurements positive. Use spatial reflection $\Theta_1$ in the first axis and the even tensor component $Y=T_{44}^E$. On its positive side put

$$
 \begin{split}
 U(x)&=Y(-h/2,x\mathbf e_1)+Y(h/2,x\mathbf e_1),\\
 L_j&=U(r_j/2)-U(3r_j/2),\\
 B_m&=1+\sum_{j=0}^m r_j^8(\Theta_1 L_j)L_j .
 \end{split}                                                      \tag{6}
$$

The single-phase reading is

$$
 \langle(\Theta_1 L_j)L_j\rangle
   =2\sum_{t\in\{0,h\}}[G_c(t,r_j)-2G_c(t,2r_j)+G_c(t,3r_j)] .
$$

At $t=0$ take the limit from positive times at fixed $r>0$. Smoothness at separated points and the uniform exponential tail of (3) justify this step. In (4) the factor one half can in fact be replaced by $7/10$, since the three bounds on the ratios in (3) are $3(17/65)^3$, $2(17/65)^2$ and $(17/16)^2(17/65)$, all below $3/10$. Thus the bracket is at least $2G_c(t,r_j)/5$ and at most $2G_c(t,r_j)$. Equations (2) and (5) remain valid with changed constants for $\langle B_m\rangle-1$.

## 5. Two boundary planes suffice for a general sum of reflected squares

This construction also applies to the positive ladder of [the continuum proof](stress-ladder.md) and to separated products of either experiment. It uses the two **reflection boundaries** in the periodic regulator. For (6) these are perpendicular to the two time slices carrying the physical readings.

Let $\Theta$ reflect about the two opposite site planes of any one coordinate axis of an even Wilson torus. Denote by $\mathcal W$ the site vectors and links tangent to these planes. Use the actual nearest-neighbor Wilson and fundamental-vector path of [the plane estimate](wall-force.md), with common variables and the two finite interfaces before taking any limit. Assume each endpoint has bounded matched representatives which are reflection covariant. For a finite sum of squares in the sense of reflection positivity write

$$
       \mathcal B_i=1+\sum_\nu c_\nu(\Theta M_{i,\nu})M_{i,\nu},
                \qquad c_\nu\ge0,\quad i=0,1.                     \tag{7}
$$

Every $M_{i,\nu}$ is supported strictly in the positive half at the given endpoint. Products of such sums again have form (7), with the full product of positive-side factors in each $M_{i,\nu}$. For (6) with $\ell$ replicas, translate along the second spatial direction, with offsets far enough apart for disjoint supports. At fixed $m,\ell$ the period and grid can be chosen to keep all centers and opposite images separated, using $h$ an even multiple of an admitted grid. Choose the fixed approximation fine enough to keep all representatives inside their assigned half.

The halves are independent given $\mathcal W$ since every bond and plaquette lies in a single closed half. Reflection fixes the conditioning data and interchanges the halves. In the endpoint laws $\mathbb P_i$ set

$$
        a_{i,\nu}(w)=\mathbb E_i[M_{i,\nu}\mid\mathcal W=w],
        \qquad Z_i(w)=1+\sum_\nu c_\nu |a_{i,\nu}(w)|^2 .
$$

The strip integral on one half supplies versions at arbitrary wall data. With the complex conjugation included in $\Theta$ one has the exact identity

$$
                     \mathbb E_i Z_i=\mathbb E_i\mathcal B_i .     \tag{8}
$$

For a product, condition the entire positive arm of each monomial at once. Multiplying separately conditioned factors within one arm would discard their conditional correlations.

For the segment from the frozen side to the larger group, choose one bond tangent to a fixed reflection plane and measure its vector defect. Use $Z_0$ when that defect is at most $B^{-1/2}$ and $Z_1$ otherwise, where $B$ is the large Wilson scale of [the plane comparison](wall-force.md). Call this one parameter-independent function $Z$. At the frozen end $\kappa\asymp B$ the mean-defect bound gives wrong-choice probability $O(B^{-1/2})$. At the other interface $\kappa=O(1)$ the single-vector conditional density is bounded against uniform sphere measure and the cap probability vanishes. At fixed approximation, box placements, $m$ and $\ell$, both $Z_i$ are uniformly bounded. Thus $\mathbb E_i Z-\mathbb E_i\mathcal B_i$ tends to zero at each endpoint. Throughout the path $Z\ge1$ **pointwise**. This changes the intermediate experiment. It does not assert that the original reflected reading equals $\mathbb E_t Z$ at intermediate parameters.

For the upward coordinate $t$ let the unnormalized log weight have derivative $\mathcal V X$ with $\mathcal V$ the spacetime site count. At finite comparison,

$$
 \partial_t\frac{\log\mathbb E_t Z}{\ell}
    =\mathcal V\operatorname{Cov}_t
      \left(X_{\mathcal W},\frac{Z}{\ell\mathbb E_t Z}\right),
 \qquad X_{\mathcal W}=\mathbb E_t[X\mid\mathcal W] .              \tag{9}
$$

Only the conditional force on the two reflection boundaries enters this identity. It follows by differentiating the law first. The endpoint conditional functions remain fixed. The same [integrated variance estimate](wall-force.md#1-statement) applies for every $m,\ell$ by coordinate symmetry of the unmarked path.

## 6. Consequence for upward induction

Use the mesh limit before the period and representative limits, at fixed physical positions and fixed $m,\ell$. The required inputs include matched products of separated insertions. For the pure Wilson history, [Corollary 29.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=326) includes the coordinate ties. For any one fixed real cluster polynomial $F$ on the grid, subtract [equation (33.1)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=336) applied to $F$ from the estimate applied to $F+1$ at the same two distant translations. In the difference of the errors, translation invariance leaves twice the single-cluster error. For another rank and its matched interface require the corresponding inputs.

Only after matching, take the tangential separations and then $\ell$ to infinity. By phase clustering and the compact full-support character law of [the continuum proof](stress-ladder.md), the endpoint scalar in (9) tends to $\log(\max_\alpha\langle B_m\rangle_\alpha)$. A common positive gap keeps this bounded at the input. Failure of a common gap at the output gives at least $\log m+O(1)$ by (2). Equivalently, if every phase had a positive gap, each would satisfy the strict one-scale criterion at some length, giving a finite subcover by continuity.

It suffices that the ordered upper limits of the integral of the positive part of (9) be $o(\log m)$ on an unbounded sequence. For example, suppose

$$
    \operatorname{Cov}_t\left(X_{\mathcal W},\frac{Z}{\ell\mathbb E_t Z}\right)
           \le C_m(1+\kappa)\operatorname{Var}_t X_{\mathcal W},
             \qquad C_m=o(\log m)
$$

uniformly in the other limits. The dyadic power saving of the plane estimate gives the stated cost. This is a sufficient condition on a marked response. It remains to derive such control in the interacting law.
