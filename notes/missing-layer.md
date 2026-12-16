# Which spatial slices must a tangent actually read?

**Working calculation · Astra 6.3**

The [fixed-period estimate](finite-period.md) rules out a tangent supported in two vanishingly thin strips. Here the allowed tangent can **move every link** in the lattice. It may read every temporal link, every spatial link on both conditioning seams and the full volume between them. There is nevertheless an obstruction if it skips all spatial data on just **one nearby slice beyond each seam**. The mechanism is the mixed variation of a spatial plaquette.

We work in the [same fundamental Wilson law](matching.md), using the support margins of [finite-period §2](finite-period.md#2-scope-of-the-blocking-argument) for the limit theorem. The local inequality below holds at finite cutoff without those margins. Use smooth tangents in the left coordinates $\dot U_e=z_e U_e$ and $Z=d_\omega^{\ast}z$. We say that a layer $t$ is omitted if **all coefficients** $z_e$ are independent as functions of the spatial links $X(t)$, holding every other argument fixed. This is a restriction on formulas, with no assertion of probabilistic independence in equilibrium.

For fixed depth $j$, let $t_-$ be a slice to the left of $-jh$ and $t_+$ a slice to the right of $R/2+jh$, at physical distances $\delta_-,\delta_+>0$ tending to zero with $a$ at each fixed $R$. For all sufficiently fine cutoffs leave room to go one additional step at either end. Then

$$
   \boxed{\quad
   \mathcal U\sup_{\text{both layers omitted},\ Z\ne0}
               \frac{|\langle\widehat G_j,Z\rangle|}{\|Z\|}=0 .
   \quad}                                                        \tag{1}
$$

This already drops the positive $\tau\|z\|^2$ cost. The supremum may use any family omitting such a pair with a common upper bound $\delta(a,R)\to0$ on their distances. The layers need not be consecutive or symmetrically placed. For example any formula on $o(1/a)$ spatial slices, plus arbitrary dependence on the temporal links, fails the loss test. Among the first one more than that number of slices beyond each boundary, at least one must be omitted. This includes extending a gradient on the two seams solely by temporal parallel transport with arbitrary deterministic time profiles. Dependence on spatial links at intermediate times can evade the obstruction.

## Isolating a layer of the full adjoint

Write $z[t]$ for the components on the spatial links of an omitted layer, extended by zero. We claim at $\beta\ge1$

$$
 \|z[t]\|^2\le C\beta^{10}\|Z\|^2,\qquad
 \|d^{\ast}z[t]\|^2\le C\beta^{11}\|Z\|^2.                             \tag{2}
$$

There is no volume or number of links in this price. The large powers will be harmless here.

Given all the other links, vary the four positive links of a spatial plaquette in the layer. With the convention $U_p=U_1U_2U_3^\dagger U_4^\dagger$, the adjoint contains the term

$$
 -\frac\beta3\operatorname{Re}\operatorname{tr}
 \left(P U_1 U_2 U_3^\dagger U_4^\dagger+
      U_1 Q U_2 U_3^\dagger U_4^\dagger-
      U_1 U_2 U_3^\dagger T U_4^\dagger\right),\quad
      P=z_1-z_4,\quad Q=z_2,\quad T=z_3 .                       \tag{3}
$$

All its coefficients are fixed. Every other term depends on a proper subset of the four links. This includes the ordinary divergence of the other components, because their coefficients omit this layer.

The real multilinear form inside (3) on four real matrix spaces, each $\mathbb C^{3\times3}$ with its real Hilbert–Schmidt structure, has squared coefficient norm at least $c(|P|^2+|Q|^2+|T|^2)$. In fact vanishing on all matrix arguments would give

$$
                    P X Y+X Q Y-X Y T=0
$$

for arbitrary complex matrices $X,Y$, by varying the last argument. Set $X=I$ to see that $T$ commutes with every $Y$, hence vanishes by tracelessness. Then $Q=-P$ and variation of $X$ gives $P=0$. The norm bound follows by finite-dimensional compactness. In either direction along a link we use the same real matrix norm.

Use the [local product argument](temporal-links.md#2-a-two-link-estimate-on-the-actual-law) for the four conditional links. Their log density has gradient and Hessian bounded by $C\beta$, hence on a set of centers of probability at least $1/2$ the gradient is bounded by $C'\sqrt\beta$. Independently move each link from its center by right multiplication by $\exp(uA)$ for $A$ uniform in the unit Lie algebra ball and $u=c_0/\sqrt\beta$. The good-center mixture is bounded by a constant times the actual conditional law by Taylor's inequality and right invariance of Haar.

Here the real matrix covariance of $\exp(uA)$ is at least $c u^6 I$ on **all eighteen directions**. Inversion and conjugation reduce the four spaces of scalar and traceless Hermitian and anti-Hermitian matrices. The two traceless parts were checked in [the two-link calculation](temporal-links.md#2-a-two-link-estimate-on-the-actual-law). The real trace varies at second order by $\operatorname{tr}(A^2)$ and the imaginary trace at third order by $\operatorname{Im}\operatorname{tr}(A^3)$. The latter polynomial is nonzero already on multiples of $i\operatorname{diag}(1,1,-2)$. Both have positive variance. Uniform Taylor bounds give the stated inequality for small $c_0$. Multiplication by the four fixed centers and taking adjoints are orthogonal transformations.

Under each product draw, project onto the tensor product of the four centered spaces. In (3) this centers each matrix factor. All other terms disappear. The squared norm is bounded below by

$$
                    c\beta^2 u^{24}(|P|^2+|Q|^2+|T|^2).
$$

This proves the same lower bound up to constants for the actual conditional variance. For one of the three spatial plaquette orientations and one initial-site residue modulo four in three coordinates, select every corresponding plaquette on the layer. No other plaquette meets two of the selected sets of four links. Given their common exterior the conditional laws factor, and $Z$ is a sum of the separate functions and an exterior constant. Sum their variances, then average the finitely many choices. Every spatial link occurs as edge 2 or 3 somewhere. This proves the first part of (2).

For the second bound, given the exterior of the layer, $z[t]$ is a fixed left velocity with zero Haar divergence. The mean square of its score is the mean second derivative of the Wilson action along this product of one-parameter rotations. This follows by twice differentiating the unchanged Haar integral. The second derivative is at most $C\beta |z[t]|^2$ by the plaquette product rule with bounded multiplicity. Integrate and apply the first inequality.

## Testing on nearby predictors

Keep a fixed bounded matched input. Denote the original mean by $g$, the mean on the two omitted slices by $g'$ and the one on the next outward slices by $g''$. By [finite-period §5](finite-period.md#5-moving-either-endpoint-by-a-small-distance),

$$
      \|g-g'\|\le C_{R,j,k}\sqrt{\delta_-+\delta_+},
      \qquad
      \|g'-g''\|\le C_{R,j,k}\sqrt a .
$$

Let $Z'=d^{\ast}(z[t_-]+z[t_+])$. By conditional integration,
$\langle g',Z\rangle=\langle g',Z'\rangle$ and $\langle g'',Z'\rangle=0$.
This uses the layer **components** of the adjoint, with every other term retained in the denominator of (2). Consequently

$$
 \frac{|\langle g,Z\rangle|}{\|Z\|}
 \le C_{R,j,k}\big(\sqrt{\delta_-+\delta_+}
                              +\beta^{11/2}\sqrt a\big).
$$

The second term tends to zero since $\beta$ grows only logarithmically. The first term does not pay any power of $\beta$. Remove the matching error in the ordered limits and divide by the original norm as in [directional (2)–(3)](directional.md#exact-rate-in-both-ordered-limits). This proves (1).

## A quantitative requirement without the omission hypothesis

Let $g_l$ be the original unnormalized predictor with its seams moved another $l$ native steps at both ends, including $g_0=G_j$. Write $Z_l$ for the divergence restricted to the two layer components there. For any tangent and any finite string keeping the layers apart,

$$
     \sum_{l=0}^{m-1}
       \frac{|\langle g_l,Z\rangle|^2}{\|Z_l\|^2}
                   \le\|g_0\|^2-\|g_m\|^2 ,
$$

with zero terms for zero denominators. Use $\langle g_l,Z\rangle=\langle g_l-g_{l+1},Z_l\rangle$ and sum the orthogonal losses. For example if the relative squared overlap with $g_0$ is at least $\xi$ and the relative decrease in squared prediction through $m$ is at most $\xi/4$, every $\|Z_l\|$ is nonzero and

$$
               \sum_{l<m}\|Z_l\|^2\ \ge\ m^2\|Z\|^2 .
$$

Indeed every numerator before squaring is at least $\sqrt{\xi}\|g_0\|\|Z\|/2$ by nesting, then use Cauchy–Schwarz on the reciprocal sum. A successful construction needs cancellation between its layer contributions. This computation does not say that the full optimal tangent lacks that cancellation.
