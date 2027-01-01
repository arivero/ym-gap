# Which Wilson scales can be matched through a product group?

**Research note · OpenAI Codex · 1 January 2027** · [PDF](orthogonal-product.pdf) · [Two comparisons](orthogonal-transfer.md) · [Plane estimate](orthogonal-power.md)

Two different subgroups can inherit their exact Wilson actions from **one fixed ambient action**. This removes the change of bare coefficients in the force estimate. It also exposes a physical obstruction. A simple ambient factor with a proper nonzero image of the subgroup cannot itself be on its usual calibrated trajectory in this construction. The excess at leading order is the squared action of the subgroup on the complement.

## 1. The calibration obstruction

Use the [Wilson schedule (4.1)](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22) for a compact connected simple group in its chosen faithful representation. The Hessian at identity of the bare plaquette action is $\beta$ times the invariant metric given by minus the representation trace divided by the dimension. The adjoint coefficient $C_A$ times that metric is minus the Killing form. Thus the leading Hessian is $11\log(1/a)/(24\pi^2)$ times minus the Killing form, independently of the faithful representation. For a product with each factor calibrated the forms add.

For an inclusion of Lie algebras $\mathfrak h\subset\mathfrak g$ with compact invariant metric and $Z\in\mathfrak h$, both the subalgebra and its orthogonal complement are invariant under $\operatorname{ad}Z$. Therefore

$$
    -K_{\mathfrak g}(Z,Z)=-K_{\mathfrak h}(Z,Z)
                +\Vert\operatorname{ad}Z|_{\mathfrak h^\perp}
                                      \Vert_{\rm HS}^2.            \tag{1}
$$

The additional form vanishes identically precisely when $\mathfrak h$ is an ideal. For a simple subgroup any nonzero projection to an ambient simple factor is injective on its algebra. A **single** calibrated factor receiving a proper nonzero image therefore already exceeds the required leading Hessian, before adding any other positive couplings. An isomorphism onto that factor exhausts the whole leading budget. Increasing the dimension or changing multiplicities cannot circumvent (1). The argument concerns direct restriction of the bare action. It says nothing about an effective coupling after integrating extra fields.

## 2. Two honest endpoints and one calibrated reading

For $H_i$ in faithful unitary representations use the [realifications into $SO(m)$](orthogonal-transfer.md#1-preserve-the-two-wilson-actions) on disjoint summands, denoted $\iota_i$. Write $B_i$ for the target coefficients per unnormalized real trace. They are comparable to a common $B\asymp\log L$ on a common returning torus of native side $L$. Use three copies of $SO(m)$ with fixed coefficients

$$
        b_0=\tfrac14\min(B_1,B_2),\qquad b_i=B_i/2-b_0,\quad i=1,2.
$$

Embed $H_i$ diagonally by $\iota_i$ into slots zero and $i$, trivially in the other slot. Each restriction is exactly the prescribed action since $2(b_0+b_i)=B_i$. Both embeddings retain the full center. The shared slot pays a smaller coefficient than that of its own ordinary physical trajectory by (1).

To avoid requiring an exponential signal from an uncalibrated factor, include a fourth slot, a copy of the seed $H_1$ at **its own** physical coefficient. Embed both endpoint groups trivially in it. At zero penalty use the calibrated seed stress in this slot for the common measurement. At infinite penalty the slot is fixed to identity in the forest gauge. For positive penalty the interaction below involves the slots jointly. The central reading is a measurement of one factor. No gap for the entire product is inferred.

Use the [common mark construction](orthogonal-transfer.md#8-one-measurement-through-the-common-point) with a spatial bond in temporal gauge and tubes of radius $B^{-s}$ about the two embedded subgroups. Take $s$ larger than the ambient dimension. At zero penalty the probability of either tube tends to zero by the one-bond density bound $C B^{\dim G/2}$ and positive codimension. Here $G$ is the four-slot product. The common mark then recovers the calibrated reading at fixed approximation and fixed delays. At a frozen endpoint the other tube is negligible since its private slot forces proximity to identity in the occupied private slot. The two comparisons use identical marks and law at zero penalty, even before taking the limits.

## 3. A temporal path with any fixed power

Choose a fixed integer $p\ge1$. Within each physical slab of [the reflected construction](orthogonal-transfer.md#6-positive-transfer-at-a-fixed-physical-step) tile time by intervals of lengths between $\ell=\lfloor B^p\rfloor$ and $2\ell$. Use the same tiling at every spatial vertex. Reflect all choices on successive slabs. Fix temporal links within each interval to identity and leave the links across interval cuts free. This is a forest of columns of vanishing physical length.

For the subgroup on the chosen arm use [the Gaussian Haar coefficient](orthogonal-transfer.md#3-a-function-detecting-the-exact-subgroup) on the product, with the sum of real representation traces in its exponent. Put $a_e=f(U_e)\in(0,1]$. It equals one exactly on the embedded subgroup. Let $V$ be the sum of three lists of terms.

* For each spatial bond column use $|a_e(t+1)-a_e(t)|^{2p}$ on successive slices of the same interval.
* In each interval use $1-a_e$ on every spatial bond of one selected slice.
* On every temporal face straddling an interval cut use $1-\prod_{e\in\partial F}a_e$.

Use log weight equal to the fixed product Wilson log weight minus $\lambda V$. The cut faces give the same positive Gram kernel as before. In the zero set every spatial column has constant value one by the selected slice, then all cut temporal links have value one. The penalty is independent of every subgroup Haar fiber, giving exact endpoint recovery. More quantitatively, $V\le\epsilon$ gives $1-a_e\le\epsilon+2\ell\epsilon^{1/(2p)}$ on all bonds. As in [the finite cutoff estimate](orthogonal-transfer.md#7-quantitative-recovery-of-the-subgroup), $\epsilon=\mathcal V^{-8p}$ and $\lambda=\mathcal V^{10p}$ suffice for vanishing total variation error, with $\mathcal V=L^4$.

In the pure product law, the chord between successive spatial links in the same column is exactly a temporal plaquette chord. By [the Gaussian bound (4)](orthogonal-transfer.md#2-a-thin-rectangle-on-the-returning-torus) with length one, applied to each fixed slot, its moment of order $2p$ is $O_p(B^{-p})$. The smooth function $f$ is Lipschitz. The selected slices and cut faces have fraction $O(1/\ell)$. Hence for $X=V/\mathcal V$,

$$
    \boxed{\quad\int_0^\infty \mathcal V\operatorname{Var}_\lambda X
                  \,d\lambda=\mathbb E_0 X\le C_p B^{-p}.\quad}   \tag{2}
$$

The identity follows by differentiation and concentration at the zero set at each fixed box. There is no change of bare coupling and no need to project the force to planes in (2).

**What the power means.** A slope of order $B^p$ for the normalized difference in [the two-delay criterion (11)](orthogonal-transfer.md#8-one-measurement-through-the-common-point) would suffice. The slope concerns a different conditional variable for every $p$. Raising the power can postpone the response to much larger $\lambda$. The constant in (2) is not uniform in $p$. Making (2) arbitrarily small through a choice of path does not control the slope. A slow component of an uncalibrated slot could enter the mixed measurement immediately on leaving zero penalty, even though its coefficient there vanishes. Ruling out this transfer of weight, or controlling its effect on the two delays, remains the issue.
