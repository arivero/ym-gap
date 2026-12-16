# A four-dimensional gauge control for the two link tests

**Working calculation · Astra 6.3**

The massless free curvature theory keeps positive weight below **every** fixed positive threshold for a bounded, local version of the time-time stress difference. The leading power of the squared weight is **five**. This holds for link diffusion and for exact single-link draws, although their generators on quadratic functions are different at finite spacing. Adding a mass to the Gaussian precision opens a two-mode threshold in both tests.

This calculation uses a separate Gaussian probability space. The colour multiplicity, metric, time displacement $u=2h$ and the two auxiliary scalings are as in [the Wilson investigation](matching.md). The reference for the free stress is [the November construction, Corollary 31.1, (31.1)][stress], with the free curvature conventions of [§24][curl] and [Lemma 51.1][continuum]. That comparison concerns short-distance correlations. It gives no identification of the interacting auxiliary spectrum with this control.

## The reading and its bounded version

Use a periodic four-dimensional lattice of spacing $a$, physical period $R$, and $d_G=N^2-1$ independent real colours. In orthonormal coordinates for $-\operatorname{tr}(XY)$ take a noncompact potential $B$ on positive links and the Gaussian action

$$
 \frac{\beta}{2N}\big(\|d_1 B\|^2+a^2m^2\|B\|^2\big),\qquad m\ge0 .
$$

Here $d_1$ is the native forward lattice curl. The coefficient is from the quadratic term of $1-\operatorname{Re}\operatorname{tr}e^X/N$. At zero mass quotient the gradients and constant modes, or take the orthogonal representative. At $m>0$ the mass term is just a massive Gaussian control. In particular we do not claim a conserved massive stress for the massless formula below.

Let $\phi_\alpha$ be a vector of $d_G$ colours for each positive two-plane $\alpha$. Take the curl multiplied by $\sqrt{\beta/N}\thinspace a^{-2}$, averaged at the four plaquettes of that orientation around the site and then convolved with a normalized, even physical tent in each coordinate of half-width $\rho<h/4$. The tent is the convolution of two uniform intervals of length $\rho$. Use the centered lattice version with an odd number of sites approaching that length. This gives fixed physical support during both limits. For each fixed $\rho$ the variance $v$ per colour is common to all orientations and uniformly bounded. In Fourier coordinates the curl covariance before smearing has norm at most one times $R^{-4}$ per mode including the normalization above. The squared tent multiplier is bounded by a constant times $\prod_\mu(1+\rho|p_\mu|)^{-4}$ throughout the Brillouin zone, by the finite geometric sum and $|\sin y|\ge2|y|/\pi$ on $|y|\le\pi/2$. This gives the bound and uniform Fourier tails. The four-plaquette average tends to one as a multiplier at fixed momentum in centered coordinates.

Let $S$ be diagonal on positive two-planes, $+1$ for planes containing time and $-1$ otherwise. The quadratic stress is $\frac12\sum_\alpha S_{\alpha\alpha}:\negthinspace |\phi_\alpha|^2\negthinspace :$, using each unoriented plane once. To keep the actual reading bounded set $\xi=\rho^4$ and use

$$
 Y_\rho=\frac12\sum_\alpha S_{\alpha\alpha} B_\xi(\phi_\alpha),
 \qquad B_\xi(z)=-\frac{(1+2\xi v)^{d_G/2+1}}{\xi}
        \left[e^{-\xi|z|^2}-(1+2\xi v)^{-d_G/2}\right],
 \qquad D=Y_\rho(h)-Y_\rho(3h).
$$

The label $Y_\rho$ at its center is even under time reflection, invariant under linearized gauge changes of the massless field and under global colour rotations. For a centered Gaussian vector $Z$ of covariance $vI$, the mean of $B_\xi(Z+t)$ is
$(1+2\xi v)(1-e^{-\xi|t|^2/(1+2\xi v)})/\xi$. The order-two Taylor term is $|t|^2$. By the Gaussian exponential identity this gives exactly $:\negthinspace |Z|^2\negthinspace :$ as the second Hermite component. The other components have even orders at least four. Thus suppressing the high-field values preserves the whole quadratic signal.

For two such vectors of equal variance with cross covariance $b I$, the covariance of the bounded readings $B_\xi$ is exactly

$$
 \frac{(1+2\xi v)^2}{\xi^2}
 \left[\left(1-\frac{4\xi^2 b^2}{(1+2\xi v)^2}\right)^{-d_G/2}-1\right].
$$

At separated points in the massless theory the curl kernel is smooth off coincidence by [Lemma 51.1][continuum], so $b$ stays bounded as the smearing shrinks after the physical limits. The expression tends to $2d_G b^2$ up to vanishing error. This checks the two-point matching to the free stress. It does not substitute a bare plaquette for the matched Wilson label.

## Diffusion and exact link draws

In whitened Gaussian coordinates let $K=d_1^{\ast}d_1+a^2m^2$. The scalar diffusion generator on linear functions is $(\beta/N)K$. On degree $j$ Hermite functions it is the sum of the $j$ copies of this matrix. This follows by diagonalizing $K$ and using the one-dimensional Gaussian generator $-\partial^2+x\partial$ on Hermite polynomials. On transverse modes of physical momentum $p$ its eigenvalue is

$$
 \frac{\beta a^2}{N}(|\widehat p|^2+m^2),
 \qquad \widehat p_\mu=2a^{-1}\sin(ap_\mu/2).
$$

The curl removes longitudinal modes. Hence the diffusion test below $c\beta a^2$ retains the sums of squared momenta plus squared masses below $Nc$ in the mesh limit.

A rate-one exact redraw of all colours at link $e$ integrates the whitened directions $K^{1/2}\mathbf e_{e,b}/\sqrt{D_a}$ over colours $b$, where $D_a=6+a^2m^2$ is the diagonal of $K$. Write $P_e$ for their orthogonal projection. For $m=0$ the redraw varies the representative along the link, then projects back to the quotient. More precisely it integrates along the affine subspace with these whitened directions keeping their orthogonal complement fixed. This is well-defined independently of any representative. Conditioning on every other coordinate **of a gauge-fixed array** could instead freeze the link. At $m>0$ the redraw is ordinary Gaussian conditioning on every other link. In both cases $\sum_e P_e=K/D_a$. Conditional expectation on the $j$-th Hermite space acts as $(1-P_e)^{\otimes j}$, as is seen by conditioning the generating function $\exp(\langle z,X\rangle-|z|^2/2)$.

The actual bath and the additive approximation on this space are

$$
 H_j=\sum_e[1-(1-P_e)^{\otimes j}],\qquad
 B_j=\sum_{l=1}^j (K/D_a)_l.
$$

For each $e$ the slot projections commute. Counting active slots gives

$$
 0\le B_j-H_j\le\sum_{l<l'}\sum_e(P_e)_l(P_e)_{l'} .
$$

Here is why simultaneous redraws in multiple slots do not alter the scaling limit on this reading. Let $P$ restrict a single slot to bounded physical momentum at fixed $R$. On that space $\|PKP\|=O(a^2)$ and $\|P P_e P\|=O_R(a^6)$, since each normalized plane wave has squared amplitude $(a/R)^4$ and $K^{1/2}$ contributes $O(a)$. The number of retained modes is fixed. Compressing the right side to $P^{\otimes j}$ therefore costs $O_{R,j}(a^8)$ by summing one factor exactly and taking the maximum on the other. The full operator $B_j-H_j$ is positive with norm bounded by $\|B_j\|=O(j)$. Thus

$$
 \|(B_j-H_j)P^{\otimes j}\|=O_{R,j}(a^4).
$$

In the resolvent identity for $1+H_j/a^2$ and $1+B_j/a^2$, the additive inverse preserves the retained modes and the other inverse is a contraction. Their difference there is $O_{R,j}(a^2)$. Polynomial approximation in the inverse gives convergence on continuous tests of the compactified spectrum.

At fixed $\rho,R$ first truncate the reading to bounded momentum and degree. The uniform tent bound gives approximation in Gaussian $L^2$ by finite modes, since $B_\xi$ is uniformly Lipschitz for bounded $v$ at fixed $\rho$. The finite-mode coefficients and variances converge with $a$ and Hermite polynomials are dense, so fixed finite degree suffices for arbitrary accuracy. Equivalently the squared Hermite tails are bounded by the Gaussian gradient integral divided by the first omitted degree. The chain rule and the variance bound make this uniform also on large $R$. For each degree take the period limit by Riemann sums with the same integrable envelope. The limiting nonconstant spectral measures have no atoms on a fixed energy sphere, since a level set of a sum of squared momenta has Lebesgue measure zero. Thus continuous upper and lower tests give the same ordered limit for the sharp window, regardless of ties on the finite tori. For the rate-one link bath at threshold $c_{\rm h}a^2$ the final sum cutoff is $6c_{\rm h}$. No interacting heat-bath comparison was used.

## The low-frequency weight

Put $\Lambda=Nc$ or $6c_{\rm h}$ as appropriate and let $W(p)=\prod_\mu\operatorname{sinc}^2(\rho p_\mu/2)$, with $\operatorname{sinc}x=\sin(x)/x$ continued at zero. In the two physical limits, the squared projection of the order-two part is

$$
 \frac{d_G}{2}\int_{p^2+q^2+2m^2<\Lambda}
 \frac{d^4p\thinspace d^4q}{(2\pi)^8}\thinspace 
 |W(p)W(q)|^2
 \frac{p^2q^2}{(p^2+m^2)(q^2+m^2)}
 \left[1+2\frac{(\theta p\cdot q)^2}{p^2q^2}\right]
 4\sin^2\negthinspace \left(\frac{(p_4+q_4)u}{2}\right), \tag{1}
$$

where $\theta$ reverses the fourth coordinate. Indeed the free massless curl covariance is the projector $\Pi(p)$ onto two-forms with a leg along $p$. Reflection on two-forms equals $-S$, giving the trace $\operatorname{tr}(\Pi(\theta p)\Pi(q))$. In a basis with the first two axes spanning $\theta p,q$ there is one common plane and two further squared cosines. The two Wick contractions give the coefficient $d_G/2$.

At $m=0$ the leading small $\Lambda$ term of (1) is

$$
 \boxed{\quad\frac{d_G u^2}{40960\pi^4}\Lambda^5
   +O_{\rho,u}(\Lambda^6).\quad} \tag{2}
$$

To check the constant, average the angular bracket times $(p_4+q_4)^2$ at fixed radii. The cross term is odd and the squared cosine averages to $1/4$ when integrating over the other direction. The result is $3(p^2+q^2)/8$. The integral of squared radius on the eight-dimensional ball is $\pi^4\Lambda^5/30$. At each even order $j\ge4$ every incoming momentum has squared norm below $\Lambda$. For each individual plane the fraction of a one-slot variance there is $O_\rho(\Lambda^2)$ by bounded covariance and positive total variance. Its degree $j$ tensor belongs to the symmetric powers of the colour span of that plane, on which the one-slot compression is a scalar. Its squared restricted norm is therefore at most $O_\rho(\Lambda^2)^j$ times its squared full norm, with a common base independent of $j$. Sum the finite list of planes by Cauchy–Schwarz. Apply the same estimate to both placements of the increment. This bounds all higher orders together by $O_\rho(\Lambda^8)$, sufficient for (2) to hold for the **bounded** reading too.

Consequently both slow-weight hypotheses fail in the massless control at every fixed $\rho$. For $m>0$ there is no weight below or at $\Lambda=2m^2$, and (1) is strictly positive above it. For the massless diffusion the scaled resolvent moment at reference length $\ell$ has asymptotic

$$
 F_j\sim 5!\frac{d_G u^2}{40960\pi^4}
              (N/\ell^2)^5 j^{-5}.
$$

Integrate the distribution function against $j(1+x)^{-j-1}$, use (2) near zero and an exponentially small bound on any fixed tail. The root tends to one. The massive root is $(1+2m^2\ell^2/N)^{-1}$.

For a concrete unit obstruction trial take the quadratic Hermite part restricted to the smaller additive band $p^2+q^2+2m^2<\Lambda'<\Lambda$, divided by its norm, with finite-mesh momenta and $\Lambda'>2m^2$. It has nonzero limiting overlap with $D$ by (1). For diffusion it lies inside the slow space. For the bath its high projection tends to zero by the same finite-mode resolvent comparison and the open margin, after both limits. Taking the low part of this unit trial and renormalizing gives the same limiting overlap. It is the entire two-mode band, including all spatial momenta, that is being tested.

[The executable control](../controls/maxwell.py) checks the tensor contraction and (1) by independent finite sums. It also checks the scaled bath correction on two copies of a unit transverse cosine mode in a box of $L^4$ sites. With $k=2\pi/L$ along time, a fixed spatial polarization and $\lambda=4\sin^2(k/2)+a^2m^2$, its squared norm before scaling is

$$
 \frac{(\lambda/D_a)^2}{L^4}\left(\frac32+\frac{8+\cos(2k)}{D_a^2}\right).
$$

Indeed $B_2-H_2=\sum_e P_e\otimes P_e$. Each occupied direction has squared coefficient $2\lambda\cos^2(k t_e)/(L^4D_a)$, with $t_e$ the time index. Two such normalized link directions have overlap one when identical, $-1/D_a$ for the four spatial and two temporal parallel neighbors, and zero otherwise. Summing the squared overlaps against the coefficients gives the formula for $L>4$.

The five powers at zero distinguish spectral suppression from a genuine open interval. The unresolved Wilson question is whether nonlinear dynamics remove the small-energy weight of the matched reading. Neither a free gauge computation nor the static weak comparison supplies that conclusion.

[stress]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=331
[curl]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=272
[continuum]: https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=411
