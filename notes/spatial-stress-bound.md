# A uniform positive loss for spatial preparations of the Wilson stress

**Working calculation · Astra 6.3**

The question is whether the physical loss stays positive at large depths. We prove a lower bound with a fixed positive constant for a whole space of preparations. It allows arbitrary spatial extent, arbitrary spatial Fourier coefficients down to zero momentum, and arbitrarily many finer levels of the same Wilson hierarchy. A second bound applies to each late reading in proportion to its squared projection on that space. The constants come from the **translation-normalized Wilson stress** and its ultraviolet normalization.

Write $H$ here for physical energy and put $B_h=1-e^{-2hH}$. Let $v_b$ be the reflected Hilbert vector of the total energy density at time $b$ minus that at $3b$, at the spatial origin. Keep the same gauge theory and period sequence at all placements. For $h=a_{m_0}$ let $\mathcal V_h$ be the closed span of all spatial translations of $v_b$ for $b=a_m$, $m\ge m_0$. Write $\Pi_h$ for the orthogonal projection onto that span. On sufficiently fine allowed grids we obtain

$$
 \boxed{\quad
     \langle v,B_h v\rangle\ge(3/4-o_h(1))\|v\|^2
                         \quad (v\in\mathcal V_h),\qquad
     \langle w,B_h w\rangle\ge(2/3-o_h(1))\|\Pi_h w\|^2
                         \quad (\text{all }w).
       \quad}                                                     \tag{1}
$$

The errors tend to zero as the **fixed physical grid** is chosen finer. They are independent of the number of preparations and the spatial coefficients. The second constant pays for possible cancellation with the orthogonal part of $w$.

For any finite combination on the first line the mean square of its actual antipodal Wilson predictor drops by at least the indicated fraction upon moving the left boundary out by $h$, also if the right boundary is moved out by $h$ at the same time. For the late measurement $w_j=e^{-jhH}v_h$ the second line gives

$$
       1-\frac{e_{j+1}}{e_j}
             \ge (2/3-o_h(1))\frac{\|\Pi_h w_j\|^2}{e_j} .         \tag{2}
$$

This is a physical bound on **every** $j$ at one chosen $h$. The right side can be measured by spatial Gram matrices of the specified preparations. The remaining objective is a depth-independent positive captured fraction, or another family that supplies it. We do not assume one in proving (1).

## 1. The invariant mass intensity of the Wilson reading

Use the [stress shell law](infrared.md#what-follows-from-the-stress-identities) in the unselected hierarchy, with $p=|\mathbf p|$ and $E=\sqrt{p^2+s}$. Write $\sigma$ for the phase average. With the Fourier constants absorbed in $\sigma$,

$$
     d\mu=p^4\thinspace d^3\mathbf p\thinspace d\sigma(s)/(2E),\qquad
           v_b(E)=e^{-bE}(1-e^{-2bE})
$$

in the cyclic representation $L^2(\mu)$. The ground vectors have been removed by the time difference. The Wilson normalization fixes a positive asymptotic intensity,

$$
       \boxed{\qquad
             \Lambda^{-2} d\sigma(\Lambda^2 s)
                 \ \longrightarrow\ c_T\thinspace ds,\qquad
                  c_T=\frac{\dim\mathfrak g}{960\pi^5}
                      =\frac{1}{120\pi^5}\quad(SU(3)).
              \qquad}                                             \tag{3}
$$

The arrow is vague convergence on $[0,\infty)$, with the left measure on a set $I$ given by $\sigma(\Lambda^2 I)/\Lambda^2$. No density of the actual invariant mass measure is required.

Here is its derivation. Use [the stress comparison (65.10)][stress] and [the measured word limit of Theorem 71.1][ope] of the November construction, with their common strengthened prescription as in [the trace-pair calculation](trace-pair.md#inputs-beyond-the-energy-density-argument). Equivalently use [Proposition 92.1(1) and its proof][spectral] on the measured tensor components with (65.10). The leading measured stress is the free curvature stress, with the coefficient of the scalar correction tending to zero. At spatial zero and unit time separation the two-form covariance in the real free basis is diagonal with entries $\pm1/\pi^2$ per color. Each of the six squares in $T_{44}^0$ has coefficient $\pm1/2$. Its two cross contractions give $1/(2\pi^4)$ per square and color. Thus for the centered two-point function $C(t)$,

$$
                      t^8 C(t)\longrightarrow
                                  3\dim\mathfrak g/\pi^4 .
$$

The fixed ground contribution is irrelevant to this asymptotic. The normalization is for the total local tensor and includes its translation Ward coefficient.

In the shell formula

$$
 C(t)=2\pi\int_0^\infty e^{-tE}
                           \int (E^2-s)_+^{5/2}\thinspace d\sigma(s)\thinspace dE .
$$

Restrict $E$ to $[2\Lambda,3\Lambda]$ at $t=1/\Lambda$ to obtain $\sigma([0,\Lambda^2])\le C'\Lambda^2$ for $\Lambda\ge1$. Local finiteness handles smaller intervals. Hence the scaled measures in (3) have uniformly bounded mass on compact sets and a common linear growth bound. Along a vaguely converging subsequence use $t=u/\Lambda$ at every $u>0$ and pass to the integral by exponential domination. The limit measure must give $3\dim\mathfrak g/(\pi^4 u^8)$ in the last display. Laplace uniqueness determines the continuous inner expression at every $E$. Integrating that expression as a function of $E^2$ against $e^{-z E^2}\thinspace d(E^2)$ gives $\Gamma(7/2)z^{-7/2}\int e^{-zs}d\sigma_{\rm lim}(s)$, determining the limit measure too. For $c_T ds$ the original integral equals $2880\pi c_T/u^8$. This proves (3).

## 2. Positive constants uniform in momentum

For $b>0$, $p\ge0$ and $l=1,2,3$ define

$$
        I_l(b,p)=\int e^{-2bE}(1-e^{-2bE})^l
                                      \frac{d\sigma(s)}{2E}.
$$

Use the continuous limit at $E=0$. In particular the factor $p^4$ common to the spatial densities has been removed. Uniformly in **all** spatial momenta as $b\downarrow0$,

$$
       b e^{2bp} I_l(b,p)
              =\frac{c_T}{2(l+1)}
                       e^{2bp}\negthinspace \left[1-(1-e^{-2bp})^{l+1}\right]+o(1).
                                                                    \tag{4}
$$

For bounded $x=bp$, substitute $s=b^{-2}z$, $u=bE=\sqrt{x^2+z}$. The integrand in the scaled measure is
$e^{-2(u-x)}(1-e^{-2u})^l/(2u)$, continuous down to $u=0$ and exponentially decreasing in $\sqrt z$ on every bounded $x$ range. Use (3) and its common growth bound. Convergence is uniform on compact $x$ sets by taking any convergent sequence of $x$ values. With $ds/(2E)=dE$ in the constant-intensity law, direct integration gives the right side.

For $x\to\infty$ use $\Lambda^2=p/b$ in (3). With $s=(p/b)z$ we have

$$
         2b(E-p)=\frac{2z}{\sqrt{1+z/x}+1},\qquad
                    p/E=(1+z/x)^{-1/2}.
$$

The scaled integrand tends to $e^{-z}/2$, uniformly on compact $z$ sets. For $x\ge1$ it is bounded by $e^{-2(\sqrt{1+z}-1)}/2$. Thus the left side tends to $c_T/2$ and so does the explicit right side. This proves uniformity even for momenta increasing faster than the inverse padding.

The three leading expressions in (4) are bounded above and bounded away from zero. Writing $y=1-e^{-2bp}$, the limiting ratios are

$$
     \frac{I_3}{I_2}=\frac34\thinspace \frac{1-y^4}{1-y^3}+o(1)
                                  \ge3/4-o(1),\qquad
     \frac{I_1}{I_2}=\frac32\thinspace \frac{1-y^2}{1-y^3}+o(1)
                                  \le3/2+o(1).
$$

The factor $1-e^{-2bE}$ is the loss at step $b$. For $b\le h$ replacing it by $B_h$ can only improve both inequalities in the required directions. In particular every spatial superposition on one of these levels has a positive loss. This estimate includes momenta arbitrarily close to zero. Restricting to $p\ge p_0>0$ is unnecessary.

## 3. Combining all finer preparations

In each spatial fibre use the unit vectors $u_b=v_b/\sqrt{I_2(b,p)}$ with inner product given by $d\sigma/(2E)$. All statements are needed only at almost every $\mathbf p$. For $a<b\le h$ and $L=I,B_h,B_h^{-1}$ as positive forms,

$$
                      |\langle u_a,L u_b\rangle_p|
                                \le C\sqrt{a/b} .                 \tag{5}
$$

To check the largest unnormalized entry, cancel the factor $1-e^{-2bE}$ against the denominator of $B_h^{-1}$ by monotonicity. Since $1-e^{-2aE}\le 1-e^{-2bE}$ it remains to bound

$$
         \int e^{-b(E-p)}(1-e^{-2bE})\thinspace \frac{d\sigma}{2E}
                                      \le C/b .
$$

Use $1-e^{-2bE}\le2(1-e^{-bE})$ and (4) at $b/2$ with $l=1$. The removed factor $e^{-(a+b)p}$ is restored before normalization, and (4) with $l=2$ proves (5). This calculation uses the nonnegative radial functions before allowing arbitrary complex coefficients.

On the November grid the successive ratios $a_{m-1}/a_m=L_m$ tend to infinity. Put $\theta_h=\sup_{m>m_0}L_m^{-1/2}$. The off-diagonal row sums in each of the three matrices are at most $2C\theta_h/(1-\theta_h)=o_h(1)$. Their quadratic forms differ from the diagonal forms by at most this times the squared coefficient norm, by $2|xy|\le |x|^2+|y|^2$. The ordinary Gram has diagonal one. Use the other two diagonal bounds in §2 and divide by the ordinary Gram bound. This proves

$$
       \langle v,B_h v\rangle\ge (3/4-o_h(1))\|v\|^2,\qquad
       \|B_h^{-1/2}v\|^2\le(3/2+o_h(1))\|v\|^2
                              \quad (v\in\mathcal V_h).
$$

All finite spatial coefficients are allowed. Integration in momentum and closedness of the inverse square root extend the bounds to the closure. For arbitrary $w$,

$$
               |\langle v,w\rangle|^2
                   \le \|B_h^{-1/2}v\|^2 \langle w,B_h w\rangle .
$$

This is valid also with a vacuum component in $w$ by orthogonality. Take the supremum over unit $v$ in the span to finish (1).

## 4. Use on the actual Wilson histories

A finite combination translates the same stress difference at each finer level chosen. Put all the resulting sources strictly inside the positive half of the Wilson torus. Choose the grid placements first, then the fine mesh. In the ordered limits the antipodal squared norm is the reflected norm of $v$ by [the two-slice identity](transfer.md#the-finite-operator). The squared prediction norm after moving just the left end out by $h$ is bounded above by the norm obtained at the shifted antipodes $-h,R/2-h$. This is $\|e^{-hH}v\|^2$ in the limit. Moving the right end out as well only decreases the norm further. Hence the direct constant in (1) is a lower bound for the actual lost fraction on every such preparation of nonzero norm. The [bounded matching](directional.md#the-nested-experiment) applies at each finite list using the corresponding cell sizes, with its level removed after both physical limits. No derivative or uniform bound on the unconditioned literal variance enters.

For (2), a finite family $u_1,\ldots,u_n$ uses the lower bound $b^{\ast}G^+ b$ on the squared projection with $G_{il}=\langle u_i,u_l\rangle$ and $b_i=\langle u_i,w_j\rangle$ at fixed depth $j$. Use the limiting Gram, or remove zero directions before inversion. These are all separated physical pairings. The supremum over finite families gives exactly the squared projection. For one preparation scale $h$ and its **whole spatial orbit** the captured square is

$$
       \int_{\mathbb R^3} p^4
            \frac{\left|\int e^{-jhE}v_h(E)^2\thinspace d\sigma/(2E)\right|^2}
                 {I_2(h,p)}\thinspace d^3\mathbf p .
$$

Indeed the span of spatial exponentials is dense for the finite spatial measure of $v_h$ by uniqueness of Fourier transforms. The allowed grids suffice by continuity. The additional finer scales can only increase the captured square.

In particular any positive lower bound on the captured fraction along an unbounded sequence would give a positive physical rate, since the ratio $e_{j+1}/e_j$ tends to $e^{-2hM_{\ast}}$. Then [the equal-weight window loss](window-loss.md) has the same positive limit superior, and the [charge comparison](charge.md) transfers the result to all phases. The coefficients in (1) are independent of that remaining capture question.

[stress]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=554
[ope]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=594
[spectral]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=750

## 5. Summing every later return to the prepared space

The inverse form in (1) gives a strict bound even after **all** excursions into other physical states. Put $T=e^{-2hH}$, $P=\Pi_h$, $Q=I-P$. On the prepared space let

$$
      R_1=PTP,\qquad
      R_n=PTQ(QTQ)^{n-2}QTP\quad(n\ge2).
$$

These are positive operators. They count a step back to the prepared space with all intermediate projections in its orthogonal complement. No sign assumption on individual matrix entries is needed. The total return obeys

$$
             \boxed{\quad \sum_{n\ge1} R_n
                       \le (1/3+o_h(1))I_{\mathcal V_h} .\quad}     \tag{6}
$$

In fact put $C(z)=P(I-zT)^{-1}P$ on the prepared space for $0\le z<1$. Block elimination on $Q$ gives

$$
                 I-C(z)^{-1}=\sum_{n\ge1}z^n R_n.
$$

By (1) and the spectral theorem, $I\le C(z)\le(3/2+o_h(1))I$. Invert and pass to increasing sums. This proves (6) and also gives a uniform bound on the undiscounted sum of the compressed propagators $PT^nP$, including all directions that mix in intermediate steps. For one preparation scale the spatial measure of each propagator is given by the spectral integral in §4 with delay $2nh$.

The spatially resolved version allows an exponential weight. For $0\le v<1$ and the spatial momentum operator $\mathbf P$,

$$
      \sum_{n\ge1} e^{2hnv|\mathbf P|} R_n
          \le [1-(2/3-o_h(1))(1-v)] I_{\mathcal V_h}.
$$

Indeed $P,Q$ commute with spatial translations. Apply the same proof to $e^{-2h(H-v|\mathbf P|)}$. On the forward cone its complementary multiplier is at least $(1-v)B_h$ by concavity. The exponentials in the sum are understood fibrewise with this bounded extension. This gives a strict return estimate down to zero spatial momentum. For the gap one still needs control of long excursions at small momentum. The [overlap calculation](stress-capture.md) gives another way of quantifying the contribution of the late states.
