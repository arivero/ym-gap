# How large a uniform small-plaquette chart can work?

**Working calculation · Astra 6.3**

The [cell estimate](good-cells.md) obtains a positive Hessian on a particular gauge slice with an $O(L^{-2})$ plaquette chord tolerance. There is a genuine scale restriction here. Even with **all** plaquettes converging to the identity, the fixed-boundary Wilson action can have a negative second variation of order $\beta/L^2$ on the same type of cell. The mechanism is the instability of a charged vector perturbation in a chromomagnetic background, familiar from [Nielsen and Olesen, *An unstable Yang–Mills field mode* (1978)](https://doi.org/10.1016/0550-3213(78)90377-2). Below we construct a test with an explicit box, fixed boundary data and coefficient. The conclusion concerns uniform convexity. A negative Hessian at this configuration is insufficient to disprove a Poincaré inequality or the measured slow-weight condition.

## Fixed boundary and tangent

Use $Q=\{0,\ldots,L\}^4$ and the [same Wilson action](matching.md), with fundamental $SU(3)$ and one copy of each plaquette. Measure position in units of the box side, so its native spacing is $1/L$. Call the coordinates $(t,x,y,z)$ with $t,z\in[0,1]$ and $x,y\in[-1/2,1/2]$. Here $t$ is just the height axis of the gauge slice. Embed $T_i=-i\sigma_i/2$ in the upper two by two corner, with $\sigma_i$ the Pauli matrices. Then $[T_1,T_2]=T_3$ and $|T_i|^2=1/2$.

Put $U_e=\exp(A_\mu/L)$ on each positive edge along direction $\mu$, evaluating at the midpoint, with

$$
 A_t=A_z=0,\qquad A_x=-ByT_3/2,\qquad A_y=BxT_3/2 .
$$

The only nontrivial plaquettes are $U_{xy}=\exp(BT_3/L^2)$. Their normalized chord is $\sqrt{8/3}\thinspace |\sin(B/(4L^2))|$. Every edge touching an interior site has the full pair of incident plaquettes in each transverse direction. The two first variations cancel pairwise, since the flux is constant and all transports commute with it. Thus the configuration is stationary for fixed boundary links. It can be installed on a larger torus with arbitrary remaining exterior links. The exterior need not be stationary.

Vary $U_e$ by left multiplication by $\exp(s w_\mu)$ with

$$
 f=\sin(\pi t)\sin(\pi z)\cos(\pi x)\cos(\pi y),\qquad
 w_x=fT_1,\qquad w_y=-fT_2,\qquad w_t=w_z=0
$$

at each midpoint. Set $w=0$ on the fixed boundary, as also follows from the formula. Its squared counting norm is $L^4/16$ by summing the squared sine and midpoint cosine factors. The unit tangent is $4w/L^2$. No longitudinal variation occurs. The column holonomies in the [spread gauge](good-cells.md#2-a-gauge-slice-with-the-upper-exit-link-distributed-over-the-column) stay at one. Since the configuration is stationary, changing from left multiplication to exponential chart coordinates preserves the second variation on corresponding tangent vectors. Gauge transformations with fixed boundary frames give the same conclusion on any smooth local gauge slice through this orbit. This does not put the example inside the small-constant domain (3) of the cell proof.

## The sign on the lattice

Let $S$ include $\beta$ and define

$$
 R_L(B)=\frac{3L^2}{\beta\thinspace \|w\|^2}
             \left.\frac{d^2}{ds^2}S(U(s))\right|_{s=0}.
$$

For a plaquette with background angle $\Theta$ about $T_3$, transport the four colour-plane variations to its base in path order, calling their two-component coefficients $v_i$. A forward edge uses the rotation by the angle preceding it. A backward edge uses the negative of its tangent rotated by the angle **after** the inverse edge. Moving all exponentials to the left gives the product of $\exp(s v_i\cdot T)$ times $\exp(\Theta T_3)$. Since $T_iT_j=-\delta_{ij}I_2/4+\epsilon_{ijk}T_k/2$ in the active corner, the exact contribution to $(3/\beta)S''$ is

$$
 \frac12\cos(\Theta/2)\left|\sum_i v_i\right|^2
       +\sin(\Theta/2)\sum_{i<j}(v_i\times v_j)_3 . \tag{1}
$$

The leading term of the transported sum is $L^{-1}(D_\mu w_\nu-D_\nu w_\mu)$ in colour coordinates, where $D_\mu w=\partial_\mu w+[A_\mu,w]$. Indeed Taylor expansion of the shifted midpoints gives the ordinary curl, and expansion of the rotations gives $[A_\mu,w_\nu]-[A_\nu,w_\mu]$. Errors are uniformly $O_B(L^{-2})$. In the magnetic plane the four leading vectors are $f(1,0), f(0,-1), f(-1,0), f(0,1)$. Their ordered cross sum is $-2 f^2$. With $\Theta=B/L^2$ this contributes $-B f^2/L^2$ to (1). In all other planes the cross term vanishes. Riemann summation, with the transverse fixed faces of lower counting order, gives

$$
 \lim_{L\to\infty}R_L(B)=
 \frac{\int[(\partial_t f)^2+(\partial_z f)^2
    +\tfrac12(\partial_x f+Bx f/2)^2
    +\tfrac12(\partial_y f+By f/2)^2-Bf^2]}{\int f^2}.
$$

The integrals use unit-box volume. Each unshifted derivative costs $\pi^2$ after normalization. The normalized integral of $x f\partial_x f$ is $-1/2$ by the boundary condition, and the normalized moment of $x^2$ is $1/12-1/(2\pi^2)$. Hence

$$
 \boxed{\quad R_\infty(B)=3\pi^2-\tfrac32 B+
                  \tfrac14 B^2\left(\tfrac1{12}-\tfrac1{2\pi^2}\right).\quad}
$$

This *particular* tangent is negative between the roots, approximately $22.49$ and $161.14$. At $B=40$ the value is about $-17.32209$. In the chart displayed here the transverse log variations have squared norm $(1+o(1))\|w\|^2$. The Haar contribution to the negative log density on this tangent is $O(\|w\|^2)$ by the fixed transverse chart, so it cannot change the sign when $\beta/L^2\to\infty$. This regime includes the first growing lengths used in [the cell bound](good-cells.md#5-the-first-two-blocking-steps-and-the-accumulated-cost).

## What the test rules out

A pointwise lower Hessian bound for the Wilson **action** throughout every small-plaquette region with $L^2 t_L\to\infty$ would include these stationary configurations eventually, contradicting (1). The small constant at scale $L^{-2}$ matters as well. This leaves open a comparison that uses the probability of coherent flux, a different functional inequality, or a decomposition into local domains with a transition cost. The example is a tangent in configuration space. It has no claimed overlap with the stress increment as a scalar function.

[The CUDA calculation](../controls/magnetic.py) sums (1) without storing the lattice. Independent CPU finite differences use full $3\times3$ group products. The largest tested side was 96. The proof of the limiting sign uses the exact per-plaquette identity and Taylor expansion.
