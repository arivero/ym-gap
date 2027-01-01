# How much can a whole Wilson slice change in one step?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](wilson-step.pdf) · [Rank guide](rank-guide.md) · [Wilson path](four-to-three.md)

A sudden change with the number of colors would matter for gap induction if a large susceptibility were carried by slow gluonic fluctuations. To test that explanation, one needs an upper bound on the fast contribution. Here is a bound for an entire spatial sum, at every hopping strength of the fundamental sphere interpolation. Its constant is independent of the volume. It also works on the returning torus before taking any limit.

Let $b$ multiply the **normalized** real plaquette trace, so $b$ here is $N$ times the coefficient in [the four-color path (1)](four-to-three.md#1-which-dependence-between-the-groups). Use one spatial orientation, spatial volume $W$ in sites, periodic sides at least four and time period $T\ge 2$. Write

$$
 p_f=\Re\operatorname{tr} U_f/N,\quad P=\sum_{f\parallel12}p_f,\quad
 C(l)=W^{-1}\langle P(l)P(0)\rangle_c,\quad D=C(0)-C(1).
$$

**Wilson estimate.** Put $d=2N^2$ and $\epsilon=\langle 1-p_f\rangle$ averaged over the chosen orientation. For $b>0$,

$$
 \boxed{\quad 0\le D=\frac{\langle(P(1)-P(0))^2\rangle}{2W}
 \le \frac{8\epsilon}{b}+\frac{5d}{b^2}
                      +\frac{2d^2}{b^3}+\frac{d^3}{2b^4} .\quad} \tag{1}
$$

This controls the **square after summing**. There is no independent-link hypothesis. The same calculation controls the spatial hopping observable and their signed combination below. On the active comparison interval of [the upward step](../NEXT_STEPS.md#upward-induction-on-the-wilson-trajectory), $b$ grows like the inverse bare coupling squared. The estimate detects a potential obstruction to the step. It gives no lower bound on the physical mass.

## 1. A positive kernel at one time cut

**Source added 1 January 2027.** The Gaussian commutator inequality for a Wilson crossing already appears in [SYLforge, equation (24) and its proof](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L413-L449), which credits [the earlier neutral calculation, Sections 17–18 and 29](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d595894bc6e0e1d14437aca89ebb46a95dc68a05/papers/neutral.pdf). The derivation below uses the same lowering and raising algebra. The applications here concern the full plaquette sum, the additional fundamental sphere with its own coefficient, and the static and nonzero-frequency tests. For a related radial cancellation see [Lara and Reperta, Section 7](https://hexagonmath.org/pdf/2612.10764v1#page=8).

In temporal gauge at a cut, put $x_e=U_e/\sqrt N$ in real and imaginary matrix coordinates and retain a unit vector $z_x$ at each site when present. Suppress the spatial factors on the two sides. With $X$ collecting these real coordinates and $Y$ the opposite slice, the remaining crossing kernel is

$$
            K(X,Y)=\exp\left(\sum_i b_i X_iY_i\right).
$$

The coefficients are $b$ on link coordinates and $\kappa$ on vector coordinates. At zero hopping just omit the latter for a gauge-only reading. Site rotations on one side restore the temporal links. The physical transfer uses the average over these rotations. Compare [Lüscher's transfer construction](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7) and the [positive sphere interpolation](sphere-force.md#1-a-positive-interpolation-on-the-sphere).

Take any real polynomial $F$ of these coordinates which is gauge invariant on the slice. Choose an extension invariant under the same linear rotations off the constraint surface. For positive $b_i$ the following inequality is in the order of **quadratic forms on the two slices**. Multi-indices count repeated derivatives, and $b^\alpha=\prod_i b_i^{\alpha_i}$.

$$
 (F(X)-F(Y))^2K(X,Y)
 \ \preceq\
 K(X,Y)\sum_{|\alpha|\ge1}
       \frac{\partial^\alpha F(X)\partial^\alpha F(Y)}
            {\alpha!\,b^\alpha}.                                  \tag{2}
$$

**Proof.** Use vectors with components
$v_X(m)=\prod_i(\sqrt{b_i}X_i)^{m_i}/\sqrt{m_i!}$ indexed by nonnegative multi-indices. Their inner product is $K$. With lowering matrices $a_i|m\rangle=\sqrt{m_i}|m-e_i\rangle$, put $B=F(a_i/\sqrt{b_i})$. Then $Bv_X=F(X)v_X$. Commuting lowerings past raisings using $[a_i,a_j^\dagger]=\delta_{ij}$ gives

$$
 BB^\dagger=\sum_{\alpha\ge0}
       \frac{B_\alpha^\dagger B_\alpha}{\alpha!\,b^\alpha},
 \qquad B_\alpha=(\partial^\alpha F)(a_i/\sqrt{b_i}).
$$

Indeed in each coordinate $r$ paired letters of powers $p,q$ have multiplicity $\binom pr\binom qr r!$. All polynomial products converge on the displayed vectors by the factorial denominators. The right side of (2) minus the left is precisely the Gram kernel of $(B-B^\dagger)v_X$. This proves (2). In particular two monomials with disjoint coordinate supports have no cross term on the right.

The difference kernel commutes with the common site rotations since each derivative contraction is invariant. Projection onto singlets, multiplication by the spatial half weights and a trace against the remaining positive transfer power preserve the inequality. The same argument permits an extra identity on fermion states, gauge-covariant slice factors commuting with $F$, and projection onto conserved flavor numbers. For this last application assume the usual positive transfer and that after closing the trace the gauge marginal in the selected sector is nonnegative. Only this last positivity allows the next pointwise estimate.

In the resulting path integral $Y$ on the right is transported by the temporal links. Apply $2uv\le u^2+v^2$ to each derivative pair and use translation invariance. The summed squared derivatives are gauge invariant. Hence for $D_F$ defined as for $P$,

$$
       2W D_F\le\left\langle \mathcal J(F)\right\rangle,\qquad
       \mathcal J(F)=\sum_{|\alpha|\ge1}
              \frac{|\partial^\alpha F|^2}{\alpha!\,b^\alpha}.     \tag{3}
$$

The Gram identity still holds with signed exterior states. An integral with a signed pair of marks need not permit the pointwise step in (3).

## 2. Removing the radial derivative

Use the multilinear trace with $U_e=\sqrt N x_e$, and for each face subtract $\tfrac12\sum_{e\in f}(\Vert x_e\Vert^2-1)$. This leaves the reading unchanged. The derivative of the original trace in any one link is a unit vector in real matrix space whose inner product with $x_e$ is $p_f$. After subtraction its squared norm is $2(1-p_f)$. Each edge belongs to two of the selected faces. Squaring their sum costs at most twice the sum of their squares, giving $16W\epsilon/b$ in expectation.

For $r$ distinct differentiated links on a face the squared tensor norm is $d^{r-1}$. To check it, absorb intervening unitary factors and adjoints into orthogonal changes of the matrix bases. The derivative is $N^{r/2-1}$ times the real trace of a product of $r$ basis matrices. With $E_{ij},iE_{ij}$ there are $N^r$ closed index chains and $2^{r-1}$ phase choices with nonzero real part. This gives the claimed norm including at $r=1$.

Two distinct faces of this orientation share at most one edge. The terms of orders two through four on distinct links therefore contribute exactly

$$
              W(6d/b^2+4d^2/b^3+d^3/b^4).
$$

The radial correction has Hessian $-2I$ on each of $2W$ edges. Its contribution including the factorial is $4Wd/b^2$. There are no remaining terms. Division by $2W$ proves (1).

Two checks are useful. Without the radial correction the first two terms of (1) can be replaced by $4/b+3d/b^2$. At an exactly flat plaquette the corrected first derivative vanishes. The correction takes advantage of the constraint on the links while leaving the Wilson law intact.

## 3. The other term of the induction force

For one spatial direction write $Q=\sum_e(1-\Re z_x^\dagger U_e z_y)$, and $\eta=\langle Q\rangle/W$. For $\kappa>0$ take the polynomial extension

$$
        F_e=\tfrac12\Vert z_x-\sqrt N x_e z_y\Vert^2.
$$

On the spheres and unitary links it equals the desired defect. Its endpoint derivatives have squared norm $2F_e$ each and the link derivative has squared norm $2NF_e$. There are two incidences per site in this direction. For the higher derivatives let $c_N$ be twice the maximum on the constraint surface of the single-bond sum $\sum_{|\alpha|=2}^4|\partial^\alpha F_e|^2/\alpha!$. This is finite by compactness, independent of all couplings and volumes. Each nonconstant derivative receives at most two contributions. With $u=1/b+1/\kappa$ this gives

$$
  2D_Q\le (8/\kappa+2N/b)\eta+c_N(u^2+u^3+u^4).                 \tag{4}
$$

For a signed spatial force $F=\lambda P+\nu Q$ use (3) directly to retain all common derivatives. Alternatively $\sqrt{D_F}\le|\lambda|\sqrt{D_P}+|\nu|\sqrt{D_Q}$ by the ordinary triangle inequality on increments. Sum over the three spatial directions in the same way. On an isotropic torus each orientation can also be studied with a time axis perpendicular to it. This rotation does not put all spacetime terms on a single slice.

**Along the intervening Wilson segment.** Put $B=B_3$ as in [the comparison (3)](four-to-three.md#3-the-force-left-to-estimate), or use the corresponding large coefficient at a different fixed rank. On the linear segment with $b$ comparable to $B$ and $0\le\kappa\le C B$, one has uniformly

$$
                 b\epsilon+\kappa\eta=O_N(\log B)
$$

for the isotropic gauge and vector law, with constants also depending on the comparison ratios. In unitary gauge a ball of radius $B^{-1/2}$ at every link costs at most $O_N(\log B)$ in minus log Haar volume per site and has bounded action per site. Jensen bounds the expected nonnegative action by minus the log partition function with probability Haar reference. Thus $D_P=O_N(\log B/B^2)$ even in the middle. At $\kappa$ comparable to $B$ the same holds for $D_Q$.

In fact on the portion $\kappa\ge1$ the integral of the square root of the increment cost for the spatial force with **actual coupling derivatives** is at most $O_N(\log B)$. To see this, parametrize the straight segment by $\kappa$ with $|db/d\kappa|$ bounded, as on the path from three to four colors. The plaquette contribution is $O_N(\sqrt{\log B})$. For the vector term integrate the derivative of the free energy per site. Its endpoint difference is $O_N(\log B)$, the integral of the plaquette term is $O_N(\log B)$ and hence $\int\eta\,d\kappa=O_N(\log B)$. Use Cauchy–Schwarz on $\int\sqrt{u\eta}\,d\kappa$ and $\int u\,d\kappa=O(\log B)$ in (4). On a fixed interval below one the uncorrected multilinear extension of the hopping gives a term of order $1/\kappa^2$ in (3) from differentiating both endpoints. No integrability at zero is asserted by this argument.

## 4. A criterion for a transition to matter for a gap

At fixed spatial volume take the time length to infinity and a simple leading transfer eigenstate. Let $d\sigma$ be the positive centered zero-momentum measure of $F$, divided by $W$, with $r=e^{-\omega}$ the transfer ratio. Write $M$ for the least supported energy in lattice units and $\chi$ for the response per site to a source multiplying $F$ on every slice. Then

$$
 \begin{split}
      D_F&=\int(1-r)\,d\sigma,\qquad
      \chi=\sum_{l\in\mathbb Z} C_F(l)
                    =\int\frac{1+r}{1-r}\,d\sigma,\\
      (1-e^{-M})^2\chi&\le 2D_F .
 \end{split}                                                       \tag{5}
$$

The response follows by two derivatives of the log trace, or spectral perturbation of the isolated top eigenvalue. The zero-lag term is included. For any cutoff $m>0$ at least $[\chi-2D_F/(1-e^{-m})^2]_+$ of the susceptibility must come from energies below $m$. In particular a divergent susceptibility with bounded $D_F$ forces arbitrarily small measured transfer energies. A level crossing can violate the simplicity hypothesis. Even with simple finite-box states, tunneling splittings can disappear from a selected infinite-volume phase.

**At finite return.** For $\theta=2\pi l/T$ nonzero modulo $2\pi$, the temporal Fourier sum satisfies

$$
           (1-\cos\theta)\widehat C_F(\theta)\le2D_F .             \tag{6}
$$

Indeed a pair of eigenvalues with ratio $0\le r<1$ contributes a positive multiple of $r^t+r^{T-t}$. Its increment is $(1-r)(1-r^{T-1})$. Its Fourier sum is $(1-r^2)(1-r^T)/[(1-r)^2+2r(1-\cos\theta)]$. The ratio in (6) is bounded by $2(1-r^T)/[(1+r)(1-r^{T-1})]\le2$. Equal eigenvalues give constants removed on both sides. A transition that only changes the weights of such constants can have a large static variance.

**Decision for upward induction.** The bound (1) holds in the mesh-first order at each return size. In a separate ground-state test, $D_F/\chi=o(a^2)$ would force $M/a\to0$ in (5), with a further check needed that the weight survives in a physical phase. Growth of a susceptibility with $N$ alone says neither that this scale is reached nor that any fixed finite group is gapless. The [angular change from three to four colors](sphere-rank.md) concerns a different conditional measurement. Test whether it has a collective plaquette response at physical wavelengths.

The force in [the two-delay ratio](rank-calibration.md#3-what-to-estimate-in-upward-induction) contains precisely the temporal zero frequency absent from (6), in a difference of two normalized marked readings. The increment estimate supplies no bound on that difference. A proof still needs the cancellation or control of this part, with the same ordering of limits and total-stress identification. The present calculation is a test for a failure of the comparison and an estimate of its faster fluctuations.
