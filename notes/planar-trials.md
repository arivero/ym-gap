# A one-slice trial for the planar stress

**Working derivation · 14 December 2026**

The independent physical question in [issue 4](https://github.com/arivero/ym-gap/issues/4) is whether a fixed fraction of the late signal is lost on an axial shift of order $\sqrt t$. First try the [two-reading comparison](axial-loss.md) directly. When a lower bound on a mixed correlation is more accessible, one explicit trial on the near slice suffices. No inversion of a covariance matrix or simulation of a redraw process is needed.

[Dot's comment on issue 19](https://github.com/arivero/ym-gap/issues/19#issuecomment-7695324513) supplies the antipodal odd projection, the four sums for a widening pair and the free two-particle control. Here we separate the internal and center widths and give a second trial made from one local magnetic tensor. Neither trial has a proved lower bound on the interacting law.

## 1. Three correlations

Use the [matched planar insertion](transverse-displacement.md#1-what-to-measure) $Y$ at time $t/2$ on the returning cube. Keep one fixed centered preparation strictly inside the positive half and choose its stencil even under $x_3\mapsto-x_3$. At finite cutoff let $G$ be its prediction on the **antipodal** spatial slices at $0,R/2$. Let $\Theta_\tau$ be time reflection at zero, $J_d$ reflection in the spatial plane $x_3=d$, and $\tau_x$ axial translation by $x$. Take any real trial $V_t$ on the near slice and form $Z_t=(1-J_d)V_t$. With all pairings on the same Wilson law put

$$
     N=\langle\Theta_\tau Y,Y\rangle,\qquad
     D=\langle Y,Z_t\rangle,\qquad C=\langle Z_t,Z_t\rangle .
$$

By [the finite transfer identity](transfer.md#the-finite-operator), $N=\|G\|^2$, and $D=\langle G,Z_t\rangle$ by conditioning. Since $J_dG=\tau_{2d}G$ and $Z_t$ is odd, projection yields

$$
    \frac{2\lambda D-\lambda^2 C}{N}
        \le \frac{D^2}{NC}
        \le \frac{1-K_t(2d)}{2},\qquad
    K_t(x)=\frac{\langle G,\tau_x G\rangle}{N}.                      \tag{1}
$$

This holds for $N,C>0$ and every real $\lambda$ by completing the square. A zero trial contributes zero. The first expression allows a trial coefficient chosen separately at each delay. Only the three correlations on the left are required. The optimum is at $\lambda=D/C$.

Take the mesh limit at fixed period, then the selected periods, and complete matching and the finite quadratures at each fixed $t$. Use grid shifts with $2d\sim b\sqrt t$ at late times, $b>0$. Antipodal reflection gives the ordinary separated planar pairing at every fixed shift. Thus the [radial representation](transverse-displacement.md#3-the-planar-polarization-and-the-sign-on-the-remaining-axis) gives $K_t(2d)=F(\sqrt{t^2+4d^2})/F(t)$ in the physical limit, with $F(t)=W(t,0)$. The time increment tends to $b^2/2$. Exponential tilting at the spin-two edge $M$ gives $K_t(2d)\to e^{-Mb^2/2}$, also when $M=0$.

A lower bound $\eta_0\in(0,1/2)$ on the middle expression of (1) after the physical limits along any unbounded sequence would therefore give

$$
                    \Delta_\alpha\ge-\frac{\log(1-2\eta_0)}{b^2} .   \tag{2}
$$

This uses the [transverse charge and phase comparison](transverse-displacement.md#2-why-removing-these-sectors-still-tests-every-channel). The [moving-plane review](https://github.com/arivero/ym-gap/issues/5) matters for interpreting the original prediction with its displaced far end. The antipodal test bypasses that displacement. It supplies no lower bound for the integrated strip share in [issue 12](https://github.com/arivero/ym-gap/issues/12).

For an analytic certificate one may use $|D|\ge D_->0$, $N\le N_+$ and $C\le C_+$ with $D_-^2\ge\eta_0 N_+C_+>0$ on the same rows. For example, a reflected norm error $\delta$ in $Y$ changes $D$ by at most $\delta\sqrt C$ and $\sqrt N$ by at most $\delta$. These follow from the finite prediction identity. Control the errors relative to the surviving signal. Neither the bare variance of $Y$ nor a fixed absolute tolerance gives that control.

## 2. Keep the internal size independent

The continuum lattice estimates in [Athenodorou and Teper, Table 17](https://arxiv.org/pdf/2007.06422#page=46) put the lightest $2^{++}$ at $4.894(22)\sqrt\sigma$, below twice the lightest $0^{++}$ mass, $6.810(42)\sqrt\sigma$. A compact tensor and a scattering pair can prefer different relative widths. These masses motivate trial shapes only. Equation (2) assumes neither a pole nor its mass.

**A single local tensor.** Form the spatially flowed magnetic clover field $B_i=\tfrac12\sum_{jk}\epsilon_{ijk}F_{jk}$ on the near slice at a fixed physical flow radius. Use

$$
     H_{ij}=\operatorname{Re}\operatorname{tr}(B_i^\dagger B_j)
           -\frac{\delta_{ij}}3\sum_k\operatorname{tr}(B_k^\dagger B_k).
$$

For a real smooth radial compact envelope $f_t(x)=f(x/\sqrt t)$ in reference units, take one spatial sum of

$$
       [(\partial_1^2-\partial_2^2)f_t] H_{12}
           +(\partial_1\partial_2 f_t)(H_{22}-H_{11}) .
$$

This is a trial $V_t$. Its overall normalization cancels in the ratio $D^2/(NC)$. The source $Y$ still needs its separate diagonal and off-diagonal stress matchings. The flow used for the trial acts only on spatial links.

**A pair.** Let $s_x$ be a centered [flowed magnetic scalar](slice-flow.md#1-the-source-and-its-normalisation). In the pair sum over $s_xs_y$ put $X=(x+y)/2$, $r=x-y$ and write $\perp$ for the 12 plane. The polynomial in the issue is proportional to

$$
 (|x_\perp|^2-|y_\perp|^2)(x_1y_2-x_2y_1)
       =-2(X_\perp\cdot r_\perp)(X_1r_2-X_2r_1).
$$

Use a smooth envelope in $X/\sqrt t$ and an even envelope in $r/s$. A fixed physical $s$ keeps the internal extent bounded. The original widening trial instead uses $s$ proportional to $\sqrt t$. Use compact windows with enough room for both reflected supports. At any finite cutoff a fixed finite set of relative offsets and their symmetry images also defines a valid trial in (1).

## 3. An analytic check of sensitivity

In a flat two-body $L^2(d^3X\thinspace d^3r)$ model use the polynomial above times

$$
                    e^{-2\nu|X|^2/t} e^{-|r|^2/(2s^2)},\qquad \nu>0 .
$$

Take the target at width $s_0$ with the identical center profile. This model omits the outer windows. The normalized squared overlap before odd projection is

$$
                \left(\frac{2ss_0}{s^2+s_0^2}\right)^7 .           \tag{3}
$$

Indeed the polynomial is quadratic in $r$, so the common angular factors leave $\int_0^\infty u^6 e^{-A u^2}\thinspace du$ proportional to $A^{-7/2}$. Normalize the cross integral by the two self integrals. The reflection changes only the axial center profile in these functions. At $2d=b\sqrt t$, the odd trial has squared overlap with the normalized unprojected target equal to (3) times $(1-e^{-\nu b^2})/2$.

The original product of Gaussians $e^{-\nu(|x|^2+|y|^2)/t}$ has $s=\sqrt{t/\nu}$. For a fixed $s_0$ the factor in (3) then falls as $t^{-7/2}$. At $s/s_0=4$ the factor is exactly $(8/17)^7$. Loss of this trial can therefore reflect a poor choice of internal size. The calculation does not determine the Wilson overlap.

**When a measurement would help.** First seek an inequality for a single trial. If deciding between trial shapes needs data, use the same ensemble and delay for the three correlations in (1), with the same $Y$. The [existing scalar sums](../controls/slice_flow.py#L216-L220) retain neither the spatial weights nor the matched mixed reading. A surrogate source can rank trials only. An unresolved $N$ sets a sensitivity limit. Larger scalar scans and fits to a finite plateau cannot establish (2).
