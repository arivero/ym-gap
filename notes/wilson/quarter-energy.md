# A quarter-plane energy bound for the spatially revealed Wilson prediction error

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation of the companion [spatial-cut calculation](spatial-reveal.md). Work with the ordinary isotropic Wilson probability, its two reflected temporal halves, and the actual least-squares projections onto sums of two quarter spaces. No updates of the gauge field or independent substitute law are used. The result below is a necessary cost on a putative soft branch. A Wilson upper bound giving a positive physical mass remains open.

**Reading guide.** The original full quarters force a coefficient $3/(4\pi)$ in the logarithmic primitive estimate (15), compared with $1/(2\pi)$ from the cone alone. The free scalar reaches the new leading coefficient in (32), and (73),(76) identify its signed lag and the two directed responses. Equality forces the measured split in (35). The two-sided estimate (65) and the right-only estimate (21) are alternative sufficient tests still requiring Wilson upper control. For the enlarged observations of (43) the weighted signed correlations have an exact Wilson upper bound (51)–(53) when the opening slope increases before the late preparation limit. The two-level version (71)–(72) is a finite signed average with limiting ceiling $1/8$. The changed apertures do not prove an upper bound for the original vertical geometry.

The two geometries answer different questions. In a vertical quarter, an earlier-time displacement leaves the location of the spatial cut fixed. Its powers enforce a one-sided Fourier constraint, making a quarter-circle energy unavoidable. In a rapidly widening quarter, the spatial observation approaches a whole temporal arm with a calculable delay. In that limit the negative of the signed correlation becomes a positive mixture (55a), with the original stress edge as its decay rate in physical units. At any one preparation depth this mixture can lie strictly below its critical upper profile even when the lower edge vanishes.

## 1. Statement and conventions

Keep the returning bare coefficient in every comparison. First take the mesh limit at fixed physical return size, then the period limit on the same extraction. The spatial and temporal spacings used below are both the fixed physical length $h>0$. The quarter spaces are exhausted by compact bounded readings **after** the physical limits, as in [NewtonLean §§1–3](spatial-reveal.md). Use the compact positive-side identification and the two-coordinate cone of [the replica calculation §§7–9,14](slit-replicas.md), with the pressure, posterior, exterior and matching hypotheses stated there. The spectral argument needs only the indicated projection identities and cone. The stress application also uses the normalized physical errors and positive spectral law in [NewtonLean (4)](spatial-reveal.md).

Let $X,Y$ be the past and future spaces, strictly in $t<0$ and $t>h$. Write $J$ for the linear time reflection about $h/2$, $S$ for spatial translation by $h$ along $x$, $R=\Pi_Y$ on $L=\overline{X+Y}$. Let $X_n,Y_n$ restrict the respective data to $x<nh$. Set

$$
       Q_n=\Pi_{\overline{X_n+Y_n}},\qquad M_n=Q_n-Q_{n-1}.
$$

This is the best additive use of arbitrary nonlinear measurements in the two quarters. The closure imposes no bound on the two summands separately. Put $D=L\ominus Y$ and use a real unit $d\in D$ perpendicular to the decreasing spatial tail. Set $d_\pm=(I\pm J)d/2$, $\epsilon=1+\langle d,Jd\rangle$. Use the unitary modulation $U_\delta=\sum_n e^{in\delta}M_n$ on the sum of the increments. The signed correlations of interest are

$$
 \begin{split}
 c_r(d)&=\sum_n\langle RM_{n+r}d_-,RM_n d_-\rangle,\\
 \lambda_-(\delta)&=\|R U_\delta d_-\|^2,\qquad
 \lambda(\delta)=\|R U_\delta d\|^2.
 \end{split}                                                     \tag{1}
$$

The sums defining $c_r$ converge absolutely by Cauchy, and they are the Fourier coefficients of the continuous even function $\lambda_-$. In a sequence with $0<\epsilon\to0$ take

$$
       N=\left\lfloor\frac{1}{\epsilon\,\log^3(1/\epsilon)}\right\rfloor,
       \qquad r_N=1-\frac1N,\qquad
       w_N(\delta)=|1-r_N e^{i\delta}|^{-2}.
$$

Then for either $\lambda_*$ equal to $\lambda_-$ or $\lambda$,

$$
       \boxed{\quad
       \liminf_{\epsilon\to0}\frac{1}{\log N}
          \int_{-\pi}^\pi w_N(\delta)\lambda_*(\delta)
                          \frac{d\delta}{2\pi}
                     \ \ge\ \frac{3}{4\pi} .\quad}                \tag{2}
$$

The same leading coefficient follows for $\sum_n\|RQ_n d\|^2$ divided by $\log(1/\epsilon)$. Consequently a uniform late Wilson bound $c_r(d)\ge-c/r^2$ for all sufficiently large integers $r$, with **$c<3/(4\pi)$**, would exclude the soft branch. The coefficient from the energy cone alone in [NewtonLean (10)](spatial-reveal.md) is $1/(2\pi)$. Here the additional cost comes from the entire quarter being available to every earlier time translate. Two endpoint layers alone lack this invariance.

## 2. Temporal shifts in the odd space

Write $\mathcal C\subset X$ for the compact positive-side sharp-section range at time zero. By [the replica calculation (48)](slit-replicas.md),

$$
    P=\Pi_X J|_X=e^{-hH}\text{ on }\mathcal C,\qquad
    P=0\text{ on }X\ominus\mathcal C,\qquad
    P\le e^{-|\theta|},
$$

where $\theta\in[-\pi,\pi]$ is the spectral angle of $S$. Put $p=\sqrt P$, $T=\sqrt{I-P}$ and $\mathcal E=(\ker T)^\perp\subset X$. The isometry

$$
          \mathcal U\colon (f-Jf)/\sqrt2\ \longmapsto\ T f          \tag{3}
$$

extends onto $\mathcal E$ from a dense set in $L_-$, the odd part of $L$. The odd part of $Q_n L$ maps onto $\overline{T X_n}$, and

$$
       2\|R z\|^2=\langle \mathcal U z,(I-P)\mathcal U z\rangle
                         \qquad (z\in L_-).                       \tag{4}
$$

Indeed $R(f-Jf)=J(P-I)f$. The transformation commutes with spatial translation. Define $W f$ by translating the full past reading $f$ **backwards in time by $h/2$**. This is an isometry of $X$ into $X$, mapping every $X_n$ into itself. The projection of $W f$ onto $\mathcal C$ is $pf$, by the same OS representation. Consequently

$$
 \|T W f\|^2=\|f\|^2-\|P f\|^2
           =\langle Tf,(I+P)Tf\rangle .
$$

The bounded operator $A$ on $\mathcal E$ defined by $A T f=T W f$ therefore obeys

$$
       A^*A=I+p^2,\qquad \Pi_{\mathcal C} A=p,\qquad
       A=p+U,\qquad U^*U=I,\quad pU=0 .                           \tag{5}
$$

Here $U=(I-\Pi_{\mathcal C})A$ is an isometry into $\mathcal C^\perp$. It is distinct from the spatial modulation $U_\delta$. All the operators in (5) commute with $S$. In particular $U^j(\mathcal C\cap\mathcal E)$ for $j\ge0$ are pairwise orthogonal. The operator $A$ preserves the increasing filtration $\overline{T X_n}$. The NewtonLean Codex analysis and this calculation independently used the half-step Gram identity. The following use of its powers is specific to the quarter-plane estimate.

## 3. A one-sided Fourier constraint

Let $u$ be any unit vector in the spatial increment sum of $\mathcal E$, supported in spatial angles $|\theta|\le\nu$. Write $v=v(\delta)$ for the modulation of $u$ transported by (3), namely $\mathcal U U_\delta\mathcal U^* u$. Put

$$
       \ell(\delta)=\langle v,(I-p^2)v\rangle,\qquad
       \phi_k(\delta)=\langle v,A^k v\rangle,\quad k=0,1,\ldots .
$$

The Fourier series of $\phi_k$ has **only nonnegative indices**, with the convention $e^{in\delta}$ and the pairing conjugate in its first argument. In fact if $m_i$ is the increment projection on $\mathcal E$, the $(i,j)$ entry has exponent $j-i$, and $\langle m_i u,A^k m_j u\rangle=0$ for $i>j$. First use a finite sum. Its norm error is uniform in $\delta$ by orthogonality, so the assertion passes to all $u$. The function $\phi_0$ is identically one. This argument uses no continuity in the physical time variable for a general path observation.

Fix $0<p_0<1$. With $E_0=\mathbf1_{[p_0,1]}(p)$ on $\mathcal E$, write $c=E_0v$, $n=(I-\Pi_{\mathcal C})v$. Define

$$
 F_0=c,\qquad F_{k+1}=p F_k+E_0 U^{*(k+1)}v,\qquad
                  f_k=\langle F_k,c\rangle .                    \tag{6}
$$

They depend on $\delta$. The following estimates are uniform in $k$:

$$
 \begin{split}
   \sum_{k\ge0}\|F_{k+1}-pF_k\|^2&\le\|n\|^2,\\
       \|F_k\|&\le 1+\sqrt{k\ell},\\
       |\phi_k-f_k|&\le C_{p_0}\ell .
 \end{split}                                                     \tag{7}
$$

The first follows by Bessel on the orthogonal spaces $U^j E_0\mathcal E$, $j\ge1$, all perpendicular to $\mathcal C$. The second follows by iteration and Cauchy. To prove the third expand $A^k=\sum_{j=0}^k U^j p^{k-j}$ using $pU=0$, with the zero power the identity. Then $f_k=\langle v,A^k c\rangle$. For $m=v-c$ one has $\|m\|^2\le\ell/(1-p_0^2)$. The $j=0$ term against $m$ costs at most $\|m\|^2$ by spectral orthogonality. For $j\ge1$ only $n$ contributes in the first slot, so the total is at most $\|n\|\|m\|\sum_{l\ge0}p_0^l$. This explains why the error has order $\ell$, including at very long times.

Put $d_\nu=(|\delta|-\nu)_+$ with $|\delta|\le\pi$, and $a_\nu=1-e^{-d_\nu/2}$. The spatial spectrum of $v$ has shifted by $-\delta$, and $F_k$ has the same support restriction since all its defining operators commute with $S$. Thus $p\le e^{-d_\nu/2}$ on these vectors. For any positive integer $m$, expansion gives

$$
 \begin{split}
 \sum_{k<m}\|F_{k+1}-pF_k\|^2
    ={}&\sum_{k<m}\Big(\|\sqrt p(F_{k+1}-F_k)\|^2+
                                     \|(1-p)F_k\|^2\Big)\\
      &+\langle F_m,(1-p)F_m\rangle-\langle c,(1-p)c\rangle .
 \end{split}
$$

Use $\ell\ge\|n\|^2+\langle c,(1-p^2)c\rangle$ and (7). The remaining initial term is $\langle c,p(1-p)c\rangle$. Since $\|c\|\le1$, this proves

$$
 \boxed{\quad
  \ell\ \ge\ p_0 a_\nu(1-C_{p_0}\ell)
            +\sum_{k<m}\big(p_0|f_{k+1}-f_k|^2
                                      +a_\nu^2 |f_k|^2\big).\quad} \tag{8}
$$

The exponent $d_\nu/2$ in $a_\nu$ is fixed by the temporal half step. It will also determine the aspect ratio of the energy integral.

## 4. The quarter-plane cost

Use probability Lebesgue measure $d\beta=d\delta/(2\pi)$ on the angle circle. For unit $u$ as in §3, suppose $\nu N\to0$, $N\to\infty$. We claim

$$
               \liminf \frac{\int w_N\ell\,d\beta}{\log N}
                         \ge \frac{3}{2\pi}.                     \tag{9}
$$

All estimates can be taken uniformly in $u$ subject to these restrictions. It suffices to work on any subsequence with $I_N=\int w_N\ell\,d\beta=O(\log N)$. For fixed $p_0$, the integrated first term of (8) is

$$
                \frac{p_0}{2\pi}\log N-o_{p_0}(\log N).           \tag{10}
$$

Indeed $1-e^{-|\delta|/2}=|\delta|/2+O(\delta^2)$, and $w_N^{-1}=N^{-2}+4r_N\sin^2(\delta/2)$. Replacing $a_\nu$ by the expression with $\nu=0$ costs $O(\nu N)$. For the term with $\ell$, split at $|\delta|=1/\log N$. On the inner interval use $I_N/\log N$, on the outer one use $\ell\le1$, costing $O(\log\log N)$.

Let $L_N=\lceil(\log N)^2\rceil$ and define

$$
     m_L(\delta)=L_N^{-1}\sum_{l=0}^{L_N-1}e^{il\delta},\qquad
     g_N(\delta)=m_L(\delta)/(1-r_N e^{i\delta}),\qquad
     b_k(j)=\int e^{-ij\delta}g_N(\delta) f_k(\delta)\,d\beta .
$$

The same transform of $\phi_k$ vanishes for $j<0$, since both factors have only nonnegative Fourier indices. The replacement by $f_k$ costs at most

$$
 C_{p_0}\int |g_N|\ell\,d\beta
    \le C_{p_0}(N^{-1}+2/L_N)\,I_N=o_{p_0}(1).                    \tag{11}
$$

This follows from $|(1-e^{i\delta})m_L|\le2/L_N$. At $k=0$, $\phi_0=1$ gives the coefficients $L_N^{-1}\sum_{l<L_N,\,l\le j}r_N^{\,j-l}$. In particular

$$
       b_k(-1)=o(1)\quad\text{for all }k,\qquad
       b_0(j)=1+o(1)\quad(L_N\le j\le N/L_N).                     \tag{12}
$$

The estimates here and in the next paragraph are at fixed $p_0$, and the errors are uniform in the indicated indices. One-sided smoothing has preserved the empty half-line. It also removes a possible contribution from order-one angles to a discrete spatial derivative.

Take $m=2N$ in (8). Plancherel bounds the integrated temporal term from below by $p_0\sum_{k<m,j}|b_{k+1}(j)-b_k(j)|^2$. For the spatial term note that

$$
       |(1-e^{i\delta})m_L(\delta)|
          \le (2+o(1))(1-e^{-|\delta|/2})
          \le (2+o(1))(a_\nu+\nu/2) .
$$

Use the Taylor expansion on $|\delta|\le L_N^{-1/2}$ and the uniform $2/L_N$ bound outside. The $\nu$ term has squared norm, summed over $k<m$ and integrated with weight $w_N |f_k|^2$, at most

$$
      C\nu^2\Big(N\!\int w_N\,d\beta+N^2 I_N\Big)=o(\log N)
$$

by (7). The integrated spatial term is $O_{p_0}(\log N)$ by (8) and (10), so the mixed error is also $o(\log N)$. Consequently the sum of the two integrated terms bounds from below

$$
    p_0\sum_{k<m,j}
               \left(|b_{k+1}(j)-b_k(j)|^2+
                      \tfrac14|b_k(j+1)-b_k(j)|^2\right)
                               -o_{p_0}(\log N).                 \tag{13}
$$

Interpolate the values $b_k(j)$ by the continuous affine function on each triangle of the grid $(j,k/2)$, dividing rectangles along a diagonal. For definiteness use rows $0\le k\le m-1$. The Dirichlet integral of the resulting function on this strip is at most twice the sum in (13) without $p_0$. Indeed the rectangle has width one and height $1/2$. Each vertical edge contributes at most twice its squared difference after adding its two incident triangles, and each horizontal edge at most half its squared difference. The top and bottom edges occur with half those prices.

In the right upper quadrant from $(-1,0)$, take radii $2L_N\le r\le N/(2L_N)$. By (12) the two values at the ends of each quarter-circle differ by $1+o(1)$ in modulus. Angular Cauchy on an interval of length $\pi/2$ gives

$$
      \int |\nabla b|^2\,dx\,dt
        \ \ge\ (1-o(1))\frac2\pi
                  \int_{2L_N}^{N/(2L_N)}\frac{dr}{r}
        \ =\ \frac2\pi\log N-o(\log N).                          \tag{14}
$$

This is the Dirichlet integral of an auxiliary interpolation of the actual Hilbert pairings. No free scalar or effective field equation has been inserted. The sum in (13) therefore contributes at least $p_0\log N/\pi-o_{p_0}(\log N)$. Add (10), first take the limiting lower ratio, and finally let $p_0\uparrow1$. This proves (9).

## 5. Applying the estimate to the signed Wilson correlations

By [NewtonLean (2)–(3)](spatial-reveal.md),

$$
       \|d_+\|^2=\epsilon/2,\qquad
       \int (1-e^{-|\theta|})\,d\rho_d(\theta)\le\epsilon .
$$

Set $\nu=\epsilon\log^2(1/\epsilon)$. Spatial projection of $d_-$ onto $|\theta|\le\nu$ retains norm squared $1-o(1)$. It preserves the increment sum because that space reduces $S$. Under $U_\delta$ the retained and discarded angles are shifted to disjoint sets, and $R$ commutes with the spatial translation. Thus their squared future projections add at every $\delta$. Apply (9) to the normalized retained vector under (3). Since $\nu N\to0$, (4) gives (2) for $\lambda_-$. The norm in $L^2(w_N d\beta)$ of the even contribution to $R U_\delta d$ is at most $\sqrt{\epsilon/[2(1-r_N^2)]}=o(1)$. The reverse triangle inequality proves (2) for $\lambda$.

Since $w_N(\delta)\le r_N^{-1}|1-e^{i\delta}|^{-2}$, the exact primitive identity [NewtonLean (8)](spatial-reveal.md) gives

$$
   \liminf_{\epsilon\to0}
       \frac{\sum_n\|RQ_n d\|^2}{\log(1/\epsilon)}
                      \ \ge\ \frac{3}{4\pi}.                     \tag{15}
$$

The identity

$$
   (1-r)\sum_{m\ge1}r^{m-1}
        \left|\sum_{l=0}^{m-1}e^{il\delta}\right|^2
                 =\frac{1+r}{|1-r e^{i\delta}|^2}
$$

follows by summing the double geometric series at each index difference. Thus (2) gives $3/(2\pi)$ for the corresponding geometrically averaged $B_m$ divided by $\log N$. This statement alone does not give that coefficient pointwise for every $m$. The proof of (9) is uniform, so the same limiting lower ratios hold with the soft sequence limit first at fixed $N$ and then $N\to\infty$, using $\nu\to0$ in the inner limit.

Now suppose $c_l(d)\ge-c/l^2$ beyond a fixed index on the sequence, with $c\ge0$. The negative parts are summable. By the Poisson formula at zero and continuity of $\lambda_-$, the positive parts are then summable also. In particular

$$
 \int w_N\lambda_-\,d\beta
    =\frac{\lambda_-(0)-2\sum_{l\ge1}(1-r_N^l)c_l}{1-r_N^2}
    \le c\log N+O(1+\epsilon N).                                \tag{16}
$$

Here $\lambda_-(0)\le\epsilon/2$ because $Rd=0$, the finitely many initial coefficients are bounded by one, and $1-r_N^l\le\min(1,l/N)$. This proves the claimed necessary coefficient $c\ge3/(4\pi)$.

In particular a sufficient upper estimate would be

$$
   \limsup_{l\to\infty}l^2\|M_l^- R M_0^-\|<\frac{3}{4\pi},
        \qquad M_l^-=(I-J)M_l/2 .                               \tag{17}
$$

Indeed translation covariance makes the same operator bound available at each pair of indices with that separation. Apply Cauchy over the indices, using $\sum_n\|M_n^-d\|^2\le1$. The weaker direct hypothesis on just the signed $c_l(d_j)$ in (16) would also suffice for the stress sequence. The proof does not show either upper estimate. The one-layer scalar example of the NewtonLean Codex analysis belongs to a different spatial filtration, since translating in time by $h/2$ does not preserve the data on one layer. The full-quarter coefficient requires the filtration in §2.

## 6. The cost of the rightward displacement

The NewtonLean Codex analysis and this calculation independently observed how the sharper estimate enters [the positive displacement test (23)–(28)](spatial-reveal.md). Work in the isometry (3), writing $m_n=\mathcal U M_n^-\mathcal U^*$, $w=\mathcal U d_-$. For $l\ge1$ set

$$
       C_l=\sum_n\|m_{n+l} U m_n w\|^2,\qquad
       Z(m)=\sum_{l\ge m} C_l,\qquad
       \gamma_l=\sum_n\langle m_{n+l}w,p\,m_n w\rangle .
$$

These are real in the real experiment. Because $A$ preserves the increasing filtration and $U=A-p$, the off-diagonal blocks to the right satisfy $m_{n+l}U m_n=-m_{n+l}p m_n$. Consequently $|\gamma_l|\le\sqrt{C_l}$. The $C_l$ measure the ordinary norm after moving both temporal arms out by $h/2$, subtracting the one-section mean and measuring the part in the indicated later spatial increment. The shift and subtraction are those of [NewtonLean (22)](spatial-reveal.md). The bounds here concern the **right** tail only.

For the unit low-angle input in §3 put $\ell_{1/2}(\delta)=\langle v,(1-p)v\rangle$. Now the initial term in (8) cancels exactly, because

$$
          \ell_{1/2}\ge\|n\|^2+\langle c,(1-p)c\rangle .
$$

The two summands in the sum of (8) are unchanged. In the proof of (9) use $\ell\le2\ell_{1/2}$ in all error terms and omit (10). This gives $1/\pi$ in (9) with $\ell_{1/2}$. Restore the actual $w$ by the same angle truncation as §5, using commutation with $S$. Write $w(\delta)=\mathcal U U_\delta d_-$. We have proved

$$
 \liminf_{\epsilon\to0}\frac{1}{\log N}
   \int w_N(\delta)\langle w(\delta),(1-p)w(\delta)\rangle\,d\beta
       \ge\frac1\pi .                                            \tag{18}
$$

At zero angle the integrand before weighting is at most $\epsilon$, by $1-p\le1-P$, (4) and $\|Rd_-\|^2\le\epsilon/2$. Its nonconstant Fourier coefficients are $-\gamma_l$. When $\sum_l|\gamma_l|<\infty$, the same Poisson identity as (16) gives, with $v_l=N(1-r_N^l)$,

$$
   \sum_{l\ge1} v_l\gamma_l
       \ge(1/\pi-o(1))\log N,\qquad
   \sum_{l\ge1}\frac{v_l^2}{l^3}\le \log N+C .                   \tag{19}
$$

Indeed the scalar prefactor of the first sum in the integral is $2/[N(1-r_N^2)]=1+O(1/N)$, and $v_l\le\min(l,N)$. If the third moment $\sum l^3 C_l$ is finite then the absolute summability used above follows by Cauchy. Otherwise the next bound is automatic. Applying Cauchy to (19) proves

$$
       \boxed{\quad \liminf_{\epsilon\to0}
          \frac{\sum_{l\ge1}l^3 C_l}{\log(1/\epsilon)}
                         \ge\frac1{\pi^2}.\quad}                 \tag{20}
$$

The infinite third-moment case is also covered by the following uniform tail test:

$$
      Z_j(m)\le c\,m^{-3}\quad (m\ge m_0),\qquad
                         c<\frac{1}{3\pi^2} .                    \tag{21}
$$

If (21) holds along unbounded depths $j$, their $\epsilon_j$ cannot tend to zero. On each dyad $[L,2L)$, $L\ge m_0$, the sum of $|\gamma_l|$ costs at most $(L Z_j(L))^{1/2}\le\sqrt c/L$. Thus (19) holds and the weighted tail above $N$ costs $O(1)$. The truncated third moment up to $N$ has the same lower logarithm by Cauchy, whereas summation by parts gives

$$
      \sum_{l\le N}l^3 C_l
        \le \sum_{l\le N}(l^3-(l-1)^3) Z_j(l)
        \le 3c\log N+O_{m_0,c}(1).
$$

This proves the sufficiency of (21), without exchanging the order of the physical limits and the large-depth test. It is an upper estimate still to be obtained from the Wilson dynamics.

There is a pointwise geometric meaning to reaching exactly this coefficient. Suppose the tail has the uniform upper estimate $Z_j(l)\le(1/(3\pi^2)+o_l(1))l^{-3}$ on a soft sequence. Then

$$
    \frac1{\log N}\sum_{l\le N}l^3\sum_n
         \left\|m_{n+l}U m_n w+
                     \frac{1}{\pi l^2}m_{n+l}w\right\|^2
                          \ \longrightarrow\ 0 .                 \tag{21a}
$$

Indeed the upper bound gives $\sum_{l\le N}l^3 C_l\le(1/\pi^2+o(1))\log N$. In (19) the tail beyond $N$ costs $O(1)$. Replacing $v_l$ by $l$ below $N$ costs $O(1)$ as well, since $0\le l-v_l\le l^2/(2N)$ and the sum of $|\gamma_l|$ on a dyad of size $L$ is $O(1/L)$. Expand the squared norm in (21a). Its mixed term is $-2\sum_{l\le N}l\gamma_l/\pi$, since the rightward displacement is the negative of the corresponding block of $p$. Its final positive term is $\|w\|^2\sum_{l\le N}1/(\pi^2 l)$. The upper bound and (19) prove the claim. This is alignment in a logarithmically weighted squared norm. It does not assert alignment at every separation or every lattice location.

For example, if the physically measured fraction $|\gamma_l|/\sqrt{C_l}$ is at most $\rho<1$ beyond a fixed separation, with zero used when $C_l=0$, the same Cauchy argument relaxes the sufficient tail coefficient in (21) to $c<1/(3\pi^2\rho^2)$. The fraction compares actual measured vectors, including their common orientation.

## 7. A sharp control using both complete scalar quarters

The free massless scalar checks the leading coefficient of (2) with the full quarter filtration. This is a separate continuum model. Its Euclidean covariance in spatial momentum $\mathbf p$ is $e^{-|t||\mathbf p|}/(2|\mathbf p|)$, and reflection is about $t=h/2$ as before. Use the first Gaussian chaos. Conditioning a linear Gaussian variable on a family of field measurements projects onto their closed linear span, by independence of the Gaussian residual. Thus each quarter and the additive fit on the two quarters reduce this chaos even with all nonlinear tests present. This extends [the NewtonLean endpoint control](spatial-reveal.md) to the question identified there about the two whole quarters. The scalar calculation uses the physical limit from the start.

Write $a_0=h/2$, $r\ge0$ for distance in Euclidean time into the past from zero, $\xi$ for the continuous $x$ momentum, $\mathbf k$ for transverse momentum, $m=|\mathbf k|$, $E=\sqrt{\xi^2+m^2}$. In the odd sector use the field difference at times $-r,h+r$ divided by $\sqrt2$. Its covariance kernel is

$$
    C_-(r,r')=\frac{e^{-E|r-r'|}-e^{-E(r+r'+2a_0)}}{2E}.
                                                                    \tag{22}
$$

The plus sector has a plus sign. In particular (22) is the field on a Dirichlet half-space, observed only at distances at least $a_0$ from its boundary. The missing strip of width $a_0$ must be accounted for. The following comparison keeps the true kernel in both the inner product and the spatial projections.

### A reference with explicit spatial innovations

For the odd sign choose $\alpha_-=1/a_0$, for the even sign $\alpha_+=0$. The reference at either sign is the inverse of $-\partial_r^2+E^2$ on $r>0$ with boundary condition $f'(0)=\alpha f(0)$. Its kernel and boundary variance are

$$
 C_\alpha(r,r')=\frac{e^{-E|r-r'|}+
         \frac{E-\alpha}{E+\alpha}e^{-E(r+r')}}{2E},
          \qquad c_\alpha=C_\alpha(0,0)=\frac{1}{E+\alpha}.
$$

Indeed the interior equation, derivative jump and boundary condition determine the decaying kernel. Use the normalized half-line modes

$$
      e_q(r)=\sqrt{\frac{2}{\pi}}\,
        \frac{q\cos(qr)+\alpha\sin(qr)}{\sqrt{q^2+\alpha^2}},
                         \qquad q>0 .
$$

These are the cosine transform when $\alpha=0$. For $\alpha>0$, apply $\partial_r+\alpha$ to the Dirichlet sine modes and divide by $\sqrt{q^2+\alpha^2}$. In operator form the transform is unitary by polar decomposition. On the Dirichlet domain $D=\partial_r+\alpha$ has $D^*D=-\partial_r^2+\alpha^2$ with Dirichlet boundary, and $DD^*$ has the same expression with the stated Robin condition. Both kernels are trivial because the Dirichlet or square-integrability condition rules out the respective first-order zero solution.

In the reference space $L^2(du\,dq\,d^2\mathbf k)$, with harmless common Fourier conventions in the transverse variables, the observation at $(x,r)$ has profile

$$
     \mathbf1_{u\le x}\ e^{-(x-u)\sqrt{q^2+m^2}} e_q(r).
$$

Point notations stand for smearing and completion. Fourier transforming $u$ with phase $e^{i\xi u}$ gives $e^{i\xi x}e_q(r)/(\sqrt{q^2+m^2}+i\xi)$, with measure $d\xi/(2\pi)$. Taking inner products gives $C_\alpha$. The closed span observed at $x<s,\ r>0$ is precisely the set supported on $u<s$. For the nontrivial inclusion, test against sources $(\sqrt{q^2+m^2}-\partial_x)\psi(x,q,\mathbf k)$ for smooth compact $x$ dependence strictly to the left of $s$. Integrating the exponential derivative returns $\psi(u,q,\mathbf k)$. One may first restrict $\mathbf k$ to a compact band away from zero and $q$ to a bounded range. Such sources are obtained by completion from tests in $r>0$ by the unitary transform and the $1/m$ bound on the Volterra integral. Transverse band selection is legitimate by invariance under all transverse translations in the exhausted quarter. Equivalently use smooth momentum cutoffs, spatial truncations and then exhaustion of the bands. The $m=0$ fiber is used only as a limit. Thus the reference spatial projection $P_s^0$ is ordinary multiplication by $\mathbf1_{u<s}$.

### Correcting the inner product

At each $(\xi,\mathbf k)$ define the unit boundary vector

$$
      \eta_{\xi,m}(q)
       =\frac{e_q(0)}
              {\sqrt{c_\alpha}\,(\sqrt{q^2+m^2}+i\xi)} ,
          \qquad \mathcal P_\eta=|\eta_{\xi,m}\rangle
                                           \langle\eta_{\xi,m}| .
$$

The exact scalar inner product is the reference one with positive weight

$$
  M_\pm=I-(1-b_\pm)\mathcal P_\eta,\qquad
  b_-=\frac{(1+z)(1-e^{-2z})}{2z},\qquad
  b_+=\frac{1+e^{-2z}}2,\qquad z=a_0 E.                           \tag{23}
$$

In fact $C_\pm-C_\alpha=(C_\pm(0,0)-c_\alpha)e^{-E(r+r')}$, and the ratio of the two boundary variances is $b_\pm$. Hence the exact and reference quarter filtrations have the **same subspaces**, though their orthogonal projections differ. One has $\tfrac12 I\le M_\pm\le I$. For the odd upper bound use $\tanh z\le z$, and for its lower bound $e^{2z}\ge1+2z$. In the odd sector $b_-=1+O(z^2)$ at zero.

Both weights are Lipschitz in $\xi$ in operator norm with constant $C a_0$ independent of $m$. Indeed $\|\partial_\xi\eta_{\xi,m}\|\le C/E$ by the boundary formula, and $|1-b_\pm|\le C\min(1,a_0 E)$ with bounded derivatives in $z$. In the odd case a stronger estimate for $a_0 E\le1$ is

$$
     \|\partial_\xi\eta_{\xi,m}\|+\|\partial_m\eta_{\xi,m}\|
                           \le C\sqrt{a_0/E}.                    \tag{24}
$$

To see this use $|\partial_m\sqrt{q^2+m^2}|\le1$. The differentiated inverse denominator contributes at most $C a_0\int_0^\infty q^2/(q^2+E^2)^2\,dq$ to either squared norm, using $e_q(0)^2\le C a_0^2 q^2$. The derivative of the normalizer costs $C a_0^2$. This proves (24) and gives $\|\eta_{\xi,m}-\eta_{0,0}\|\le C\sqrt{a_0 E}$ along a radial line.

### The difference of the spatial projections has finite squared cost

Suppress the sign. Write $P_s^M$ for the actual projection in the $M$ inner product. With $P=P_s^0$, the normal equations give

$$
      P_s^M f-P f=(P M P|_{\operatorname{ran}P})^{-1}P M(I-P)f .
$$

The inverse has norm at most two and $P M(I-P)f=P[P,M]f$. The sum of squared commutators obeys

$$
 \sum_n\|[P_{nh}^0,M]f\|_0^2
   =\int \frac{\|[U_\delta^0,M]f\|_0^2}{4\sin^2(\delta/2)}\,d\beta
   \le C\|f\|_0^2 ,                                               \tag{25}
$$

where $U_\delta^0$ is multiplication by $e^{i\delta\lceil u/h\rceil}$. The primitive identity follows as for [NewtonLean (8)](spatial-reveal.md) since the commutators tend to zero at either end. Replacing the rounded phase by $e^{i\delta u/h}$ costs at most $|\delta|$ in operator norm. The resulting Fourier shift has commutator norm at most $C a_0|\delta|/h$ by (23). This proves (25) and hence

$$
           \sum_n\|(P_{nh}^M-P_{nh}^0)f\|_0^2\le C\|f\|_0^2 .     \tag{26}
$$

In particular there is only an $O(1)$ error in the square root of the primitive cost, or in the square root of any $B_N$, on replacing these projections. The same holds for the weighted norm in (2), since $w_N\le r_N^{-1}|1-e^{i\delta}|^{-2}$. Sum the two signs before applying the genuine future projection, which is an ordinary contraction. This comparison does not change the law to a Robin law. It only computes a reference spatial projection with controlled error in the true norms.

## 8. Saturation by soft scalar packets

Take a nonzero real symmetric smooth packet profile in three spatial momenta, rescaled to $c_0\kappa\le m\le E\le\kappa$ with $c_0>0$ fixed. Use the actual section scalar smearing $f$ with this Fourier profile, $d=(I-R)f/\|(I-R)f\|$, and $\tau=h\kappa\downarrow0$. Then $\epsilon\asymp\tau$. The odd vector $d_-$ in (23) is $a_-(\xi,\mathbf k)\eta_{\xi,m}$ and similarly for the plus sign. Indeed $d_\pm$ are the two reflected combinations of the boundary smearing with coefficients proportional to $1\mp e^{-hE}$ respectively. With norm and Fourier integrals in the reference representation,

$$
       \int |a_-|^2=1+O(\tau),\qquad \int |a_+|^2=O(\tau),\qquad
       \|\partial_\xi a_\pm\|_2\le C\kappa^{-1}\|a_\pm\|_2 .      \tag{27}
$$

These estimates follow from (3)–(4) of the NewtonLean calculation, the boundary variances in (23), and the fixed profile away from $E=0$ in the rescaled momentum. The first two integrals include $d\xi/(2\pi)$ and the transverse measure. All constants may depend on the profile.

In the odd sector the compression of the future projection is exactly

$$
      \|R v\|^2=\tfrac12\int
             \langle v,M_-(I-e^{-hE}\mathcal P_\eta)v\rangle .
                                                                    \tag{28}
$$

Indeed the time-section subspace at each momentum in this chaos is one-dimensional and $P$ acts there by $e^{-hE}$, annihilating the rest of the past orthogonal to that section. Under (3) the corresponding odd section combination is still in the boundary direction $\eta_{\xi,m}$. Its orthogonal complement is unchanged by the weight (23). This proves (28).

Use the unrounded reference modulation $\widetilde U_\delta^0=e^{i\delta u/h}$. At one input momentum $(\xi,\mathbf k)$ write $\xi'=\xi+\delta/h$, $E'=\sqrt{\xi'^2+m^2}$. The change of sign from a Fourier convention has no effect on the result. The integrand of $\|R\widetilde U_\delta^0d_-\|^2$ after removing $|a_-|^2/2$ is

$$
    1-|\langle\eta_{\xi',m},\eta_{\xi,m}\rangle|^2+
      b_-(E')(1-e^{-hE'})|\langle\eta_{\xi',m},\eta_{\xi,m}\rangle|^2 .
                                                                    \tag{29}
$$

For $v=|\delta|/h$, a direct integration at $m=0$ gives

$$
 \begin{split}
   \Re\langle\eta_{v,0},\eta_{0,0}\rangle
        &=(1+a_0 v)^{-1/2},\\
   |\Im\langle\eta_{v,0},\eta_{0,0}\rangle|
        &\le C a_0 v\,(1+|\log(a_0 v)|)\qquad(0<a_0v\le1/2).
 \end{split}
$$

For the real part before normalization the integral is $\int e_q(0)^2/(q^2+v^2)\,dq=c_\alpha(v)$. For the imaginary part use the integrand $v e_q(0)^2/[q(q^2+v^2)]$ and split at $v,1/a_0$. It follows that

$$
          1-|\langle\eta_{v,0},\eta_{0,0}\rangle|^2
               =a_0 v+O((a_0v)^2(1+|\log(a_0v)|^2)).
$$

This is the additional half-step cost. Replacing the two unit vectors by those in (29) perturbs the norm of the component perpendicular to the indicated direction by $O(\sqrt\tau)$, by (24) and $|\xi|,m\le\kappa$. In detail the integral of $E^{-1/2}$ along either of the short momentum segments is $O(\sqrt\kappa)$, including when it crosses zero. Thus the squared perpendicular component changes by $O(\sqrt{\tau|\delta|}+\tau)$. The second term in (29) contributes $|\delta|+O(\delta^2+\tau)$. Rounding the modulation changes the norm by $O(|\delta|)$ and adding the even vector changes it by $O(\sqrt\tau)$. Therefore

$$
      \|R U_\delta^0 d\|^2
          =\frac34|\delta|+
                   O(|\delta|^{3/2}+\sqrt{\tau|\delta|}+\tau)
                 \qquad(\tau\le|\delta|\le 1).                  \tag{30}
$$

At $|\delta|\le\tau$ cancellation at zero is needed for the primitive norm. Use $Rd=0$ and subtract $d$ first. On the even part (27), the $C/E$ derivative bound on $\eta$ and $m\ge c_0\kappa$ give the ordinary norm bound $C|\delta|/\sqrt\tau$. On the odd part the difference from changing $\eta$ costs $C|\delta|/\sqrt\tau$ by (24). The difference from changing $a_-$ alone costs $C|\delta|/\tau$ in the boundary direction, where (28) supplies an additional factor $C\sqrt\tau$, since the shifted momenta still have $E'\le2\kappa$. Rounding costs $O(|\delta|)$. This proves

$$
          \|R U_\delta^0 d\|^2\le C\delta^2/\tau
                         \qquad (|\delta|\le\tau).               \tag{31}
$$

Integrating as in [NewtonLean (8)–(11)](spatial-reveal.md) now gives for the reference projections, in the true norms, the primitive value $(3/(4\pi))\log(1/\tau)+O(1)$ and the window value $(3/(2\pi))\log N+O(1)$ for $N\tau\le1$. For the window error use the weight bound $\min(N^2,C/\delta^2)$. The constant in (30) integrates against the oscillatory numerator by writing $2\sin^2(N\delta/2)=1-\cos(N\delta)$. By (26) the corresponding **full-quarter** scalar answers are

$$
 \begin{split}
     \sum_n\|R Q_n d\|^2
        &=\frac{3}{4\pi}\log(1/\tau)
                                   +O(\sqrt{\log(1/\tau)}+1),\\
     B_N(d)&=\frac{3}{2\pi}\log N+
                                   O(\sqrt{\log N}+1),
                                   \qquad N\tau\le1 .
 \end{split}                                                     \tag{32}
$$

The same leading coefficient follows for (2) at the prescribed $N$ by (30)–(31) and (26). This verifies that the logarithmic lower bound is sharp under the purely geometric assumptions. It does not assert a termwise large-separation asymptotic for every Fourier coefficient of the true scalar filtration. The NewtonLean endpoint coefficient would miss the first term of (29).

## 9. What equality would require on the Wilson observations

The two parts of the cost in §4 can be distinguished by true section projections. For $w(\delta)=\mathcal U U_\delta d_-$ define

$$
 \begin{split}
   C_N&=\int w_N\langle \Pi_{\mathcal C}w(\delta),
                           (1-P)\Pi_{\mathcal C}w(\delta)\rangle\,d\beta ,\\
   D_N&=\int w_N\|(I-\Pi_{\mathcal C})w(\delta)\|^2\,d\beta ,\\
   J_N&=C_N+D_N=2\int w_N\lambda_-\,d\beta .
 \end{split}                                                     \tag{33}
$$

Here $C_N,D_N,J_N$ are the costs in this section only. The nonnegative distribution $C_l$ of §6 is used there with a separation index. In the actual future reading the two orthogonal projections are its time-$h$ section and the remainder, and the respective costs there are $C_N/2,D_N/2$. Indeed for an odd vector (3) the future prediction is $-J T\mathcal U z/\sqrt2$, which separates these two commuting subspaces. This interpretation does not require the separate summands producing $Q_n d$ to have bounded norms.

On any sequence with $J_N=O(\log N)$, the argument proves

$$
       C_N\ge\left(\frac1\pi-o(1)\right)\log N,\qquad
       J_N\ge \frac12 C_N+
                       \left(\frac1\pi-o(1)\right)\log N .        \tag{34}
$$

For the first inequality use $1-P\ge1-e^{-d_\nu}$ on the retained angles of §5, with the factor $\|\Pi_{\mathcal C}v\|^2\ge1-\ell$ for the normalized input there. The lost term integrates to $o(\log N)$ by the split used in (10). For the second, retain the whole sharp-section energy at $p<p_0$ instead of discarding it in (8). At $p\ge p_0$ the initial cost $p(1-p)$ pays at least $p_0/(1+p_0)$ times $1-p^2$. The bulk term still pays $p_0\log N/\pi-o_{p_0}(\log N)$ by (13)–(14). On the discarded spatial angles of §5 use their whole energy to cover their share of $C_N$. Spatial translation commutes with the section projection, so these pieces are orthogonal as well. Send $p_0$ to one after the logarithmic limit.

In particular equality in (2) for the odd integral forces

$$
           \frac{C_N}{\log N}\longrightarrow\frac1\pi,\qquad
           \frac{D_N}{\log N}\longrightarrow\frac1{2\pi}.          \tag{35}
$$

This conclusion also follows under the critical signed upper hypothesis $c_l\ge-(3/(4\pi)+o(1))/l^2$ uniformly at large $l$, by (16). At the critical coefficient **one third of the future cost must be outside the sharp section**, even on a sequence whose original unmodulated error comes from two exact sections. The section contribution itself must approach the axial cone. More precisely on the retained normalized modulation $v$ of §5,

$$
  \frac1{\log N}\int w_N\,
         \langle \Pi_{\mathcal C}v,\,
           (e^{-d_\nu}I-e^{-hH})\Pi_{\mathcal C}v\rangle\,d\beta
                        \longrightarrow 0 .                     \tag{36}
$$

The integrand is nonnegative. Subtract the directly integrated cone lower bound in (34) from the limiting value in (35).

There is a further restriction on the remainder. Put $\mathcal W=\mathcal C\cap\mathcal E$ and let $P_{\rm rem}$ project onto the complement of $\bigoplus_{j\ge0} U^j\mathcal W$ in $\mathcal E$. In (7) the input to the first estimate uses only $U^jE_0\mathcal E,\ j\ge1$. Consequently the second inequality of (34) may retain $+\int w_N\|P_{\rm rem} w(\delta)\|^2d\beta$ on its right. This projection commutes with spatial translation. The additional cost must be $o(\log N)$ under (35). The statement concerns the subspace generated by the actual conditional displacement (5). It is not a completeness assumption for all Euclidean fields.

Finally the angular Cauchy step has a direct nonnegative defect. In the notation of (14), center the polar coordinates at $(-1,0)$, and let $b_r(\varphi)$ be the restriction of the interpolation to the arc at radius $r$. On that arc

$$
 \int_0^{\pi/2}|\partial_\varphi b_r|^2\,d\varphi
 =\frac2\pi |b_r(\pi/2)-b_r(0)|^2+
   \int_0^{\pi/2}\left|\partial_\varphi b_r-
          \frac2\pi(b_r(\pi/2)-b_r(0))\right|^2d\varphi .
$$

Under (35), (8)–(14) show that the last integral averaged with $dr/(r\log N)$ over the stated range tends to zero in upper limit as $p_0\uparrow1$. The same holds for the discarded radial energy divided by $\log N$. Indeed their sum times $p_0/2$ is bounded by the residual budget $3(1-p_0)/(2\pi)+o_{p_0}(1)$ after normalization by $\log N$. This forces the affine angular profile only in that averaged sense. It is not a pointwise description of Wilson configurations.

## 10. Changing the aperture

The compact exterior estimate permits a more selective family of tests. These change **what is observed before the spatial increment is taken**. They do not give a different lower coefficient for one and the same filtration. For a finite nonnegative nondecreasing function $b$ on $[0,\infty)$, $b(0)=0$, use

$$
       t<0,\qquad x/h<n+b(-2t/h)
$$

in the past, with the time-reflected region in the future. Take $b$ continuous and superadditive, so $b(v+k)\ge b(v)+b(k)$. All linear and power examples below meet these hypotheses. Write $X_n^b$ and similarly for the other spaces and operators. The same sharp prediction $d$, $R$, $P$ and temporal displacement $A$ apply. The spatial translation law and commutation of $Q_n^b$ with $J$ are unchanged.

### The decreasing tail

An ordinary compact vector $v$ in $\bigcap_n X_n^b$, allowing the full norm closure here, is orthogonal to $(I-S)F$ for any compact bounded $F$. Indeed every fixed compact spacetime region is disjoint from the indicated observation region for all sufficiently negative $n$, since $b$ is bounded on each finite time interval. Thus $v$ is in the closed exterior observation space of every fixed compact rectangle. For any fixed temporal plane at time $-s$ strictly below the support of $(I-S)F$, apply [the outer shells exterior upper bound (1)](outer-shells.md) with its lower endpoint at that plane and expand the rectangle. The pairing with $v$ is therefore unchanged on replacing $(I-S)F$ by its predictor on that plane. Use the actual exterior projection first, which pairs exactly with every member of the exterior closure. The norm error tends to zero after the physical limits.

By [the compact section identity (48)](slit-replicas.md) the norm of the resulting predictor is
$\|(I-S)e^{-(s-s_0)H}g\|$, with $g$ the section predictor at a fixed lower plane $-s_0$, translated to zero. This tends to zero as $s\to\infty$, since the spatial shift fixes the kernel of $H$ by the cone. This proves $Sv=v$ by density of compact tests. No assumption on decay in a prescribed pure phase is needed.

To pass to the odd filtration $\overline{T X_n^b}$, the potentially unbounded inverse of $T$ needs care. On $\mathcal E$ the multiplier $(I-S)T^{-1}$ is bounded by the cone, since $|1-e^{i\theta}|^2/(1-e^{-|\theta|})$ is bounded. Its image of any vector in the decreasing odd tail lies in every $X_{n+1}^b$ by approximation. It is $S$-invariant by the previous paragraph and perpendicular to the invariant space because it lies in the closed range of $I-S$. Hence it vanishes. Multiplying back by $T$ proves invariance of the odd tail. The even representation uses $\sqrt{I+P}$ with bounded inverse, so it has the same conclusion. Thus the original errors without an invariant spatial component are admissible for every aperture considered here.

### The linear opening

One has $W^k X_n^b\subset X_{n-\lfloor b(k)\rfloor}^b$, so the coefficient argument of §3 now forces

$$
      \widehat\phi_k(j)=0\qquad (j<\lfloor b(k)\rfloor).          \tag{37}
$$

If $b(v)=\alpha v/2$, the past extends to $x<nh+\alpha(-t)$, and the side angle in the grid $(j,k/2)$ is
$\omega=\arctan(1/\alpha)$ for $\alpha>0$, with $\omega=\pi/2$ at zero. The smoothed coefficients in §4 are $o(1)$ for $j<\lfloor \alpha k/2\rfloor$ by (11) and (37). In the interpolation start the polar coordinates at $(-c_\alpha,0)$, with $c_\alpha>4+2\alpha$. The boundary ray of angle $\omega$ lies entirely among triangles whose three vertices have the indicated small values. The bottom ray still has values $1+o(1)$ through the logarithmic range of (14), reducing the range by a fixed factor if necessary. Angular Cauchy therefore gives $(1/\omega-o(1))\log N$ in (14). The first term (10) is unchanged. The resulting replacement for (2) is

$$
    \boxed{\quad
      \liminf_{\epsilon\to0}\frac{\int w_N\lambda_*^b\,d\beta}{\log N}
              \ge \frac1{4\pi}+\frac1{4\omega} .\quad}           \tag{38}
$$

For instance the diagonal aperture $\alpha=1$ requires $5/(4\pi)$, and the uniform signed bound of (16) with smaller coefficient on this aperture suffices to exclude a zero edge. The temporal displacement still has magnitude $h/2$. The increased coefficient comes entirely from shortening the angular interval.

In the original rectangular quarters one can also change the spatial step itself to $h_x$, retaining the temporal gap $h$. Then $d_\nu/2$ in the cone exponent becomes $(h/h_x)d_\nu/2$. The interpolation grid has heights $kh/(2h_x)$; its Dirichlet integral is bounded by $2h_x/h$ times the unweighted energy sum with the spatial coefficient $h^2/(4h_x^2)$. Thus the rectangular lower coefficient becomes $3h/(4\pi h_x)$. Both lengths are fixed before the physical limits. No lattice rotation or new dynamical assumption is involved.

For a step vector $\mathbf a\ne0$ one may instead cut at $\mathbf a\cdot\mathbf x<n|\mathbf a|^2$, translating by $\mathbf a$ at each index, with common spatial grid roundings before taking limits. The open-region compact exhaustion is unchanged by these roundings. The three separate cone bounds give
$|\theta|\le|\mathbf a\cdot\mathbf p|\le\|\mathbf a\|_1 E$ on the sharp-section range. The same proof therefore supplies the coefficient $3h/(4\pi\|\mathbf a\|_1)$. At fixed Euclidean step length this bound is strongest on an axis. A Euclidean norm in the denominator for every direction would require an additional cone argument on all modulated raw vectors, beyond isotropy of the selected stress dispersion.

## 11. A power test on enlarged quarters

For $b(v)=v^p$, $p>1$, put $\beta_*=1/p$. In this section the letter $p$ in the aperture is a real exponent, while the half-step operator in (5)–(8) is still $\sqrt P$. Use $N\to\infty$, $\epsilon\to0$ with $\epsilon N^{\beta_*}\to0$, including the iterated limit of soft packets first. For the actual spatial window cost of this aperture,

$$
       \boxed{\quad
       \liminf\frac{B_N^b(d)}{N^{1-\beta_*}}
                      \ge \frac{1}{2(1-\beta_*)} .\quad}         \tag{39}
$$

For $p=2$ this gives $B_N^b(d)\ge (1-o(1))\sqrt N$. In this proof no angular concentration of the initial $d$ is needed once the decreasing tail has been removed. The half-step and the vanishing even part suffice.

To see this take the normalized odd input $u=\mathcal U d_-/\|d_-\|$ and use only the temporal term of (8), which needs no cone insertion:

$$
                 \ell\ge p_0\sum_{k\ge0}|f_{k+1}-f_k|^2 .
$$

Use the finite spatial window polynomial $D_N(\delta)=\sum_{l=0}^{N-1}e^{il\delta}$ instead of $(1-r_Ne^{i\delta})^{-1}$. Put $I_N=\int |D_N|^2\ell\,d\beta$, and assume $I_N=O(N^{1-\beta_*})$, since a larger limiting lower ratio costs nothing to prove. In this application use $L_N=\lceil N^{1-\beta_*/2}\rceil$ in the one-sided average $m_L$ of §4. Write $b_k(j)$ for the inverse coefficients of $D_N m_L f_k$. Replacing $f_k$ by $\phi_k$ changes each coefficient by at most

$$
      C_{p_0}\int |D_N m_L|\ell\,d\beta
             \le C_{p_0}\sqrt{I_N/L_N}=o(1) ,
$$

using $0\le\ell\le1$. Hence $b_0(j)=1+o(1)$ on $L_N\le j<N$. At $k_j=\lceil(j+1)^{\beta_*}\rceil$, (37) gives $b_{k_j}(j)=o(1)$. Temporal Cauchy in each column, followed by Plancherel, yields

$$
       I_N\ge p_0(1-o(1))\sum_{L_N\le j<N}\frac1{k_j}
             =\left(\frac{p_0}{1-\beta_*}-o(1)\right)N^{1-\beta_*}.
$$

Taking $p_0\uparrow1$ and restoring the factor $\|d_-\|^2/2$ from (4) gives (39) for the odd part. The even part has squared window cost at most $N\epsilon/2=o(N^{1-\beta_*})$. Use the reverse triangle inequality. If starting with an upper bound only on the total cost, the same observation implies the required upper order for the normalized odd integral on that subsequence.

The corresponding signed coefficient is particularly simple. Take $r_N=1-1/N$, $w_N$ as in §1. Applying the same argument to the geometric average of the windows gives

$$
        \liminf \frac{\int w_N\lambda_-^b\,d\beta}{N^{1-\beta_*}}
                \ge 2^{\beta_*-2}\Gamma(1-\beta_*).               \tag{40}
$$

For the constant in (40) use the vertical-column argument directly with the geometric kernel. With $I_N=\int w_N\ell\,d\beta$ and the same smoothing length, (11) gives a uniform $o(1)$ error and $b_0(j)=r_N^j(1+o(1))$ for $L_N\le j\le A N$, for each fixed $A$. The right side $b_{k_j}(j)$ still vanishes to that accuracy. The lower sum now has weight $e^{-2j/N}$ and its normalized integral tends, on sending $A\to\infty$, to $\Gamma(1-\beta_*)/2^{1-\beta_*}$. Restore the factor $1/2$. Direct integration of (39) alone gives a weaker constant.

Thus a uniform bound $c_l^b(d_j)\ge-c/l^{1+\beta_*}$ at large separations on unbounded depths suffices to exclude a soft branch if

$$
                         c<\beta_*\,2^{\beta_*-2} .                \tag{41}
$$

Indeed apply (16) with this power. After division by $N^{1-\beta_*}$ the upper coefficient is
$c\int_0^\infty(1-e^{-x})x^{-1-\beta_*}\,dx=c\,\Gamma(1-\beta_*)/\beta_*$; this follows by a Riemann sum and integration by parts. The zero-angle term costs $O(\epsilon N^{\beta_*})$. The criterion in (41) asks only for the sign of a different measured correlation. It is not a power improvement on the vertical quarter without changing its observation set.

The same column argument allows very rapid openings. For example for $b(v)=e^{\alpha v}-1,\ \alpha>0$, take $k_j=\lceil\log(j+2)/\alpha\rceil$ and $L_N=\lceil N/\sqrt{\log N}\rceil$. With $\epsilon\log N\to0$ it gives

$$
                     B_N^b(d)\ge(\alpha/2-o(1))\,N/\log N .      \tag{42}
$$

At any finite time depth this aperture has a finite width increment. Letting it become the whole spatial slice at a finite depth would change its decreasing tail and invalidate this argument.

## 12. An exactly computable upper comparison on the Wilson history

The following family resolves the signed correlations in a limit of large slopes. At each finite slope use the same Wilson law and the same two separate quarter observations, with the spatial cut opening as one moves away from the temporal gap. Take

$$
       b(v)=L v,\quad L>0,\qquad
       t<0,\qquad \frac{x}{h}<n+L\frac{-2t}{h}                    \tag{43}
$$

in the past and its reflection in the future. In §§12–13 $L$ denotes the slope parameter and $Q_{n,L}$ the resulting projection. The original temporal gap is still $h$ and the spatial grid still has step $h$. Use $d=d_j$ with $j$ fixed, $w=\mathcal U d_-\in\mathcal C\cap\mathcal E$, and no invariant spatial component. The physical limits and compact exhaustion precede $L\to\infty$, which in turn precedes the large-$j$ comparison. The subspace condition holds for the sharp errors $d_j$ because

$$
          w=\frac{T(I+P) f_j}{\sqrt2\,\|(I-R)f_j\|}.
$$

### Delaying the entire arms

For $r\ge0$ write $W_r$ for the backward displacement of $X$ by **$rh/2$** in physical time (thus $W_1=W$ of §2). Define $A_r T f=T W_r f$ and let $D_r$ project in $\mathcal E$ onto $\overline{T W_r X}$. The identities of §2 give

$$
 A_r^*A_r=\frac{1-P^{1+r}}{1-P},\qquad
 \Pi_{\mathcal C} A_r=P^{r/2},\qquad
 D_r w=A_r\,\frac{P^{r/2}(1-P)}{1-P^{1+r}}w .                    \tag{44}
$$

For $r=0$ read $A_0=D_0=I$ and the section projection formula on $\mathcal C$. For $r>0$ extend the positive power by zero on the kernel of $P$. The first multiplier lies between $1$ and $1+r$, so $A_r$ is bounded with closed range and the last identity is its ordinary range projection on $w$. In particular no inverse of $I-P$ at the soft edge has been used. Introduce

$$
 a_r(q)=\frac{q^r(1-q)}{1-q^{1+r}},\qquad
 a_0(q)=1,\qquad a_r(1)=\frac1{1+r},\qquad 0<q\le1 .              \tag{45}
$$

Then $\Pi_{\mathcal C}D_r w=a_r(P)w$ and $\|D_r w\|^2=\langle w,a_r(P)w\rangle$. The ranges decrease in $r$, so $D_r w$ is norm continuous by these squared norms. The spectral measure in use has no mass at $q=0$, since $P=e^{-hH}$ on $\mathcal C$. There is no input from a temporal white-noise complement in these identities on $w$.

### Convergence of one moving spatial prefix

For any integers $n_L$ with $n_L/L\to-r$ one has the strong convergence on the indicated vector

$$
           \boxed{\quad
       \mathcal U Q_{n_L,L}^-d_-\ \longrightarrow\ D_{r_+}w ,
                     \qquad r_+=\max(r,0).\quad}                \tag{46}
$$

For the lower inclusion, fix $s>r_+$. Every fixed compact past pattern delayed by $sh/2$ is eventually in the region (43), since the spatial cutoff there tends to $+\infty$. Thus the distance of $D_s w$ to $\overline{T X_{n_L}^b}$ tends to zero by boundedness of $T$ and compact approximation. For $r\le0$ this suffices by $s\downarrow0$.

For the other direction let $0<s<r$. In the part of (43) above time $-sh/2$ the upper bound on $x/h$ tends uniformly to $-\infty$, also for index $n_L+1$. Consequently for every $g\in\mathcal C$,

$$
   \left\|\Pi_{X_{n_L+1}^b}
                 \big(g-W_s P^{s/2}g\big)\right\|\longrightarrow0 .
                                                                    \tag{47}
$$

To prove (47) approximate $g$ in ordinary norm by a bounded compact positive-time pattern. In particular its support has fixed clearance above $-sh/2$. Use [outer shells's exterior estimate (1)](outer-shells.md) with lower plane $-sh/2$, first choosing a fixed large rectangle to make the exterior prediction close to the complete lower-plane prediction. The latter is $W_sP^{s/2}g$ on $g$, by the section representation. Every compact observation of the indicated past region is exterior to this rectangle once $L$ is large. Thus the projection of the difference has arbitrarily small norm by contraction, uniformly on the whole past-region closure. This proves (47) on the original law. It is important here to bound projection on a single past space before treating nearly cancelling odd differences.

For a spatial spectral cutoff $|\theta|\ge\gamma>0$ write $w_\gamma$ for the corresponding part of $w$. Let $z=(I-D_s)w_\gamma$ and $u=(I-S^*)^{-1}z$, with this last inverse only on that cutoff. All operators of (44) commute with $S$. Thus $u\perp T W_s X$. From (44), $T u$ belongs to $\mathcal C+W_s\mathcal C$: after multiplication by $T$, the term $A_s g$ gives $T^2 W_s T^{-1}g$ on the cutoff, and $T^{-1}$ is bounded there by the cone. A vector in that sum perpendicular to $W_s X$ is of the form $g-W_sP^{s/2}g$ for $g\in\mathcal C$. This follows by projecting its first summand onto $W_s X$. Therefore (47) applies to $T u$.

For $f\in X_{n_L}^b$,

$$
    |\langle z,T f\rangle|
       =|\langle T u,(I-S)f\rangle|
       \le C\|\Pi_{X_{n_L+1}^b}Tu\|\,\|Tf\| .                   \tag{48}
$$

Indeed $(I-S)f$ lies in the enlarged region and $\|(I-S)f\|\le C\|Tf\|$ by the cone. Take the supremum over nonzero $Tf$, then remove $\gamma$ using the absence of an invariant component. This proves that the projection of $(I-D_s)w$ tends to zero. Send $s\uparrow r$ on this side and $s\downarrow r$ in the lower inclusion. Norm continuity of $D_s w$ proves (46). This is where omitting a bound on the inverse of the odd representation would have left a gap.

## 13. Signed upper bound and the critical profile

Denote the spectral measure of $P$ on $w$ by $d\rho_w(q)$. It has mass $\|d_-\|^2$. For $N>0$ let $M/L\to N$ through integers $M$, and use just the odd spatial windows

$$
         B_{M,L}^-=\sum_n\|R(Q_{n+M,L}-Q_{n,L})d_-\|^2 .
$$

The limit is

$$
 \begin{split}
     \lim_{L\to\infty}\frac{B_{M,L}^-}{L}
        &=\frac12\int\left[N-q\int_0^\infty
                    \Delta_N(r,q)^2\,dr\right]\,d\rho_w(q),\\
      \Delta_N(r,q)&=a_{(r-N)_+}(q)-a_r(q).                     \tag{49}
 \end{split}
$$

To see this use (46) at $n/L\to-r$. For $r>0$ the limiting difference is $(D_{(r-N)_+}-D_r)w$. For $r\le0$ the limit is zero. Its squared norm at $r>0$ is $\int\Delta_N(r,q)\,d\rho_w$ by nesting, and its sharp-section part is $\Delta_N(r,P)w$. Apply (4) to obtain the integrand in (49). To justify summation, the **unprojected** window squared norms have sum $M\|d_-\|^2$ by the increment orthogonality and the tail result of §10. The integral of their limiting profile is $N\|d_-\|^2$ because $\int_0^\infty\Delta_N(r,q)\,dr=N$ for each $q$. This last integral follows by truncation, using $a_r(q)\to0$, including at $q=1$. On compact ranges the step functions converge by dominated convergence. Equality of total mass leaves arbitrarily little in the tails, which also bounds the projected tails. This establishes (49) without any uniform decay assumption on spatial increments.

Define the probability density of the delay parameter

$$
    f_q(r)=-\partial_r a_r(q)
           =\frac{(1-q)(-\log q)q^r}{(1-q^{1+r})^2},
        \qquad f_1(r)=(1+r)^{-2},\qquad r\ge0 .                   \tag{50}
$$

For each fixed packet the signed correlations in (1), now with the aperture (43), have the following limit as distributions on $r>0$:

$$
 \boxed{\quad
  -\sum_{l\ge1} c_l^{(L)}(d)\,\delta_{l/L}
     \ \longrightarrow\
     \mathcal K_w(r)\,dr,\qquad
  \mathcal K_w(r)=\frac12\int q\int_0^\infty f_q(s)f_q(s+r)\,ds\,
                                                     d\rho_w(q).
       \quad}                                                     \tag{51}
$$

Indeed interpolate $B_{M,L}^-/L$ linearly between $M/L$. The result is $N c_0^{(L)}+2\sum_{l\ge1}(N-l/L)_+c_l^{(L)}$, where $c_0^{(L)}$ denotes the zero coefficient of (1). Its distributional second derivative is $2\sum_{l\ge1}c_l^{(L)}\delta_{l/L}$. The functions are bounded by $N\|d_-\|^2$, so (49) passes to their second derivatives against compactly supported smooth tests. Since $\Delta_N$ integrates $f_q$ over the preceding length $N$, clipped at zero,

$$
     \int_0^\infty\Delta_N(r,q)^2dr
         =\int_0^\infty\!\!\int_0^\infty
                 (N-|u-v|)_+\,f_q(u)f_q(v)\,du\,dv .
$$

Twice differentiating gives twice the positive-lag autocorrelation in (51), proving the sign and factor. This is a result for weighted sums of the actual signed readings. It asserts no pointwise sign at a finite slope.

### The upper estimate

For $q=e^{-b}\in(0,1)$,

$$
   \sqrt q\, f_q(s)(1+s)^2
      =\frac{b}{2\sinh(b/2)}
        \left[\frac{(1+s)\sinh(b/2)}{\sinh((1+s)b/2)}\right]^2
      \le \frac{b}{2\sinh(b/2)}<1 .                              \tag{52}
$$

The inequality is monotonicity of $\sinh z/z$ for $z>0$. Therefore

$$
 \begin{split}
    0\le \mathcal K_w(r)
      &\le \mathcal K_*(r)
          \int\left[\frac{-\log q}{2\sinh((-\log q)/2)}\right]^2
                                                         d\rho_w(q)
         \le \|d_-\|^2\mathcal K_*(r),\\
    \mathcal K_*(r)
      &=\tfrac12\int_0^\infty
             \frac{ds}{(1+s)^2(1+s+r)^2}\\
      &=\frac{r+2}{2r^2(1+r)}-\frac{\log(1+r)}{r^3}.              \tag{53}
 \end{split}
$$

The value at $q=1$ in the bracket is one. The final integral can be evaluated by partial fractions, or by differentiating the critical window below. It approaches $1/6$ as $r\downarrow0$, and $r^2\mathcal K_*(r)\to1/2$ as $r\to\infty$. Bound (53) is an upper comparison **on the interacting Wilson law** in the large-slope limit, with no free-field assumption. For each fixed packet having no $q=1$ component the upper comparison is strict. It need not be uniform in preparation depth.

For the actual normalized $d_j$, $d\rho_w(q)$ is the pushforward under $q=e^{-hE}$ of

$$
      \frac{1+e^{-hE}}{2}\,
       \frac{e^{-2jhE}(1-e^{-2hE})\,d\pi_h(E)}
            {\int e^{-2jhE}(1-e^{-2hE})\,d\pi_h(E)} .            \tag{54}
$$

This follows from the displayed formula for $w$ in §12. By the elementary Laplace tilt it concentrates at $q_*=e^{-hM_*}$ with total mass $(1+q_*)/2$. Consequently the limit $j\to\infty$ of (51), taken after the large-slope limit, is the density

$$
       \frac{(1+q_*)q_*}{4}
                       \int_0^\infty f_{q_*}(s)f_{q_*}(s+r)\,ds. \tag{55}
$$

Bound (52) supplies domination. At zero stress edge this is exactly $\mathcal K_*(r)$. At a positive edge (52) gives a strict factor at every positive $r$. Thus a subcritical upper test against even one nonnegative smooth window of positive mass would exclude the soft branch. The nonuniform strictness for each finite $j$ cannot be used in that way.

There is also a fixed-preparation version measuring the large-$r$ decay of the limiting density. At any one $j$, with no atom at $q=1$, put $b=-\log q>0$. Expanding the positive geometric series in (50) and integrating the common delay gives

$$
 \mathcal K_w(r)=\frac12\int
        b(1-q)^2
        \sum_{m,l\ge1}\frac{ml}{m+l}\,
                        q^{m+l-1} e^{-l b r}\,d\rho_w(q).
$$

The total coefficient is finite by (53) at zero, and all summands have the same sign. The smallest rate in this positive mixture is $hM_*$ in the sense of the lower support edge. All $l\ge1$ give rates at least that large and $m=l=1$ has strictly positive weight at every $0<q<1$. This proves

$$
     \mathcal K_w(r)\le \mathcal K_w(0)e^{-hM_*r},\qquad
     -\lim_{r\to\infty}\frac{\log\mathcal K_w(r)}{hr}=M_* .
                                                                    \tag{55a}
$$

For the second assertion keep any fixed interval of positive mass adjacent to the edge for a lower exponential bound, then decrease its width. The same rate holds after testing translates of a fixed nonnegative nonzero smooth window of compact support. Thus a single preparation suffices for this spatial measurement if the slope limit is taken before the large scaled separation. This is a determination of the edge by a positive density extracted from signed observations. It is not a proof of exponential decay at a positive rate.

For comparison, inserting $q_*=1$ in (49) gives the exact critical window

$$
    \lim_{j\to\infty}\lim_{L\to\infty}
             \frac{B_{\lfloor LN\rfloor,L}^-(d_j)}{L}
               = (1+1/N)\log(1+N)-1 .                          \tag{56}
$$

One can integrate $\Delta_N(1-\Delta_N)$ separately on $0<r<N$ and $r>N$. The two contributions before the outer factor $1/2$ are $\log(1+N)-1+1/(1+N)$ and $(1+2/N)\log(1+N)-1-1/(1+N)$. At this edge the even contribution to the full window has squared norm divided by $L$ at most $N\epsilon_j/2+o_L(1)$, so (56) holds for the full reading as well. In particular the coefficient of $\log N$ is one when $N\to\infty$ last. This is consistent with the leading large-slope part of the angular coefficient (38). The two orders of limits are different, and (53) cannot be transported back to a fixed slope by this argument.

## 14. A stronger obstruction in the original vertical quarters

Return to the original $X_n,Y_n$. The following result uses a **squared** spectral loss, with both spatial directions measured. It gives a different upper test from the right-only cubic bound (21).

Use the real normalized low-angle input $u$ of §5 transported to $\mathcal E$, obtained by cutting $d_-$ at $\nu=\epsilon\log^2(1/\epsilon)$. Here choose

$$
    N=\lfloor\epsilon^{-1/5}\rfloor,\quad M=N^4,\qquad
    v(\delta)=\mathcal U U_\delta\mathcal U^*u,\qquad
    \xi(\delta)=\|(1-P)v(\delta)\|^2,\quad
    I_l=\int w_l \xi\,d\beta .
$$

The integer $l$ in $w_l$ specifies the geometric scale, as in §1. Suppose

$$
                           I_M=O(\log M).                         \tag{57}
$$

The next section gives a sufficient measured bound for (57). There is **no** analogous assumption on the first-moment loss $\ell=\langle v,(1-P)v\rangle$. Then

$$
    \boxed{\quad
      \liminf \frac{1}{\log N}\int w_N
                  \|(I-\Pi_{\mathcal C})v\|^2\,d\beta
                        \ge \frac1{2\pi} .\quad}                 \tag{58}
$$

The component in (58) is the complement of the sharp temporal section in the odd representation. Its image in the ordinary future measurement has half this squared cost. The new point is that increasing the energy within the sharp section cannot remove this cost under (57).

### A zero initial condition

Keep the notation $c,n,E_0$ of §3 with fixed $p_0<1$. Define

$$
 G_k=F_k-p^k c,\qquad g_k=\langle G_k,c\rangle,\qquad
 \psi_k=\langle v,p^k v\rangle,\qquad \psi_0=1 .
$$

Thus $G_0=0$ and the input in the recursion for $G_k$ is the same as in (6). The identity preceding (8) gives

$$
    \|n\|^2\ge\sum_{k<m}
             \big(p_0|g_{k+1}-g_k|^2+a_\nu^2 |g_k|^2\big),
                    \qquad |g_k|\le\sqrt{k\xi} .                 \tag{59}
$$

The lower boundary term has disappeared. One also has

$$
       |\phi_k-\psi_k-g_k|\le C_{p_0}\xi,\qquad
       |\phi_k-\psi_k|\le (1+\sqrt k)\sqrt\xi .                  \tag{60}
$$

Indeed $\|n\|^2\le\xi$ and $\|v-c\|^2\le\xi/(1-p_0^2)^2$. The terms omitted from $g_k$ in the expansion of $\phi_k-\psi_k$ are those with the lower $p$ input, bounded by the geometric series used in (7). For the second estimate sum the terms with $1\le j<k$ by Bessel on the orthogonal spaces $U^j(\mathcal C\cap\mathcal E)$ and use $\|n\|$ as the bound on the last term with $U^k$. The real even function $\psi_k$ takes values in $[0,1]$, and for $k\ge1$

$$
           \int\psi_k\,d\beta\le C(k^{-1}+\nu)                  \tag{61}
$$

by the cone. Evenness follows from the real experiment and a symmetric initial spectral cutoff.

### Poisson averages at two radii

Write $\mathcal P_l=(1-r_l^2)w_l$ and $\mathcal Q_l=2r_l\sin\delta\, w_l$. The absence of negative Fourier modes of $\phi_k$ gives the identity

$$
  \int(\mathcal P_M-\mathcal P_N)\Re\phi_k\,d\beta
       =\int(\mathcal Q_M-\mathcal Q_N)\Im\phi_k\,d\beta .
$$

This follows term by term from the geometric series at radii strictly below one. Since $\psi_k$ is real, (60) and Cauchy imply

$$
   \left|\int(\mathcal P_M-\mathcal P_N)\psi_k\,d\beta\right|
              \le C\sqrt{(k+1)I_M/N}.                            \tag{62}
$$

For the kernel norm, $w_N\le Cw_M$ and $\int\mathcal P_l^2/w_l\,d\beta=1-r_l^2$. Moreover

$$
 \int |\mathcal Q_M-\mathcal Q_N|^2/w_M\,d\beta
       \le \frac{4(r_M-r_N)^2}{1-r_N^2}\le C/N ,
$$

by differencing the two analytic geometric kernels before taking the imaginary part. Finally $1-\psi_k\le k\sqrt\xi$ by spectral calculus, so its $\mathcal P_M$ average is at most $C k\sqrt{I_M/M}$. Thus

$$
       \int\mathcal P_N\psi_k\,d\beta=1+o(1)
                    \quad(1\le k\le N/(\log N)^3).              \tag{63}
$$

The two radii avoid assuming a uniform pointwise continuity modulus at zero angle.

### Two angular intervals

Use the same smoothing $m_L$, $L_N=\lceil(\log N)^2\rceil$, and geometric multiplier $g_N(\delta)=m_L(\delta)/(1-r_N e^{i\delta})$ as in §4. In this paragraph denote the latter multiplier by $G^{\rm mult}$ to distinguish it from the sequence $g_k$. Let $b_k(j)$ be the Fourier coefficients of $G^{\rm mult} g_k$. By (57), $I_N=O(\log N)$, so the first estimate in (60) allows replacing $g_k$ by $\phi_k-\psi_k$ with coefficient error $o(1)$, exactly as in (11). The term from $\phi_k$ is zero at $j=-1$. For the term from $\psi_k$, first omit $m_L$. The coefficient there is real by evenness and equals

$$
        \int \frac{e^{i\delta}\psi_k}{1-r_N e^{i\delta}}\,d\beta
           =\frac{1}{2r_N}\int(\mathcal P_N-1)\psi_k\,d\beta .
$$

Restoring $m_L$ costs $C L_N\int\psi_k\,d\beta$, since the ratio $|1-m_L|/|1-r_N e^{i\delta}|$ is at most $C L_N$. Hence (61)–(63) give

$$
      b_0(j)=0\ \text{for all }j,\qquad
      b_k(-1)=-\tfrac12+o(1)\quad
                  (L_N^2\le k\le N/(\log N)^3).                 \tag{64}
$$

Apply (13) with the input (59); the $\nu$-error is still $o(\log N)$ by the bound on $g_k$ and $\nu N\to0$. Use both the right and left upper quadrants centered at $(-1,0)$, at radii between $L_N^2$ and $N/(4(\log N)^3)$ with harmless rounding margins. Each arc has modulus difference $1/2+o(1)$. Their total Dirichlet cost is at least $(1/\pi-o(1))\log N$. The rectangular grid of half-height costs the factor $1/2$ in passing back to (59). Taking $p_0\uparrow1$ proves (58).

## 15. A two-sided upper test on measured odd increments

Put

$$
       Z_{\rm odd}(l;d)=
          \sum_{|s|\ge l}\sum_i
                   \|M_{i+s}^- R M_i^- d\|^2,\qquad l\ge1 .
$$

These are positive squared norms of the true projected responses. A sufficient condition for a positive stress edge is the uniform upper estimate on an unbounded sequence of depths

$$
     \boxed{\quad Z_{\rm odd}(l;d_j)\le c\,l^{-2}
           \quad(l\ge l_0),\qquad c<1/(64\pi).\quad}              \tag{65}
$$

In particular it suffices to have

$$
      \limsup_{l\to\infty}l^{3/2}\|M_l^- R M_0^-\|
                         <\frac1{8\sqrt\pi} .                    \tag{66}
$$

This improves the power in the odd **operator** test (17). The signed test (16) and the right-only positive displacement test (21) are different. The estimate [NewtonLean (17)](spatial-reveal.md) concerns all increments before the odd restriction.

### Proof

Assume for contradiction that (65) holds on a sequence with $\epsilon\to0$. Write $w=\mathcal U d_-$ as in §6, and for this proof use $U_\delta$ also for the transported modulation on $\mathcal E$. The operator $P$ preserves the increment sum. In fact the decreasing tail consists exactly of spatially invariant vectors in the odd space, by §10 and covariance of the increasing projections. Any spatially invariant vector has constant projection norm under all the spatial translates and the projections increase to the identity. Define

$$
        b_s=\left(\sum_i\|m_{i+s}P m_i w\|^2\right)^{1/2},
                       \qquad s\ne0 .
$$

The compression of $R$ to the odd space is $(I-P)/2$ in (3). Thus

$$
                \sum_{|s|\ge l} b_s^2=4Z_{\rm odd}(l;d)
                               \le 4c/l^2\quad(l\ge l_0).         \tag{67}
$$

On the finite initial range use $\sum_s b_s^2\le1$. Cauchy on each dyad and summation give

$$
      \sum_{|s|\ge l} b_s\le C l^{-1/2},\qquad
      \sum_{1\le|s|\le l}|s|b_s\le C\sqrt l .
$$

For integer $K\ge2$ write $r=1-1/K$, $k_u=r^u\mathbf1_{u\ge0}$. Parseval on the commutator multiplied by the geometric kernel gives

$$
 \begin{split}
 E_K&=\int w_K\|[P,U_\delta]w\|^2\,d\beta
       =\sum_n\left\|\left[P,\sum_i k_{n-i}m_i\right]w\right\|^2\\
    &\le\sum_{u\in\mathbb Z}
            \left(\sum_{s\ne0}|k_{u+s}-k_u|b_s\right)^2 .
 \end{split}                                                     \tag{68}
$$

For the inequality project to output increment $j$, take $u=n-j$, then use the triangle inequality in the square sum over $j$. This is the geometric primitive version of the increment commutator estimate in [NewtonLean §5](spatial-reveal.md).

We spell out the leading coefficient. For $u=-l<0$ the inner sum is $\sum_{s\ge l}r^{s-l} b_s$. In $1\le l\le K$ it is bounded by $\sum_{s=l}^K b_s$ plus an error of squared sum $O(1)$ by the dyadic bound. For $l>K$ its squared sum is $O(1)$ by convolution with the geometric kernel, whose $\ell^1$ norm is $K$, against the $O(1/K)$ norm of the tail in (67).

For $u\ge0$, the terms crossing the jump are $r^u\sum_{s>u}b_{-s}$. As above these are bounded by $\sum_{s=u+1}^K b_{-s}$ when $u<K$, up to a total squared error $O(1)$. For $u\ge K$ use $C r^u/\sqrt{u+1}$. The terms staying on the same side have squared sum $O(1)$. Indeed the positive displacements cost $r^u\sum_{s>0}\min(1,s/K)b_s\le C r^u/\sqrt K$. Negative displacements of size $s\le u\le K$ cost at most $C/\sqrt K$ by the first moment bound above. For $u>K,\ s\le u/2$ use $r^{u/2}\sum_s\min(1,s/K)b_{-s}$. For $u>K,\ u/2<s\le u$ use the geometric convolution against the tail beyond $K/2$ in (67). None of these constants grows with $j$.

For either sign the finite Hardy inequality

$$
       \sum_{l=1}^K\left(\sum_{s=l}^K b_{\pm s}\right)^2
                     \le4\sum_{s=1}^K s^2 b_{\pm s}^2
$$

follows by writing the left side as $\sum_l l(B_l^2-B_{l+1}^2)$ for its tail sums $B_l$, and using $2\sum_l l b_{\pm l}B_l$ and Cauchy. By (67), $\sum_{1\le|s|\le K} s^2 b_s^2\le 8c\log K+O(1)$ by summation by parts. Thus

$$
                         E_K\le 32c\log K+O(\sqrt{\log K}+1).
                                                                    \tag{69}
$$

We have $\|(1-P)w\|^2\le\langle w,(1-P)w\rangle\le\epsilon$. In the weighted $L^2$ norm of (68), replacing the commutator by $(1-P)U_\delta w$ up to sign therefore costs at most $\sqrt{\epsilon/(1-r^2)}$. For $K=N,M$ of §14 this tends to zero. Truncating the initial angle as in §5 can only decrease this last integrated square before renormalizing by $1+o(1)$. This proves (57) and $I_N\le (32c+o(1))\log N$. But $\xi\ge\|n\|^2$ pointwise, so (58) requires $32c\ge1/(2\pi)$, as claimed. Finally the two opposite operator blocks in (66) have equal norms by translation and adjoint. Using $\sum_i\|M_i^-d\|^2\le1$ and $2\sum_{s\ge l}s^{-3}\sim l^{-2}$ proves the stated sufficient operator condition.

### A required directional asymmetry

The same commutator proof can use $p=\sqrt P$ in place of $P$. Define

$$
       Z_{\rightarrow}(l)=\sum_{s\ge l,i}\|m_{i+s}p m_i w\|^2,
       \qquad
       Z_{\leftarrow}(l)=\sum_{s\ge l,i}\|m_{i-s}p m_i w\|^2 .
$$

By (5) and the direction of the filtration $Z_{\rightarrow}$ is exactly the rightward tail $Z$ in §6. The left tail is a measurement of the sharp prediction $p$, with no such replacement by $U$. If the sum of these tails is at most $c/l^2$, the estimate in (69) for $p$ reads $8c\log K+O(\sqrt{\log K}+1)$, since (67) no longer has the factor four. This implies (57) by $1-P\le2(1-p)$ on the common spectral resolution. In (58) one uses $\|n\|\le\|(1-p)v\|$ without that factor two. Hence the sufficient coefficient for the sum of these tails is $c<1/(16\pi)$.

In particular, on a soft sequence on which $Z_{\rightarrow}(l)=O(l^{-3})$ uniformly, even with a large constant, one must have

$$
          \limsup_{\substack{j\to\infty\\ l\to\infty}}
                   l^2 Z_{\leftarrow,j}(l)\ge\frac1{16\pi}.      \tag{69a}
$$

The limits in (69a) are a joint upper limit, since the argument rules out a uniformly smaller upper bound on the two tails. Self-adjointness equates opposite block **operator norms**, but it does not equate their squared responses on these particular input vectors. Thus a right tail at the critical cubic order requires a distinct larger left response.

## 16. A single delayed step and a finite signed average

The large-slope comparison of §§12–13 has a discrete variant requiring only two window lengths. Here the symbol $L$ is a positive integer. Put the spatial cut at $nh$ for the past interval $-h/2\le t<0$, and at $(n+L)h$ before that interval, with the time-reflected future region. Use the open union of $t<0,\ x<nh$ and $t<-h/2,\ x<(n+L)h$ for the compact past observations. This prescription permits arbitrary nonlinear use within that past region. It is an alternative aperture to the continuous superadditive one of §10.

At fixed $j$, let $Q_{n,L}$ denote these projections, $c_l^{[L]}$ their odd signed coefficients, and $B_{m,L}^-$ their odd window norms. The strong limit in (46) now has three values:

$$
    \lim_{n/L\to-r,\ L\to\infty}
             \mathcal U Q_{n,L}^-d_-=
   \begin{cases}
        w & r<0,\\
        D_1 w & 0<r<1,\\
        0 & r>1 .
   \end{cases}                                                    \tag{70}
$$

For the middle case every compact reading in the whole past delayed by $h/2$ is eventually included. The shallow portion retreats to spatial infinity. Apply (47)–(48) directly at $s=1$ on every fixed rectangle with bottom $-h/2$; the whole observation is exterior to it for large $L$, including at the bottom face. For $r>1$ the entire observation is contained in the original vertical quarter with spatial index $n+L\to-\infty$, whose tail has no overlap with $d_-$. The positive inclusion for $r<0$ is immediate.

The two parts $D_1w,(I-D_1)w$ are orthogonal. Thus the convergence of unprojected masses used in (49) justifies summation for the stepped aperture too. For a window of width $L$ the two transitions contribute separately. For width $2L$ there is one more interval of length $L$ on which the whole $w$ contributes. By the finite window identity,

$$
 \begin{split}
   \mathcal B_L(d)
     &:=-\sum_{l=1}^{2L-1}\left(1-\frac{|l-L|}{L}\right)c_l^{[L]}(d)
              =\frac{B_{L,L}^-}{L}-\frac{B_{2L,L}^-}{2L},\\
   \lim_{L\to\infty}\mathcal B_L(d_j)
     &= -\Re\langle R\mathcal U^*(I-D_1)w,\,
                                     R\mathcal U^*D_1 w\rangle\\
     &=\frac12\int q\,a_1(q)(1-a_1(q))\,d\rho_w(q)\\
     &=\int\frac{q^2}{4(1+q)}\,d\sigma_j(q) .                   \tag{71}
 \end{split}
$$

Here $\sigma_j$ is the probability measure in (54) before multiplication by $(1+q)/2$. The second line of (71) uses the **negative** of the mixed term, and the third uses orthogonality before applying $R$. This verifies both factors of two. In particular

$$
       0\le \lim_{L\to\infty}\mathcal B_L(d_j)\le\frac18,
   \qquad
       \frac{\epsilon_j}{8}
           \le\frac18-\lim_{L\to\infty}\mathcal B_L(d_j)
           \le\frac{3\epsilon_j}{16}.                            \tag{72}
$$

Indeed the deficit integrand is $(1-q)(1+2q)/(8(1+q))$. In the limit $j\to\infty$, the answer is $q_*^2/(4(1+q_*))$. It reaches $1/8$ exactly on the zero-edge branch. The integrated upper bound (72) uses no estimate on any unmeasured spectral residue. Its strictness at unbounded preparation depth would be equivalent to an energy loss, so it does not yet separate the interacting theory from the critical case.

For instance, an upper bound $0<C<1/8$ on this triangular statistic in the stated limits would give

$$
       q_*\le 2C+2\sqrt{C^2+C}<1,\qquad
       \Delta_\alpha\ge -\frac{\log(2C+2\sqrt{C^2+C})}{2h}
$$

under the same phase support and charge assumptions as [NewtonLean (12)](spatial-reveal.md). This follows by solving the quadratic inequality for $q_*$ and using the comparison $\Delta_\alpha\ge M_*/2$.

## 17. Individual signed coefficients in the full-quarter scalar control

The bounded primitive comparison (26) was sufficient for the logarithmic window cost. To identify the individual signed coefficients we need to keep track of the spatial projection itself. This section does so for the odd first chaos of §§7–8. The limit in the scalar model is

$$
       \lim_{\kappa\downarrow0}c_l(d_\kappa)
                =-\frac{3}{4\pi l^2}+o(l^{-2})
                                      \quad(l\to\infty).         \tag{73}
$$

In particular (16) is sharp as a threshold based on just these assumptions. The packet limit comes first.

### A change of spatial coordinates respecting all prefixes

In the reference space of §7 use cells $n h<u<(n+1)h$ and transform their indices by $\sum_n e^{in\theta}$. At a fixed $m$ the value space is $\mathcal V=L^2((0,h);L^2(dq))$. The unitary from it to the continuous-momentum aliases is

$$
   (J_\theta f)_l(q)=h^{-1/2}\int_0^h
                        e^{i(\theta+2\pi l)s/h} f(s,q)\,ds,
    \qquad \xi_l=(\theta+2\pi l)/h .
$$

This follows by splitting the continuous Fourier integral into cells. The exact inner product has weight

$$
     M_m(\theta)=J_\theta^*
             \operatorname{diag}_l M_-(\xi_l,m) J_\theta ,
$$

with (23). The cyclic permutation of the aliases makes the weight periodic. Its bounds are $I/2\le M_m\le I$. It is uniformly Lipschitz in $\theta$ by §7, and $M_m\to M_0$ in uniform operator norm as $m\to0$. For the latter, work near the single small alias using $1-b_-=O(a_0^2 E^2)$; away from it the explicit modes converge uniformly by the uniform $C/E$ derivative estimate in $m$.

There is a bounded invertible multiplier $D_m$ with $D_m^*D_m=M_m$ carrying the exact filtration to the ordinary cell filtration. Both $D_m$ and its inverse preserve every prefix. To see this take the orthogonal difference, in the $M_m$ inner product, of the spaces supported on cells $n\le0$ and $n\le-1$. This difference is isomorphic to $\mathcal V$ by the quotient that reads cell zero. The equivalence of norms proves the isomorphism, and its polar decomposition gives a unitary identification. Translating this identification gives an isometry onto the full ordinary sequence space. The differences are complete because the norms are equivalent to the original ones, so the decreasing intersection is zero and the increasing union dense. The isometry intertwines the bilateral shifts and hence is a multiplier in the index Fourier variable. For example apply it to constant vector functions and then use commutation with scalar trigonometric polynomials, with the pointwise norm bound obtained by testing on scalar indicator functions. The prefix property says that both multiplier symbols have powers only of $e^{-i\theta}$. These constructions may be taken measurably in $m$ by the explicit projection formula of §7 on the fixed cell subspaces and continuous functional calculus for the positive operators in the quotient identification.

### Regularity of this change of coordinates

We give details to control its behavior at the zero alias. Write $z=e^{-i\theta}$ in the following elementary analytic argument. A symbol with only nonnegative powers of $z$ and bounded operator norm on the circle has a bounded analytic extension to the disk by Poisson integration. This applies to $D_m,D_m^{-1}$, uniformly. For $D=D_m$, $M=M_m$, write $D_t(\theta)=D(\theta+t)$ and similarly for $M_t$. The identity

$$
       D_t^{-*}(M_t-M)D^{-1}
           =D_t D^{-1}-(D D_t^{-1})^*                           \tag{74}
$$

separates the analytic and anti-analytic terms. The analytic first term has disk-center value $I$ since rotating the circle leaves its constant coefficient unchanged in both analytic factors. At radius $\rho<1$ the strictly positive powers projection costs $O(1+|\log(1-\rho)|)$ in supremum norm, by the $L^1$ integral of the geometric kernel. Applying that projection to (74) and using the Lipschitz estimate shows

$$
        \|\partial_\theta D(\rho e^{-i\theta})\|
                              \le C(1+|\log(1-\rho)|).
$$

On $\rho>1/2$ the radial derivative satisfies the same bound up to a constant by analyticity. Integrating out to the circle and comparing neighboring angles first at radius $1-|\Delta\theta|$ gives uniform $C^\alpha$ bounds for all fixed $0<\alpha<1$. The same holds for the inverses by inversion. All norm estimates follow by the scalar Cauchy formulas on matrix elements and tangent duality.

On Hölder boundary symbols the positive powers projection sends $C^\alpha$ to $C^{\alpha'}$ for any $0<\alpha'<\alpha<1$, also for operator coefficients. Indeed subtract the value at the singular point in the Cauchy integral. The portion within distance $2d$ costs $C d^\alpha$; differences at points distance $d$ on the remainder cost at most $C d^\alpha(1+|\log d|)$ using the common integration variable for relative angles. This proves the claimed continuity and justifies taking limits of difference quotients in a smaller Hölder exponent.

At $m=0$ the symbol $M_0$ is $C^{2,\alpha}$ for some $\alpha>0$. At the small alias the derivatives of $\eta_{\xi,0}$ of orders $j=1,2,3$ are bounded on either side by $C_j|\xi|^{1/2-j}$ near zero. This follows by the same integral as in (24), with denominator raised to $j+1$ and the smooth one-sided normalizer. Since $1-b_-$ has leading order $\xi^2$ with the same quadratic coefficient on both sides, the second derivative of its product with $\mathcal P_\eta$ is continuous and its third derivative is $O(|\xi|^{-1/2})$ off zero. The other aliases have bounded derivatives through order three. The $J_\theta$ and their inverses are smooth in operator norm by the bounded cell length. Dividing (74) by $t$, projecting and taking the limit shows that $D_0$ is $C^{1,\alpha'}$ for some smaller exponent. Indeed the left side converges to $D_0^{-*}M_0'D_0^{-1}$ and the analytic projection gives $D_0'D_0^{-1}$. Differentiating that identity once more gives $D_0\in C^{2,\alpha''}$ for some $\alpha''>0$.

Finally choose the constant left unitary of each $D_m$ so its value at the **boundary angle** zero is $M_m(0)^{1/2}$. In (74) replace $M_t,M$ by $M_m,M_0$ and the corresponding factors. The left side tends to zero in a smaller Hölder norm by the uniform estimates and uniform convergence. Hence the nonconstant analytic part of $D_m D_0^{-1}$ tends uniformly to zero. Evaluation at angle zero fixes the remaining constant, and $D_m\to D_0$ uniformly. Only the limiting factor needs the second derivatives.

### The cusp of the exact signed multiplier

The true modulation is ordinary multiplication by cell phases after the transformation $D_m$. In Fourier variables this is a shift of the angle and a common phase caused by numbering the first cell. That phase cancels from the quadratic form. The input of (27) lives in the zero alias for small $\kappa$, with direction tending uniformly to $\eta_{0,0}$ on its support. Define the vector of output aliases at angle $\theta$ by

$$
       z(\theta)=J_\theta D_0(\theta)^{-1}
                       D_0(0)J_0^*(\mathbf e_0\otimes\eta_{0,0}),
$$

where $\mathbf e_0$ is the zero alias. It has unit norm in the diagonal weight (23). By (28) the limiting signed multiplier, up to reversing its angle, is

$$
       \Lambda(\theta)=\frac12\left[
          1-\sum_l e^{-h|\xi_l|} b_-(|\xi_l|)
                         |\langle\eta_{\xi_l,0},z_l(\theta)\rangle|^2
                              \right].                            \tag{75}
$$

Indeed the uniform multiplier convergence permits taking the packet limit at each fixed modulation, with the normalization in (27). The integrands are bounded by the ordinary squared norm, giving convergence of each fixed Fourier coefficient. Periodicity includes the alias identification. The terms off the zero alias are $C^2$ near zero, their sum there is $O(\theta^2)$, and away from zero the whole expression is $C^2$. These assertions use $z\in C^2$ in the alias Hilbert space, with the exponential weights summable in $l$ with the needed derivatives.

At the zero alias $z_0(\theta)=\eta_{0,0}+\theta z_0'(0)+O(\theta^2)$. The real part of the inner product of $z_0'(0)$ with $\eta_{0,0}$ vanishes by normalization in (23), since $b_-'(0)=0$. Thus by (24) and (29) the squared overlap in (75) at this alias is $1-|\theta|/2+O(|\theta|^{3/2})$. Its second derivative off zero is integrable near zero. In detail the terms with $z_0(\theta)-\eta_{0,0}$ have second derivatives bounded by $C(1+|\theta|^{-1/2})$ by the mode derivative estimates just proved. For the unperturbed overlap the real part was evaluated in §8. The imaginary part there has size $O(|\theta|(1+|\log|\theta||))$, first derivative $O(1+|\log|\theta||)$ and second derivative $O(1/|\theta|)$, by differentiating the integral in §8 on either side of zero. Its square has integrable second derivative.

Consequently $\Lambda(\theta)=3|\theta|/4+O(|\theta|^{3/2})$, with derivative jump $3/2$ and absolutely integrable classical second derivative on the punctured circle. Twice integrating the Fourier coefficient by parts leaves the jump contribution $-3/(4\pi l^2)$ plus $o(l^{-2})$ by the Riemann–Lebesgue lemma. This proves (73). The decisive feature for the scalar control is the quadratic agreement of the Dirichlet restriction and its Robin reference at small momentum. Simply treating the spatial prefix as the prefix of a time-zero measurement would instead give the endpoint coefficient.

## 18. The two directions of displacement in the scalar control

The same representation checks sharpness of the **rightward** coefficient (21) and shows what can obstruct strengthening it by symmetry. Continue with the true full spatial quarters, and first shrink the packet at each fixed lag. If $C_l^{\to}=\sum_i\|m_{i+l}p m_i w\|^2$ and $C_l^{\gets}$ uses $i-l$, then

$$
       \lim_{\kappa\downarrow0} C_l^{\to}
             =\frac{1+o(1)}{\pi^2 l^4},\qquad
       \lim_{\kappa\downarrow0} C_l^{\gets}
             =\frac{1+o(1)}{4\pi l^3}\qquad(l\to\infty).          \tag{76}
$$

Here the choice of direction refers to increasing spatial cut index. Thus the tail of the limiting right-hand distribution is asymptotic to $1/(3\pi^2 l^3)$; the left-hand one to $1/(8\pi l^2)$. These statements do not exchange the infinite tail and packet limits.

Indeed in the coordinates of §17 the half-step multiplier is

$$
     p_m(\theta)=D_m(\theta)J_\theta^*
      \operatorname{diag}_l(e^{-h E_l/2}\mathcal P_{\eta_{\xi_l,m}})
                                       J_\theta D_m(\theta)^{-1},
              \qquad E_l=\sqrt{\xi_l^2+m^2}.
$$

Its $l$-th Fourier coefficient for $e^{il\theta}$ sends a cell input $i$ to $i+l$. The squared sum in $i$ is the integrated squared norm of this coefficient applied to the transformed packet, by Parseval. The uniform factor convergence and (24) therefore give the limiting values at fixed $l$ as squared norms of coefficients of the single column $p_0(\theta)u_0$, where $u_0=D_0(0)J_0^*(\mathbf e_0\otimes\eta_{0,0})$. Here $p_0(\theta)$ means transverse mass zero in the displayed multiplier, distinct from the scalar threshold of §3.

Write $\eta_0=\eta_{0,0}$ and $A(\theta)y=D_0(\theta)J_\theta^*(\mathbf e_0\otimes y)$. The map $A(0)$ is isometric since the odd weight at that alias is one. At the small alias put

$$
       t_\theta(q)=\eta_0(q)\frac{q}{q+i\theta/h},\qquad
       \eta_{\theta/h,0}=(1+|\theta|/2)^{1/2} t_\theta .
$$

The scalar prefactor of
$A(\theta)t_\theta\langle t_\theta,z_0(\theta)\rangle$ in the column is $e^{-|\theta|/2}(1+|\theta|/2)=1+O(\theta^2)$. There is **no** linear cusp in this prefactor. This uses precisely the outward displacement by half the temporal gap. With $\chi$ a smooth cutoff equal to one near zero and supported inside the angle interval, the column equals

$$
     \chi(\theta) A(0)
              \left[t_\theta+
                 \eta_0\langle t_\theta-\eta_0,\eta_0\rangle\right]
         +\text{a remainder with integrable second derivative}.   \tag{77}
$$

For the remainder, use the $C^2$ regularity of $A,z_0$ and
$\|\partial_\theta^j(t_\theta-\eta_0)\| \le C|\theta|^{1/2-j}$ for $0\le j\le2$. The scalar $\langle t_\theta-\eta_0,\eta_0\rangle$ costs $C|\theta|(1+|\log|\theta||)$ with derivatives as in §17. Thus products of the two differences have second derivatives $O(|\theta|^{-1/2}(1+|\log|\theta||))$. Terms with a smooth factor vanishing to first order have the same integrability. Smooth first derivatives across zero agree, and all other aliases are regular. Two integrations by parts then give a vector coefficient error $o(l^{-2})$, by approximation of the integrable vector derivative by simple functions.

The whole-line inverse Fourier transform of $q/(q+i\theta/h)$ in our convention has coefficients on the negative side only, by

$$
         \frac{q}{q+i\theta/h}
            =\int_0^\infty hq\,e^{-h q s}e^{-i\theta s}\,ds .
$$

After localizing by $\chi$, the negative $l$ coefficient of $t_\theta$ is $h q e^{-h q l}\eta_0(q)$, up to a rapidly decreasing $L^2(dq)$ error. The positive coefficient is rapidly decreasing. For a direct justification, subtract the whole-line transform. Away from the cutoff neighborhood the derivatives of order $j\ge2$ of the omitted part are integrable in the vector norm, bounded at infinity by $C_j|\theta|^{-j}$, and the function itself tends to zero there by dominated convergence. Integration by parts in the Fourier transform away from frequency zero proves the claimed error to arbitrary order. The scalar term in (77) has the **opposite** direction by conjugation in the first slot.

Since $|\eta_0(q)|^2=2/[\pi a_0(q^2+a_0^{-2})]$, the negative coefficient has squared norm

$$
    \int_0^\infty h^2 q^2 e^{-2h q l}|\eta_0(q)|^2\,dq
          \sim \frac{a_0}{2\pi h l^3}=\frac1{4\pi l^3}.
$$

The positive coefficient is in the direction $A(0)\eta_0$, of length

$$
          \int_0^\infty hq e^{-h q l}|\eta_0(q)|^2\,dq
              \sim\frac{2a_0}{\pi h l^2}=\frac1{\pi l^2}.
$$

Both limits follow by scaling $q$ by $1/(hl)$. This proves (76). The first chaos demonstrates why a scalar signed upper estimate and an operator-norm upper estimate need not have the same power. Large reverse responses can lie almost perpendicular to the input that attains the signed coefficient.
