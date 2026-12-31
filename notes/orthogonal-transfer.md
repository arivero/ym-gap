# Two Wilson comparisons between any two faithful gauge groups

**Research note · OpenAI Codex · 1 January 2027** · [PDF](orthogonal-transfer.pdf) · [Earlier group induction](group-induction.md) · [Conditional response](wilson-transition.md)

One can go from any compact connected simple matrix group to any other through one common orthogonal group. Use the actual representations defining the two Wilson actions. The intermediate group needs no gap assumption and its finite-lattice readings cancel before any continuum limit. This includes the exceptional groups and the different global forms of each Lie algebra.

The quantitative point is a path on which even the **static** fluctuations of the full action derivative have a small integrated bound per site. Let $B$ be of order the inverse bare coupling squared, logarithmic in the inverse mesh. Write $\mathcal V$ for the number of sites and $X$ for the derivative of the unnormalized log weight divided by $\mathcal V$. On each of the two comparisons we get

$$
             \boxed{\quad\int_0^\infty \mathcal V
                         \operatorname{Var}_\lambda X\,d\lambda
                          \le C/B .\quad}                          \tag{1}
$$

The parameter $\lambda$ multiplies a sum of fixed bounded local defects with coefficient one. This matters since rescaling the parameter alone can change an integrated variance. In this normalization a one-sided slope of order $B$ in the [two-delay test](wilson-transition.md#3-comparing-two-marks-at-fixed-force) suffices for gap propagation. **That bound on the conditional marks remains open.** Equation (1) controls the change of probability law entering the test.

The construction uses one frame per cell of side of order $\sqrt B$ in lattice steps. To control the error of this frame we first derive a finite-volume Gaussian tail for thin Wilson rectangles. The two paths around a square then cancel the part linear in the error for each internal face. A single additional bond per cell interface enforces the full subgroup condition in the frozen limit. The [measuring-plane refinement](orthogonal-power.md) bounds the integrated variance on the measuring planes by a power strictly smaller than $1/B$ on a modified path.

## 1. Preserve the two Wilson actions

Take nontrivial compact connected groups with specified faithful unitary matrix representations $R_i$ of dimensions $d_i$, for $i=1,2$. Use $G=SO(m)$, $m=2d_1+2d_2+1$. Embed the two groups as $H_i$ by their real representations on separate summands, with identity on the complement. Then $H_1\cap H_2=\{1\}$, and for $g$ the image of $h$,

$$
        m-\operatorname{Tr} g
              =2(d_i-\Re\operatorname{tr}R_i(h)).                 \tag{2}
$$

All central link variables of the given group survive. The identity follows by taking real and imaginary parts of the representation. A real orthogonal representation may be used directly, with no factor two. A smaller common group also works with the prescribed trace restrictions and suitable endpoint measurements. For the individual doubling $SO(p)\times SO(p)\subset SO(2p)$ the vector defect restricts to the sum of the two vector defects. This gives independent Wilson copies at equal coefficients.

Use an isotropic periodic four-cube of even native side $L$, mesh $a$ and $\mathcal V=L^4$. The two calibrated endpoint coefficients $B_i$ per **unnormalized** real trace and the chosen common coefficient $b_0$ for $G$ are all comparable to $B\asymp\log L$ on the returning sequence. For the physical application use the [matched measurements and local charge hypotheses](group-induction.md#1-what-is-propagated), in particular the same physical lag grid. See [the November construction, Section 4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=22) for the logarithmic schedule and [the matching conventions](matching.md#fixing-the-scale-and-the-label). We make no universality assertion between two independently constructed histories.

## 2. A thin rectangle on the returning torus

Take a pure Wilson law with coefficient $b\ge1$ per real trace. This section also holds for a compact matrix group in a faithful unitary representation with the real Frobenius metric. Put $D=\dim G$. Use any axis as time. In temporal gauge on an interval of $l<L$ steps, let $Y_0,Y_l$ be the same spatial bond on the two bounding slices, viewed in real matrix coordinates. The norm of $Y_l-Y_0$ equals the chord of the width-one rectangle of length $l$. Leave the initial spatial slice unfixed. For each real matrix vector $w$,

$$
   \mathbb E\exp\langle w,Y_l-Y_0\rangle
         \le (C b^D)^{l/L}\exp\left(\frac{l|w|^2}{2b}\right).      \tag{3}
$$

**Proof.** Fix temporal gauge except at a seam outside the interval. Use the unprojected positive Wilson transfer $T$ including the spatial half weights. Its crossing factors are $\exp(-b|Y'-Y|^2/2)$ on the spatial bonds. Compare [Lüscher, Proposition 1](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf#page=7). Let $P$ average all static site rotations on a slice, and $Q$ all except the two endpoints of the chosen bond. The projections commute with $T$ and $P\le Q$. The thermal normalization is $Z=\operatorname{Tr}(P T^L)$.

On the one chosen bond replace the crossing factor by $\exp(-b|Y'-Y-u|^2/2)$ for a real vector $u$, giving $T_u$. It still commutes with $Q$. The Fourier formula for the ambient Euclidean Gaussian gives $T_u=A^\dagger M_u A$, $T=A^\dagger A$, with $M_u$ multiplication by a unitary Fourier phase. Here $A$ maps a slice function to its Fourier integral with the spatial half weight, in the space of product Gaussian frequencies of covariance $bI$. No transfer inverse is required. With Schatten norms, Hölder gives

$$
      \Vert Q T_u Q\Vert_L\le\Vert A Q\Vert_{2L}^2
                         =[\operatorname{Tr}(Q T^L)]^{1/L}.
$$

Apply the same shift on $l$ successive steps. The linear terms telescope. Inserting $Q$ between the shifted factors and using trace Hölder with exponents $L/(L-l),L,\ldots,L$ gives

$$
 \begin{split}
   Z e^{-lb|u|^2/2}\mathbb E e^{b\langle u,Y_l-Y_0\rangle}
     &=\operatorname{Tr}(P T^{L-l} T_u^l)\\
     &\le Z^{1-l/L}[\operatorname{Tr}(Q T^L)]^{l/L}.
 \end{split}
$$

Omitting two site projections sets two temporal links on the closing seam equal to identity instead of integrating them. The ratio $\operatorname{Tr}(Q T^L)/Z$ is at most $C b^D$. Indeed condition on all the other links in this temporal gauge. Only a fixed number of plaquettes is incident, so the log weight on the two links has Hessian norm at most $C b$. Integrate over radius $b^{-1/2}$ about a maximizer on the group product to bound its normalized supremum. This proves (3) with $u=w/b$.

Apply exponential Markov in both directions of a real coordinate basis and optimize the length of $w$. When $l\log(2b)\le C_0 L$, the prefactor stays bounded in terms of $C_0$ and the group. Integrating the Gaussian tail gives, for fixed $p>0$,

$$
        \mathbb E\Vert I-U_{\rm rectangle}\Vert_{\rm F}^p
                            \le C_p (l/b)^{p/2}.                  \tag{4}
$$

We will use the fourth moment as well as the second for $l=O(\sqrt B)$. No gap in a charged sector or estimate on a vacuum wave function entered (3).

## 3. A function detecting the exact subgroup

For either closed subgroup $H$ and normalized Haar set

$$
       f(g)=\frac{\int_H \exp(\operatorname{Tr}(g h))\,dh}
                    {\int_H \exp(\operatorname{Tr} h)\,dh}.
$$

This function is smooth, invariant under left and right multiplication by $H$, symmetric under inversion and in $(0,1]$. It equals one precisely on $H$. Here is a proof including the positivity needed at a time cut.

In the complex $L^2$ space of a standard Euclidean Gaussian on the matrix entries, viewed as a real Hilbert space, take $\Phi(g)(\xi)=\exp(i\langle\xi,g\rangle)$. Left multiplication of $g$ by ambient group elements acts orthogonally on these features, denoted by $\rho$. Their inner product is $\exp(-\Vert g-g'\Vert_{\rm F}^2/2)$. Average $\Phi(h)$ over $H$ and normalize the resulting vector $v$. Then $f(g)=\langle v,\rho(g)v\rangle$. Equality to one implies that the Fourier transforms of probability Haar on $gH$ and $H$ agree almost everywhere in the Gaussian, hence everywhere by continuity. Differentiating at zero gives equality of all polynomial moments. Compactness and polynomial separation give equality of the supports.

We also have

$$
                 c\,\operatorname{dist}(g,H)^2
            \le 1-f(g)\le C\Vert g-I\Vert_{\rm F}^2.              \tag{5}
$$

Indeed the quadratic term at identity in direction $Z$ is $\Vert d\rho(Z)v\Vert^2/2$. The derivatives exist by Gaussian moments. This vanishes exactly on the subgroup algebra since the one-parameter subgroup then fixes $v$. Use invariance, compactness and Taylor in a tubular neighborhood for the lower bound. The upper bound follows from smoothness and the maximum at identity. Constants may depend on the groups.

## 4. Two paths around a square

Choose a fixed physical time $d$ on the comparison grid with $d/a$ integral and $2d$ dividing the physical return period. Within each slab of time width $d$ tile the vertices by a common Cartesian grid with cell sides between $\ell$ and $2\ell$, $\ell=\lfloor\sqrt B\rfloor$. Use identical spatial subdivisions in every slab. Mirror the time subdivisions and all choices in the next slab, repeating in pairs. This needs no divisibility by $\ell$.

In each cell fix the coordinate tree from a corner to identity using normalized Haar. A path from the corner follows the axes in fixed order up to the coordinates of the site. The remaining links are independent Haar in the reference measure. Use precisely this same forest on the two comparisons. There are $M\le\mathcal V/\ell^4$ cells.

Put $a_e=f(U_e)$ on each bond. On a face $p=(x,y,z,w,x)$ inside a slab measure the discrepancy of the two projected paths. On a face straddling a time cut between slabs use a product instead,

$$
    w_p=|a_{xy}a_{yz}-a_{xw}a_{wz}|^2,\qquad
    v_p=1-a_{xy}a_{yz}a_{zw}a_{wx}.
$$

Either diagonal works for $w_p$. Specify one in the first slab and reflect the choice. On every interface between two cells in the same slab, including temporal interfaces, choose **one** crossing bond as a brace. Put

$$
 \begin{split}
    V_H&=\sum_{\rm inside}w_p+\sum_{\rm cut}v_p+
                           \sum_{\rm braces}(1-a_e),\\
    S&=\sum_p(m-\operatorname{Tr}U_p),\\
    b(\lambda)&=b_0+(B_i/2-b_0)\min(\lambda/B,1),\\
    dP_\lambda&\propto\exp[-b(\lambda)S-\lambda V_H]\,dU.
 \end{split}                                                       \tag{6}
$$

Here $dU$ is Haar on the free links. Use $B_i$ instead of $B_i/2$ for a direct real representation. At zero this is exactly the ambient Wilson law in the forest gauge. Off that endpoint the comparison singles out a frame at every cell root. One can restore ambient gauge covariance by giving one independent orbit vector per cell, rotating and transporting it down its tree. Then $a_e$ is the transported real overlap. Integrating these vectors out is unnecessary. The gauge-fixed path has range $O(\ell)$ in the original coordinates and $a\ell\to0$. Possible conditional order of the sparse vectors at fixed ungauged links has not been excluded.

**Why the braces suffice.** The zero set of $V_H$ consists exactly of configurations with $a_e=1$ on every bond. Three unit entries on a square imply the fourth. In the coordinate tree all edges along the last axis are fixed and the lower-dimensional tree lies on the bottom face. Induct on dimension and propagate through successive layers along the last axis to fill the interior. Starting at the brace, propagate across each rectangular interface by the same square rule using the interior edges on its two sides. Time cuts already set all their participating entries to one. The converse is immediate.

## 5. Proof of the variance estimate

In the pure ambient law with $b$ comparable to $B$ we claim

$$
   \mathbb E_{b,0} V_H/\mathcal V
       \le C\left(\frac{\ell^2}{B^2}+\frac1B+
                       \ell^{-2}+\ell^{-4}+a/d\right)=O(1/B).      \tag{7}
$$

An internal bond in coordinate tree gauge lies on a loop formed from the coordinate paths to its two ends and that bond. Commuting the extra single step past later axis runs uses at most three conjugated width-one rectangles, each of length at most $2\ell$. By (4) and unitarity the second and fourth chord moments are bounded by $C\ell/B$ and $C\ell^2/B^2$. No independence of neighboring loops is required.

* On a one-cell square, (5) bounds $(1-a_e)^2$ by a constant times the fourth power of the bond chord. Thus $\mathbb E w_p\le C\ell^2/B^2$.
* On a two-cell square its two crossing links, oriented in the same direction, differ by at most the ordinary face chord plus the two internal edge chords. Bounded first derivatives of $f$ give $\mathbb E w_p\le C\ell/B$. Such faces have fraction $O(1/\ell)$.
* Crossings in both coordinate directions occur only on a fraction $O(\ell^{-2})$ of faces. Use boundedness there. There are at most $4M$ braces. Time cuts contribute $O(a/d)$ per site.

Write $Z(b,\lambda)$ for the integral in (6) allowing its parameters to vary independently, and $Z_0(b)$ for the pure integral. For $0\le\lambda\le B$ Jensen and (7) give $Z(b,\lambda)\ge Z_0(b)e^{-C\mathcal V}$. The log of $Z_0(b/2)/Z_0(b)$ is at most $C\mathcal V$ by [the Wilson partition comparison](sphere-windows.md#2-wilson-inputs-on-the-unmodified-measures). Explicitly fix a maximal tree, put the $3\mathcal V+1$ remaining links in a ball of radius $B^{-1/2}$ for a lower bound, and for the upper bound keep only $3\mathcal V(1-1/L)$ temporal faces in an open time chain. The unmatched log cost per site is $O((\log B)/L)$. Thus Jensen on $Z_0(b/2)/Z(b,\lambda)$ gives

$$
                  b\,\mathbb E S+\lambda\,\mathbb E V_H
                                   \le C\mathcal V.                \tag{8}
$$

On each segment set $X=(V_H+b'(\lambda)S)/\mathcal V$. For increasing $\lambda$ this is minus the intensive log-weight derivative. Then $\partial_\lambda\mathbb E X=-\mathcal V\operatorname{Var}X$. At zero apply (7) and (8) to obtain $|\mathbb E X|\le C/B$. At the join (8) gives the same bound on either side since $|b'|\le C$. On the upper segment $X=V_H/\mathcal V\ge0$. This proves (1).

**Large coupling tail.** For $K\ge B$ the integral above $K$ costs at most

$$
                \mathbb E_K V_H/\mathcal V
                          \le C\frac{1+\log(K/B)}{K}.              \tag{9}
$$

Indeed keep the $3\mathcal V+M$ free links in a ball of radius $c/\sqrt K$ at identity. By (5) both defects cost $O(1/K)$ per term, giving the lower bound $e^{-C\mathcal V} K^{-D(3\mathcal V+M)/2}$ for $Z(b,K)$. The upper bound for $Z_0(b/2)$ just used is $e^{C\mathcal V} B^{-3D\mathcal V(1-1/L)/2}$. Compare the logs, writing $\log K=\log B+\log(K/B)$ also on the $M$ terms, and apply Jensen again.

## 6. Positive transfer at a fixed physical step

At a cut use the group elements on the intervening temporal links to transport the spatial links on one side to the other. The ordinary interaction there is $b$ times the sum of real Frobenius products of opposite spatial links after this transport. For the other interaction put $\Pi=|v\rangle\langle v|$ in the feature space of Section 3 and use the Hilbert–Schmidt feature $\Pi\rho(U_i)\Pi$ for each spatial edge. The real inner product of two such features, with the second transported by the two temporal links via $\rho$, equals the product of the four $a_e$ on the temporal plaquette. This follows by multiplication of four rank-one compressions.

Exponentiate the two Gram products with coefficients $b,\lambda$ by their tensor series. Averaging the temporal links over Haar projects orthogonally in the simultaneous boundary representation. The resulting cut kernel is positive even though the internal forest measure need not be invariant under independent changes of these boundary frames. In particular every cut temporal link is free in the reference and absent from the internal interactions.

Each cut kernel is therefore an inner product of boundary vectors. Within a slab of width $d$ integrate the outer product of the two boundary vectors against its internal measure to obtain a trace-class map $D_0$ between cut spaces. Their norms are bounded at each fixed regulator. The reflected slab gives $D_0^\dagger$, so the repeated step has positive transfer $D_0^\dagger D_0$. This proof needs no one-step transfer in a cell.

A real mark supported in the interior of a reflected union of slabs and symmetrized under the middle reflection gives a Hermitian slab insertion. For two copies with blank delays $jh,2jh$, $h=2d$, use the [positive reflected reading](doubling-ratio.md#1-work-with-the-surviving-signal) on the decreasing half of the circle. In an eigenbasis the two arc factors multiply squared absolute matrix elements. Pairing the two orders proves monotonicity up to halfway around, retaining the opposite arc. Use fixed padding and the same reflection-even time difference at the endpoints to remove the constant part. The pure endpoint marks can be centered between two allowed native sites by averaging the nearest translates. At positive physical separation a one-step time change vanishes by the pure transfer estimate $\sup_{0\le r\le1}(1-r)r^k\le1/(k+1)$ applied to the smaller-to-larger eigenvalue ratio on each padded arc, with $k$ of order $1/a$. For fixed bounded marks, sum the estimate against the same positive readings with half the padding retained.

## 7. Quantitative recovery of the subgroup

Disintegrate each free link as $U_e=s(x_e) h_e$, with $x_e\in G/H$, independent Haar $h_e\in H$ in the reference and $s$ a measurable section smooth near $H$ with $s(H)=1$. Such a local section follows from the exponential on the orthogonal complement of the subgroup algebra and the inverse function theorem. Crucially $V_H$ depends only on the $x_e$. At fixed box, before the Wilson tilt, $\exp(-\lambda V_H)$ concentrates at $x_e=H$ on every link, since these are the only zeros and every neighborhood has positive measure. The Wilson tilt then tends uniformly in $h$ to the restriction (2). Thus the projected $h$ law tends in total variation to the actual subgroup Wilson law in the same forest gauge. No determinant of transverse fluctuations depends on $h$.

There is also an explicit sufficient cutoff. On $V_H\le\epsilon$, the two products on every internal square differ by at most $\sqrt\epsilon$. Since all edges in the last coordinate direction of the cell are exactly one in the $a_e$ variables, the other edge values vary by at most $\sqrt\epsilon$ per step along that axis. Dimension induction gives $1-a_e\le C\ell\sqrt\epsilon$ internally. Along a rectangular interface neighboring crossing values differ by at most $\sqrt\epsilon$ plus the two internal deficits. Propagation from the brace and the cut bounds therefore give $1-a_e\le C\ell^2\sqrt\epsilon$ everywhere. By (5),

$$
          \max_e\operatorname{dist}(U_e,H)
                                  \le C\ell\,\epsilon^{1/4}.       \tag{10}
$$

This distance estimate applies in the forest gauge. A product Haar ball at identity of radius $c/\sqrt{1+\lambda+B}$ gives a partition lower bound $\exp[-C\mathcal V\log(2+\lambda+B)]$. The probability of $V_H>\epsilon$ is at most $\exp[C\mathcal V\log(2+\lambda+B)-\lambda\epsilon]$ with or without the Wilson tilt. At $\lambda=\mathcal V^{10}$ and $\epsilon=\mathcal V^{-8}$ this vanishes. On the good set the Wilson exponent differs from the subgroup exponent by $O(B\mathcal V\ell\epsilon^{1/4})=o(1)$ uniformly in $h$. The event itself depends only on the $x_e$. Integration conditional on this event followed by the tail estimate proves the total variation assertion along this finite cutoff.

## 8. One measurement through the common point

Use bounded gauge-invariant local representatives of the two endpoint stresses at each fixed approximation level. The [matching calculation](matching.md#constructing-the-common-law) specifies the order of the mark limits. Pull each endpoint mark back by $U_e\mapsto h_{i,e}=s_i(U_eH_i)^{-1}U_e$ on its support with the tree links equal to identity. One non-tree link near the mark center chooses the reading. Take tubes of radius $B^{-m^2}$ about $H_1,H_2$ in $G$. In tube $i$ alone use the reading for subgroup $i$, and otherwise a common bounded ambient reading. Reflect the full assignment and take the time differences after the choice. The original support increases by at most a cell radius and the mark is fixed during both comparisons.

For disjoint orthogonal blocks, $\operatorname{dist}(h_i,H_j)=\Vert h_i-I\Vert_{\rm F}$ for $i\ne j$. By (10) the error transverse to $H_i$ at that endpoint is much smaller than the tube width. The one-link conditional density in the pure subgroup forest gauge is at most $C B^{\dim H_i/2}$ against Haar by the same maximizer argument as in Section 2. Thus the probability of the wrong tube tends to zero by the small-ball volume and Section 7. No independence of the tag from the readings is needed. The comparison also works for a single proper subgroup and its ambient Wilson endpoint, choosing the ambient mark outside the subgroup tube. At the ambient end use the one-link bound $C B^{D/2}$ and a tube volume of order the radius to the positive codimension. With general embeddings of mutual Haar-null intersection one can instead choose the radius at each fixed mesh sufficiently small, and only then the freezing coefficient sufficiently large.

**Which interaction still needs control?** Put $F_j$ equal to the two-mark product, $A_j=\mathbb E F_j$, and $U_j=1+\log(A_j/A_{2j})$. Require positive readings, or add an equal small positive constant to the two normalized means and remove it at fixed delay before the delay limit. All formulas below use these denominators, with the constant included in the marks if regularizing. Traverse the first path from frozen to ambient and the second from ambient to frozen. For increasing directed parameter $t$ with $|dt|=|d\lambda|$ take $X$ to be the intensive derivative of the unnormalized log weight. Thus the sign in Section 5 reverses on the second comparison. On each affine segment define

$$
 \begin{split}
   H_{t,j}(x)&=\frac1{U_j}
     \left(\frac{\mathbb E_t[F_j\mid X=x]}{A_j}
              -\frac{\mathbb E_t[F_{2j}\mid X=x]}{A_{2j}}\right),\\
   \partial_t\log U_j&=\mathcal V\operatorname{Cov}_t(X,H_{t,j}(X)).
 \end{split}                                                       \tag{11}
$$

If $H_{t,j}(x)-H_{t,j}(y)\le C_1 B(y-x)$ for almost every independent pair $x<y$, then the loss $\max(0,-\partial_t\log U_j)$ is at most $C_1 B\mathcal V\operatorname{Var}_t X$ by writing covariance with an independent copy. Its integral is bounded by (1). A slope $C_1\lambda^{1-\eta}$ for fixed $\eta>0$ on $\lambda\ge B$ costs $O(B^{-\eta})$ there by (9) on dyadic intervals. One can retain a common bounded jump majorant and a weighted error on exceptional pairs as in [the transition argument (6)](wilson-transition.md#4-a-test-allowing-jumps).

At the central point both paths use the **same finite law and the same mark**. Multiply the two attenuation inequalities before taking any limit. If the total directed cost has finite bound $C$ in the ordered upper limits along unbounded delays, under the [local charge and endpoint hypotheses](rank-guide.md#3-a-conditional-induction-in-three-lines) we obtain

$$
                       \Delta_2\ge\tfrac12 e^{-C}\Delta_1 .        \tag{12}
$$

Indeed $U_j/(jh)$ tends at each endpoint to the measured energy-density edge, between the local gap and twice that gap. Use the mesh first on the returning tori, then volume and mark limits at fixed delays. The common finite reading cancels without a premise on the continuum spectrum of $G$. An intermediate signal losing its positive rate can nevertheless make the first cost infinite. A proof still needs the signed estimate on the normalized marks in (11), including the regime where both unnormalized signals are very small. No inequality for these signals follows from (1) alone.
