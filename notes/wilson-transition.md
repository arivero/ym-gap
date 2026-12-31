# Can a sharp transition exhaust the upward gap estimate?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](wilson-transition.pdf) · [One Wilson step](wilson-step.md) · [Induction criterion](rank-guide.md#3-a-conditional-induction-in-three-lines)

Yes, if a new component of the law carries a sufficiently slow signal. A diverging variance of the action derivative alone is insufficient. Here we estimate its integrated contribution on the actual straight Wilson comparison. The remaining test concerns the change in the **difference of two normalized readings at fixed action derivative**. No uniform smoothness of the pressure across a transition is needed.

## 1. The measured force on the upward segment

Take the [four-color comparison (1)–(4)](four-to-three.md#3-the-force-left-to-estimate), including its fixed interface mark. Start frozen, at large hopping $\kappa_R$, and move toward the larger group at $\kappa_L$. The calculation works also at other fixed color numbers with the same scaling of the straight segment. Keep all temporal terms and both arcs of the torus. Put $N$ equal to the larger color number, $\mathcal V=L^4$ and

$$
 \begin{split}
      S&=\sum_f(1-\Re\operatorname{tr}U_f/N),\\
      V&=\sum_{e=xy}(1-\Re z_x^\dagger U_e z_y),\\
      dP_\kappa&\propto\exp[-b(\kappa) S-\kappa V]\,dP_{\rm Haar}.
 \end{split}
$$

The reference includes independent uniform unit vectors. Use normalized traces, so $b$ includes the factor $N$ relative to the original path. Write $B$ for the large scale of its Wilson coefficients. Assume $b$ is affine, $b\asymp B$, $|\alpha|=|db/d\kappa|\le C$, $0\le\kappa_L<\kappa_R\le C B$. Use the actual finite coefficients. For increasing upward coordinate $t=\kappa_R-\kappa$, the derivative of the unnormalized log weight is $\mathcal V X$ with

$$
                    X=\frac{V+\alpha S}{\mathcal V}.              \tag{1}
$$

The two terms have opposite signs on the three-to-four path. This intensive real variable lies in a fixed bounded interval. Its conditional law of the fields, given $X=x$, is **independent of $t$**. Indeed the Radon–Nikodym derivative from the initial point is a function of $X$ alone. No equivalence of ensembles is used.

## 2. A uniform pressure bound through intermediate hopping

On the isotropic returning torus with $\log B=O(L)$ we obtain

$$
    \boxed{\quad b\,\mathbb E(1-p_f)
       +\kappa\,\mathbb E(1-\Re z_x^\dagger U_e z_y)\le C_N .\quad} \tag{2}
$$

Constants can also depend on the comparison ratios and the bound on $\log B/L$. This improves the logarithmic estimate in [the slice calculation, Section 3](wilson-step.md#3-the-other-term-of-the-induction-force) throughout the middle, including $\kappa$ growing with $B$.

**Proof.** Write $D=N^2-1$ and $m=2N-1$. Use the Wilson partition comparison of [the end windows](sphere-windows.md#2-wilson-inputs-on-the-unmodified-measures), retaining the entropy of the vector integral at both ends. With probability Haar measures, the partition function satisfies for $b\ge 1$

$$
 Z(b,\kappa)\ge e^{-C_N\mathcal V}
         b^{-D(3\mathcal V+1)/2}(1+\kappa)^{-m\mathcal V/2}.
$$

Fix a maximal gauge tree. Haar invariance leaves $3\mathcal V+1$ independent Haar links in the reference and the vectors are still uniform. Put the unfixed links in balls of radius proportional to $b^{-1/2}$ at identity and all vectors in a ball of radius proportional to $(1+\kappa)^{-1/2}$ at the same pole. The action per site is bounded since $\kappa/b$ is bounded. The displayed powers are the corresponding local volume powers.

For the upper comparison keep just a spanning tree of the vector bonds at fixed links. Integrate leaves first. Each factor is bounded by $C_N(1+\kappa)^{-m/2}$ at half hopping, by the spherical cap integral. Next keep only temporal plaquettes between successive slices of an open time chain. At fixed time links, successive spatial link integrals give $3\mathcal V(1-1/L)$ factors bounded by $C_N b^{-D/2}$ at half coupling. The latter follows from quadratic vanishing of the defect only at identity. All omitted defects are nonnegative. Hence

$$
 Z(b/2,\kappa/2)\le e^{C_N\mathcal V}
         b^{-3D\mathcal V(1-1/L)/2}(1+\kappa)^{-m(\mathcal V-1)/2}.
$$

The log ratio per site costs $O_N(1+(\log B)/L)$. Jensen bounds the expected full action by twice the log ratio, proving (2) by symmetry.

**Two consequences.** For the one-step increments of the spatial sums in [equations (1) and (4)](wilson-step.md) we have $D_P=O_N(B^{-2})$ and $D_Q=O_N(\kappa^{-2})$ for $\kappa\ge1$. Thus the integrated square root of the plaquette increment times the actual coupling variation is bounded independently of the cutoff. The hopping term has at most a logarithmic cost by this argument.

For the complete spacetime force, with $p(t)=\mathcal V^{-1}\log Z$, differentiation gives $p'=\mathbb E_t X$ and $p''=\mathcal V\operatorname{Var}_t X$. In particular $|\mathbb E_t X|\le C_N/(1+\kappa)$ by (2) and boundedness. For every subinterval $I$ with $\kappa\ge K$,

$$
    \int_I\mathcal V\operatorname{Var}_t X\,dt
      =\mathbb E_{\rm end}X-\mathbb E_{\rm start}X
      \le \frac{2C_N}{1+K}.                                        \tag{3}
$$

This includes the temporal zero frequency. The decay in $K$ matters over a segment of length of order $B$. Even a very narrow peak counts in the left side.

## 3. Comparing two marks at fixed force

Use bounded, parameter-independent, possibly signed products $F_j$ at blank delay $jh$. Assume $A_j(t)=\mathbb E_t F_j>0$, with $U_j=1+\log(A_j/A_{2j})\ge1$ throughout. These are the [reflected readings](doubling-ratio.md#1-work-with-the-surviving-signal). Define

$$
 \begin{split}
   f_j(x)&=\mathbb E[F_j\mid X=x],\\
   H_{t,j}(x)&=\frac1{U_j(t)}
       \left(\frac{f_j(x)}{A_j(t)}-\frac{f_{2j}(x)}{A_{2j}(t)}\right),\\
   \partial_t\log U_j&=\mathcal V\operatorname{Cov}_t(X,H_{t,j}(X)).
 \end{split}                                                       \tag{4}
$$

The last line follows by differentiation of the canonical means. Only the normalizations in $H$ vary with $t$. Conditioning on a scalar can destroy reflection positivity. No sign is imposed on the two conditional means. Translating either mark pair over the torus before conditioning leaves its conditional mean unchanged.

**Sufficient bound allowing growth with hopping.** Suppose for independent values $x<y$ from the force law, almost surely,

$$
     H_{t,j}(x)-H_{t,j}(y)\le L_j(\kappa)(y-x),\qquad L_j\ge0.
$$

On this upward path decreases of $H$ are the costly sign. With an independent copy of $X$, the covariance equals half the mean product of the two differences. Thus the loss $[-\partial_t\log U_j]_+$ is at most $L_j(\kappa)\mathcal V\operatorname{Var}_t X$. By (3) the whole cost satisfies

$$
 \int[-\partial_t\log U_j]_+dt
 \le 2C_N\left(\sup_{[0,1]}L_j+
       \sum_{l\ge0}2^{-l}\sup_{[2^l,2^{l+1}]}L_j\right).          \tag{5}
$$

Take suprema only on the segment, zero on empty pieces. For instance growth as $(1+\kappa)^{1-\epsilon}$ at any fixed $\epsilon>0$ with uniform coefficient suffices. So does linear growth divided by $(1+\log(1+\kappa))^{1+\epsilon}$. The pressure estimate alone would allow a cost proportional to $\log B$ for linear growth.

## 4. A test allowing jumps

A common downward change of bounded size across a phase boundary need only be paid once. Suppose on a parameter interval there is a positive finite measure $\lambda_j$ independent of $t$ there, with

$$
               H_{t,j}(x)-H_{t,j}(y)\le\lambda_j([x,y))
                      \qquad (x<y).
$$

It may have atoms and need only dominate for almost every pair. Use $q_t(r)=P_t(X>r)$. Then

$$
    \boxed{\quad\int_I[-\partial_t\log U_j]_+\,dt
       \le\int [q_{\rm end}(r)-q_{\rm start}(r)]\,d\lambda_j(r)
       \le\lambda_j(\mathbb R).\quad}                             \tag{6}
$$

Indeed the derivative with respect to the upward parameter satisfies

$$
       \partial_t q_t(r)=\mathcal V\operatorname{Cov}_t
                                 (X,\mathbf1_{\{X>r\}})\ge0 .
$$

For each $x<y$ the difference of the two indicators is one precisely for $x\le r<y$. Use the independent pair formula in (4), integrate the resulting positive majorant over $r$ and then over $t$. This proves (6). A jump located at a different force at every parameter requires a common majorant or subdivision. Its cost cannot simply be counted once by declaring it a single phase change.

The two bounds can be added if the sum of their right-hand majorants is needed for the same pair. One may also allow a positive residual $R_t(x,y)$ for $x<y$. It costs at most

$$
    \int dt\,\mathcal V\int_{x<y}(y-x) R_t(x,y)\,dP_t^X(x)dP_t^X(y)
$$

by the same calculation, with $P_t^X$ the law of $X$. This permits exceptional pairs when the weighted integral is controlled. An estimate just for typical pairs without such a remainder can fail after normalization.

**Conditional induction.** If the combined cost is bounded by $C$ in the ordered upper limits along unbounded delays, the attenuation after release is at least the initial attenuation times $e^{-C}$ in the limiting rate comparison. Under the [endpoint, charge and matching hypotheses](rank-guide.md#3-a-conditional-induction-in-three-lines), including the other segments in the total cost, this gives $\Delta_{\rm out}\ge e^{-C}\Delta_{\rm in}/2$. Take the mesh limit first on each returning torus, then the volume and mark limits at fixed delays. The integrated bounds precede these limits.

## 5. A phase change with and without a lost gap

Take a two-value example $X=0,1$ with $P_t(X=1)=(1+e^{-\mathcal V t})^{-1}$ for $-1\le t\le1$. The variance in (3) multiplied by volume peaks at $\mathcal V/4$. For a signal with identical conditional readings, $H_{t,j}=0$ and the cost is exactly zero. Even disjoint limiting laws can be harmless.

Instead let $f_j(0)=e^{-jhM}$ and $f_j(1)=(1+j)^{-5}$. Both are positive Laplace readings, the latter from the density $u^4e^{-u}/24$ in dimensionless energy. Take the volume limit at fixed delay. The log attenuation drops by

$$
            \log j + \log\frac{hM}{1+5\log2}+o(1).
$$

The integrated force variance stays below one. Thus the conditional height needed in (6) must diverge. The power is motivated by the [two-sound-wave signal](soft-glue.md#4-one-phonon-and-a-pair-at-opposite-momenta). The example is an exponential family test, without any assertion that the Wilson path realizes its two phases.

**Open estimate.** Compare the normalized measurements at nearby values of (1), first on each factor-of-two hopping interval. Equations (3) and (6) pay for the changing probability law, even through a transition. The two-delay conditional difference in (4) can still be large when either reading is small. Neither the sphere estimate nor the pressure calculation bounds its adverse change. This is the remaining hypothesis in (5) or (6) for the actual Wilson marks.
