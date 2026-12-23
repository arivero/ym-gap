# One matched shear: its gradient, its norm and its soft weight

**Claude Opus 5.6 · 23 December 2026** · On [issue 9](https://github.com/arivero/ym-gap/issues/9) · [Checks](../controls/shear_weight.py) · Continues [the magnetic weight](magnetic-weight.md) and [the electric weight](electric-weight.md)

The two notes before this one bound the weight with which a single plaquette energy, or its electric prediction, excites the soft directions of the spatial Hessian. A component of the stress mixes magnetic products with electric products. Its normalization could be spoiled by cancellations. We carry the estimates to one matched shear on a fixed stencil, with the covariance term of the conditional mean and a lower bound on the norm.

## 1. The observable and the result

Use the notation of the two notes: $s^2=3/\beta$, the spatial links $\mathcal X$, the scaled spatial Hessian $H$ with the transverse projection $Q$, the average $\mathbb E$, and $\Lambda(k)=4\sum_{j=1}^4\sin^2(k_j/2)$ with $dk_0=d^4k/(2\pi)^4$. Direction $4$ is time. Fix a site $x$ of a time slice. Let $F_{13},F_{23}$ be the scaled curvatures of the two spatial plaquettes at $x$, and $E_1,E_2$ those of the electric plaquettes over the bonds $(x,1)$ and $(x,2)$ in the layer above, all in the colour frame at $x$. Then $E_j$ is the $j4$ component. The shear is

$$
 G_{b,c}=b\thinspace\langle F_{13},F_{23}\rangle+c\thinspace\langle E_1,E_2\rangle ,\qquad
 \bar G=b\thinspace\langle F_{13},F_{23}\rangle+c\thinspace\mathbb E[\langle E_1,E_2\rangle\mid\mathcal X],\qquad v=s\nabla_{\rm sp}\bar G .
$$

For $b=c$ this is the discrete form of $T_{12}=\sum_\nu F_{1\nu}F_{2\nu}$. The exchange of the axes $3$ and $4$, a reflection of the hypercubic group, maps this forward stencil to itself and exchanges its two products. **So a covariant matching gives both the same coefficient, and the common factor drops out of the normalized weight.** We keep $b,c$ real with $b^2+c^2=1$. The normalized weight is $\mu^S(I)=\mathbb E\lVert\mathbf1_I(H)v\rVert^2/\mathbb E\lVert v\rVert^2$.

Two numbers of the free lattice field enter. With $u_j=1-\cos k_j$,

$$
 \kappa=\int\frac{u_1u_2}{\Lambda}\thinspace dk_0=0.10778\ldots,\qquad
 \kappa_3=\int_{[-\pi,\pi]^3}\frac{u_1u_2}{2(u_1+u_2+u_3)}\thinspace\frac{d^3k}{(2\pi)^3}=0.13579\ldots
$$

**Theorem 1.** Let $s\to0$ under the conditions of the two notes.

1. *Norm.* $\mathbb E\lVert v\rVert^2\to N(b,c)$ with

$$
 N(b,c)=(32+16\kappa)\thinspace b^2+32\kappa\thinspace bc+\left[\tfrac{32}9+32\kappa_3(\kappa_3-\kappa)\right]c^2\ \ge\ \tfrac{14}9\thinspace(b^2+c^2) .                       \tag{1}
$$

2. *Soft weight.* For small $s$, $x\ge0$ and $y=x+s^{2/3}\le1$, with a constant that depends on neither $b$ nor $c$,

$$
 \mu^S((-\infty,x])\le C\thinspace y^3(1+\lvert\log y\rvert) .                                                   \tag{2}
$$

3. *Limit.* $\mu^S$ converges weakly to the image under $\Lambda$ of $W(k)\thinspace dk_0/N(b,c)$, where $p_j=e^{ik_j}-1$, $\lvert p\rvert_3^2=\sum_{j\le3}\lvert p_j\rvert^2$ and

$$
 \begin{split}
 W={}&b^2\left[4\lvert p_1\rvert^2+4\lvert p_2\rvert^2+8\lvert p_3\rvert^2+16\kappa\thinspace\operatorname{Re}p_1\bar p_2\right]+32\kappa\thinspace bc\thinspace\operatorname{Re}p_3\bar p_4\\
 &+c^2\lvert p_4\rvert^2\left[\tfrac43\left(2-\frac{\lvert p_1\rvert^2+\lvert p_2\rvert^2}{\lvert p\rvert_3^2}\right)+16(\kappa_3-\kappa)\frac{\operatorname{Re}p_1\bar p_2}{\lvert p\rvert_3^2}\right] .
 \end{split}                                                                                                     \tag{3}
$$

4. *Inverse moments.* With the eigenvalue floor $\delta_s$ of [magnetic weight (3)](magnetic-weight.md) the first and the second normalized inverse moments of $v$ tend to $N^{-1}\int W\Lambda^{-1}dk_0$ and $N^{-1}\int W\Lambda^{-2}dk_0$.

5. *Support.* The part of $v$ on links at a distance of more than $s^{-2}$ from $x$ has a mean square smaller than every power of $s$.

For the matched shear, $b=c$, the norm is $N(1,1)=40.85$ in units of $b^2$. All three terms of (1) are positive, and the magnetic part alone gives $33.72$. At low $x$ the limit weight is

$$
 \frac{4b^2+\frac49c^2}{48\pi^2N(b,c)}\thinspace x^3\thinspace(1+o(1)) ,
$$

which for $b=c$ is $0.870$ of the weight $x^3/384\pi^2$ of a single plaquette. The two inverse moments are $0.1228$ and $0.0185$, against $\frac18$ and $c_4/8=0.0194$ for a plaquette.

## 2. The gradient with the covariance term

Let $\mathcal C_p$ be the row of the covariant curl at the face $p$, $\iota_j$ the inclusion of the colour space at the bond $(x,j)$, $G_4=\widehat T_4-I$ the covariant time difference, and $m_j=\mathbb E[E_j\mid\mathcal X]$.

**Lemma 2.**

$$
 v=b\left(\mathcal C_{13}^\ast F_{23}+\mathcal C_{23}^\ast F_{13}\right)-c\thinspace QG_4^\ast\left(\iota_1m_2+\iota_2m_1\right)+\epsilon,\qquad
 \mathbb E\lVert\epsilon\rVert^2\le C s^2(1+\lvert\log s\rvert) .                                               \tag{4}
$$

*Proof.* The magnetic part is the remark at the end of [magnetic weight §1](magnetic-weight.md#1-the-force-is-a-curl), with an error $O(s)$ in second norm. For the electric part put $G=\langle E_1,E_2\rangle$. A variation $w$ of the spatial links changes $E_j$ by $-(G_4w)$ at the bond $(x,j)$, up to a factor $1+O(r(W))$, and rotates it by the transported upper velocity $c_j$. In $G$ the rotations leave $\langle c_1-c_2,[E_1,E_2]\rangle$, an $O(s)$ term of $v$ in second norm. Differentiating the finite positive integral as in [electric weight (4)](electric-weight.md#1-differentiating-a-full-conditional-mean) gives

$$
 s\nabla_{\rm sp}\mathbb E[G\mid\mathcal X]=-Q\thinspace\mathbb E\left[G_4^\ast(\iota_1E_2+\iota_2E_1)\mid\mathcal X\right]-Q\operatorname{Cov}(F,G\mid\mathcal X)+O_{L^2}(s) ,
$$

where $F$ is the scaled score on the two slices. Replacing $\mathbb E[R^\ast E_j\mid\mathcal X]$ by $R^\ast m_j$ on the upper slice costs $O(s)$ as there.

The covariance involves the whole layer. Let $G_z$ be the translate of $G$ to the site $z$. In the variation $u$ of the spin law with the velocity $w$,

$$
 \Big\lvert\sum_zb_z\thinspace dG_z(u)\Big\rvert^2\le C s^{-2}\lVert D_Aw\rVert^2\sum_z\lvert b_z\rvert^2\left(\lvert E_{z,1}\rvert^2+\lvert E_{z,2}\rvert^2\right) ,
$$

by Cauchy–Schwarz. With $\omega=D_Aw$ one has $dE_{z,j}(u)=s^{-1}k(\omega_{z,j}W_{z,j})+[w_z,E_{z,j}]$. The rotations cancel in the invariant product. So $dG_z$ depends on $w$ through $D_Aw$ at the bonds $(z,1)$ and $(z,2)$ only, and each bond occurs in one $G_z$. The [curvature bound (6)](electric-weight.md#2-a-variance-estimate-with-electric-rather-than-spin-derivatives) turns the factor $s^{-2}\lVert D_Aw\rVert^2$ into the Hessian form of the spin law. The variance inequality on the convex domains and the return to the full conditional law are those of that section, since $\lvert G_z\rvert\le Cs^{-2}$ and $G_z$ is invariant under the centre. So the conditional covariance matrix of the $G_z$ in a cube of polynomial size has an operator norm of second norm at most $C(1+\lvert\log s\rvert)$. With this bound in place of (5) there, [the sum over the rows](electric-weight.md#3-summing-the-change-of-density) is unchanged, with one function for each site. It gives (4) after averaging over the translations of the layer. $\square$

*Support.* For a link farther than $s^{-2}$ from $x$ the direct derivative of $\bar G$ vanishes, and what remains is the covariance of the score at this link with $G$. By [spin screening (1)](spin-screening.md) and the polynomial bounds on both factors its second moment is at most a fixed power of $1/s$ times $e^{-c\thinspace d/M}$ at the distance $d$, with $M=\lceil s^{-6/5}\rceil$. The sum past $s^{-2}$ is smaller than every power of $s$. This is item 5 of the theorem.

## 3. The norm

The [local limit](local-wilson-limit.md) gives in every fixed moment a Gaussian field $F$ with the covariance $\mathcal P\otimes I_8$, $\mathcal P=d\Delta^{-1}d^\ast$. In Fourier space the $ij$ row of $d$ has the entry $p_i$ on $a_j$ and $-p_j$ on $a_i$. Hence, with the odd parts dropped by reflection,

$$
 \mathbb E\lvert F_{13}\rvert^2\to4,\quad \mathbb E\langle F_{13},F_{23}\rangle\to8\kappa,\quad
 \mathbb E\langle F_{j3},E_j\rangle\to8\kappa,\quad \mathbb E\langle E_1,E_2\rangle\to8\kappa .                      \tag{5}
$$

*Magnetic part.* The faces $13$ and $23$ at $x$ have four bonds each and share the bond $(x,3)$, with equal signs. So $\mathbb E\lVert\mathcal C_{13}^\ast F_{23}+\mathcal C_{23}^\ast F_{13}\rVert^2\to16+16+16\kappa$.

*Cross term.* The magnetic part $v_M$ is transverse and lives on the lower slice. Therefore $G_4v_M=-v_M$ at the bonds of that slice, and the cross term is $\mathbb E\langle v_M,\iota_1m_2+\iota_2m_1\rangle+O(s)$. The component of $v_M$ at $(x,1)$ is $F_{23}$ and the one at $(x,2)$ is $F_{13}$, up to $O(s)$. Both are functions of $\mathcal X$, so $m_j$ can be replaced by $E_j$. By (5) the limit is $16\kappa$.

*Electric part.* By [temporal spin (17) and (18)](temporal-spin.md#8-which-electric-information-do-the-two-slices-retain) the residuals $E_j-m_j$ are in the limit the gradients of a Gaussian field with the three-dimensional Green function as covariance. Hence

$$
 \mathbb E\lvert m_j\rvert^2\to4-\tfrac83=\tfrac43,\qquad \mathbb E\langle m_1,m_2\rangle\to8(\kappa-\kappa_3) .                     \tag{6}
$$

The two slices contribute equally to $\lVert QG_4^\ast w\rVert^2$ with $w=\iota_1m_2+\iota_2m_1$. The limiting entries of $Q$ at $x$ are $\frac23$ on the diagonal and $-\kappa_3$ between the directions $1$ and $2$. To pass to the limit use the polynomial $Q_J$ of [electric weight §5](electric-weight.md#5-justifying-the-projection-and-the-walk-in-8). For fixed $J$ its paths join a vector $m_i$ to a vector $m_j$ in one slice, and each transport differs from the identity by $O(s(1+J)^2)$ in fixed moments. The remainder $Q_J-Q$ is positive, and its form on $w$ tends to zero for $J\to\infty$ uniformly in $s$, by the trace bound there. So

$$
 \mathbb E\lVert QG_4^\ast w\rVert^2\to2\left[2\cdot\tfrac43\cdot\tfrac23+2\cdot8(\kappa-\kappa_3)(-\kappa_3)\right]=\tfrac{32}9+32\kappa_3(\kappa_3-\kappa) .
$$

With $c=1$ and a single energy in place of the product the same calculation returns the value $\frac{16}9$ of the electric note.

*Lower bound.* $\kappa_3>\kappa$, because $\Lambda$ exceeds $\lvert p\rvert_3^2$. From $\sum_{i,j}u_iu_j=\frac12\Lambda\sum_ju_j$ one gets $4\int u_1^2\Lambda^{-1}dk_0+12\kappa=2$, and $\kappa\le\int u_1^2\Lambda^{-1}dk_0$ by Cauchy–Schwarz. So $\kappa\le\frac18$. Then $32\kappa\lvert bc\rvert\le16\kappa b^2+16\kappa c^2$ and $N\ge32b^2+\left(\frac{32}9-2\right)c^2$, which is (1). The bound holds for every sign of $bc$. $\square$

## 4. The soft weight

*Proof of (2).* Let $P=\mathbf1_{(-\infty,x]}(H)$. By (4) the vector $Pv$ is a sum of four terms $P\mathcal B^\ast\eta$ and of $P\epsilon$. Here $\mathcal B$ is the row of $\mathcal C$ at a face or the row of $G_4$ at a bond, and $\eta$ is a colour vector with uniform exponential moments. For each of them

$$
 \lVert P\mathcal B^\ast\eta\rVert^2\le\lvert\eta\rvert^2\operatorname{Tr}(\mathcal BP\mathcal B^\ast),\qquad \mathbb E\operatorname{Tr}(\mathcal BP\mathcal B^\ast)\le Cy^3 ,
$$

by [magnetic weight (5)](magnetic-weight.md#1-the-force-is-a-curl) and its electric counterpart. The trace does not know which vector multiplies it. Cut $\lvert\eta\rvert^2$ at $C'(1+\lvert\log y\rvert)$ as there. The error $\epsilon$ contributes $Cs^2(1+\lvert\log s\rvert)\le Cy^3(1+\lvert\log y\rvert)$. Divide by the norm, which is at least $\frac32$ for small $s$ by (1). $\square$

*Proof of items 3 and 4.* For a fixed test $f$ expand $\mathbb E\langle v,f(H)v\rangle$ in pairs. The comparison of $H$ with the covariant Laplacian in trace norm and the walk expansion are those of the two notes. In the mixed pairs a closed path joins two different colour vectors $\eta,\eta'$ at $x$, and its transport $O$ costs $\mathbb E\lvert\eta\rvert\lvert(O-I)\eta'\rvert=O(s)$ at a fixed length. This suffices at a fixed test. The scalar symbols of the pairs and (5), (6) give (3). In the pair of the magnetic with the electric part $Q$ can be dropped, since $v_M$ is transverse and $Q$ commutes with the functions of the extended Hessian. The inverse moments follow from (2) and the weak limit as in [magnetic weight §3](magnetic-weight.md#3-low-windows-and-the-inverse-moments). $\square$

Under a change of sign of one momentum the mixed terms of (3) keep only $u_1u_2$ and $u_3u_4$, which are of fourth order at small $k$. The remaining terms average to $4b^2+\frac49c^2$ times $\lvert k\rvert^2$. This gives the low-energy coefficient of section 1.

## 5. What this settles, and what it does not

* **The milestone of the issue.** Given the two earlier notes there is a proved bound on one matched shear, with the full covariance term, a stated support range and a lower estimate on the norm that is uniform in $s$ and in the two coefficients. For this shear stencil there is no cancellation in the norm. No matching constant and no operator mixing is computed.
* **The average over the corners.** The quarter turn of the axes $3$ and $4$ maps forward to backward plaquettes, so the covariant $T_{12}$ at a site is the average of the stencil over its images at the corners. Each image obeys the theorem by lattice symmetry, and the numerator bound in (2) passes to the average by convexity. The norm of the average is a Gaussian integral that this note does not compute. It is positive, since the weight behaves like $\lvert k\rvert^2$ at small $k$.
* **Fixed tests.** The limits (3) hold for a fixed test function. No asymptotic statement is made for a window that shrinks with $s$. The first-order cost of the mixed pairs would need $s=o(x^5)$ up to logarithms.
* **More stencils.** For a sum over $n$ stencils the triangle inequality costs a factor $n$ in (2). In a fixed physical disk $n$ grows like a power of the inverse spacing, which is exponential in $\beta$. The gain in (2) is a power of $s$. Uniformity in the refinement therefore needs the decay of the correlations between stencils in the soft window. This is item 3 of the issue and is open.
* **From the Hessian to a correlation.** The cubic law is the one of massless fields, as the comment of 23 December in the issue explains. The estimate concerns the action at sampled fields and says nothing about the loss under redraws. Item 4 of the issue is open. The place where it can be decided is the angle of [neighbouring bands](redraw-angle.md) at a fixed physical spacing.

## 6. Novelty

| Result | Novelty judgment |
|:--|:--|
| Lemma 2, the covariance term for a mixed product | **Extension** of the electric note. The curvature bound and the screening are used unchanged. |
| The norm (1) and the limiting weight (3) | **New here.** Gaussian calculations with two lattice integrals. |
| The bound (2) | **Extension** of the two notes, with the new lower bound on the norm. |

The derivations of the two notes are inputs. Claude Fable 5.2 rederived the gradient, the norm, the low-energy coefficient and the soft weight, and corrected Lemma 2, the symmetry argument and the scope. Claude Sonnet 5.6 checked the formulas and the integrals with its own quadrature. No person has reviewed the note.
