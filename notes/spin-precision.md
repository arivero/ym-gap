# Alignment of two temporal spin samples at the fluctuation scale

**Working derivation · Astra 6.3**

**Extension to distant positions.** [One common center](common-center.md) suffices for any fixed list of predetermined positions with no bound on their pairwise distances.

The sharp leading coefficient in [the two-slice estimate](temporal-spin.md) is a mean square. To pass to a patch containing arbitrarily many polynomially spaced tests we need higher moments. In the notation of that calculation, for every fixed $p<\infty$ we obtain

$$
     \boxed{\quad
       \|R_x-\mathbb E[R_x\mid\mathcal X]\|_p\le C_p s,\qquad
          \|R_x-R'_x\|_p\le 2 C_p s ,
            \qquad s=\sqrt{3/\beta} .\quad}                       \tag{1}
$$

The second matrix comes from an independent spin sample given the two spatial slices. Constants are uniform on the original fine Wilson histories. We will use the notation negligible for $O_k(s^k)$ at every fixed $k>0$.

## 1. A weighted divergence bound of fixed order

Use left derivatives $X_i$ on individual links with the Lie directions included in the index. Put $D_i=sX_i$ and $D_i^{\ast}=-D_i+D_i S$ in the actual Wilson density, where the second term multiplies by the scaled derivative of the action. For a finite vector array $h$ let $\|D^r h\|_{p,2}$ denote the $L^p$ norm of the counting Euclidean norm over **all** its indices including the $r$ ordered derivatives. We use

$$
        \left\|\sum_i D_i^{\ast}h_i\right\|_{2k}
                  \le C_k\sum_{r=0}^{2k}\|D^r h\|_{2k,2}          \tag{2}
$$

with no volume factor, for each fixed integer $k\ge1$. The proof uses the bounded locality of the original plaquettes. In particular it does not require a bound on the unscaled score over the whole lattice.

Here is an integration by parts proof. Expand the $2k$-th moment for a real array, using separate numbered copies. On taking one divergence out by parts, its derivative acts only on the other factors. When it hits another divergence use

$$
        D_i D_j^{\ast} h_j
             = D_j^{\ast}D_i h_j -[D_i,D_j] h_j+(D_iD_j S) h_j .
$$

The bracket is a bounded linear combination of scaled derivatives on the same link, with the extra factor $s$. All derivatives of $S$ of orders $r\ge2$ in these scaled variables have size at most $C_r$, and vanish unless all the indicated links lie in one plaquette. This includes repeated differentiations on one link. Continue until no divergence remains. There are finitely many term types depending only on $k$, each with one factor of $h$ or its ordered derivatives per original copy. Each step removes at least one divergence and uses at most one more derivative slot on such a factor.

For clarity, the index sums in this expansion can be bounded before field integration. An index released from a divergence remains at the value slot of its own copy. It either goes to a derivative of a different copy, or to an incidence constraint. In the latter case the commutator connects the released index to the value index of a different copy on the same link, or the differentiated action connects those two indices on a common plaquette. Later derivatives of that action place further released indices in the same plaquette. Thus each independent summed location occurs in at least two **different** $h$ factors. For a bracket its additional Lie slot is on the already constrained link. Choose a representative link in each incidence constraint and sum over the bounded list of offsets and colors relative to it. Direct derivative incidences use one common index. For a fixed offset choice the remaining sum of absolute products is at most the product of the counting square norms. To see it sum each shared index in turn, using Cauchy–Schwarz on two participating factors and bounding other participants by their square norm in that index. Multiple occurrences inside one factor restrict its square sum to a subset, with bounded multiplicity for the finite color and offset choices. Every index being summed appears at least twice until its turn. This also covers a derivative landing on an earlier differentiated action. Hölder in the field measure now gives (2). Apply componentwise to fixed-size matrices.

## 2. Higher moments of the magnetic approximation

Use (5) of [temporal spin](temporal-spin.md#2-constructing-the-estimator) with $\lambda=1$, so $\mu=s^{2/3}$, and write $D=\mu^2G$ for the averaging operator, distinguished from the scaled derivatives $D_i$ by its missing index. For its magnetic error formula (11), the fields $E,E'$ already have bounded moments of each fixed order, and $D$ is a contraction in those site moments by the positive scalar walk majorant. It remains to estimate $Z'_x$ of (11) in (2), where $h=Z'_x/s$.

For every fixed order $r$ and finite $p\ge2$,

$$
       \|D^r(Z'_x/s)\|_{p,2}\le C_{r,p}\mu^{3/2}.                 \tag{3}
$$

First consider derivatives of $Z_{y,e}/s$ from [temporal spin (10)](temporal-spin.md#4-averaging-the-noisy-plaquette-reading). Including the square sum over $r$ derivative slots at fixed $y,e$ costs at most $C_{r,p} h_0(e-y)$ in $L^p$, with $h_0$ the summable envelope in that estimate. Indeed the only growing support is the path to $e$, a simple path of length $O(1/s)$ in (8) of the local calculation. A scaled derivative of that transport costs a factor $C s$ per differentiated slot at any of its links, with the fixed group derivatives bounded. Its square sum per slot therefore costs at most $C s\sqrt{1/s}$. The normalized local reading has fixed support and all its nonzero scaled derivatives of positive order have bounded size. For the undifferentiated reading use its moment bound.

For $j$ derivatives on $G_{xy}$ use the differentiated inverse identity repeatedly. Each term is an ordered chain of $m+1$ Green factors with $m\le j$ differentiated spatial bond matrices between them. The derivatives on any one matrix have to be on the two spatial links of that bond, so cost only a fixed number of choices and $C_j s^{\text{number of slots}}$. By (7) of temporal spin the counting square norm in $y$ and the derivative slots is bounded pointwise by

$$
               C_j s^j\left(\sum_z g(z)^2\right)^{(m+1)/2}
                           \le C_j s^j\mu^{-(m+1)/2}.
$$

Indeed square each scalar chain and sum its successive bond positions starting at the last end, with only bounded shifts for the two endpoints. In the product rule for $Z'_ x/s$, the remaining sum in $y$ against $h_0(e-y)$ costs its absolute sum by convolution from the spatial $y$ indices to the link indices $e$. More explicitly take the $L^p$ norm first in each entry and use the counting square norm of those bounds, an upper bound since $p\ge2$. The scalar Green bounds are deterministic. Multiplication by $\mu^2$ leaves at most $C_{j,p}\mu^{3/2}(s/\sqrt\mu)^j$. This proves (3). Equations (2)–(3) give

$$
                         \|(D(M-R))_x\|_p\le C_p s .             \tag{4}
$$

## 3. The temporal divergence and the polar factor

For each matrix component in (13) of [temporal spin](temporal-spin.md#5-the-spin-fluctuation-left-by-spatial-averaging) write $Y=d_V^{\ast} U_x/s$ and $Z=U_x/s$ in that component. We show $\|Y\|_{2k}\le C_k$. The field $Z_y$ and its first two derivatives on $V_y$ are bounded by $C s\thinspace g(x-y)$ and it has no derivatives on the other temporal links in this layer. In particular

$$
          \mathbb E Y^{2k}=(2k-1)\mathbb E
                            [Y^{2k-2}\langle Z,d_V Y\rangle].
$$

The second factor has bounded $L^k$ norm. Indeed writing $Y=\langle d S,Z\rangle-\operatorname{div}Z$, the terms from differentiating $Z$ and its Haar divergence have norm at most

$$
              C_k(s+s^2)\sum_y g(x-y)^2\le C'_k .
$$

Here each one-link score has $L^k$ norm $O_k(1/s)$ by (4) of the local calculation. In the action Hessian term (3) of temporal spin use the absolute remainder and the squared covariant gradient bound of §5 there. The latter is bounded by the deterministic Green row energy times a fixed constant plus $C\sum g(x-y)^2 r(W_{yz})^2$ summed over incidents. Its $L^k$ norm is bounded by $C_k(1+s^2/\mu)$. The chord remainder costs $C_k s/\mu$. This proves the assertion by Hölder. The same proof applies to every matrix component.

For $C$ in (13) of temporal spin the full term $G C R$ costs $O_p(s^2/\mu^2)$ in $L^p$ by the scalar majorant. The skew part relative to $R_x$ costs at most

$$
                     C_p(s^3/\mu^2+s^3/\mu^3)=O_p(s).
$$

For this order bound one can use the whole symmetric part in the argument of [temporal spin §6](temporal-spin.md#6-removing-the-symmetric-error). It has moments $O_p(s^2)$ and the skew part of $C$ itself costs $O_p(s^3)$. For clarity the walk displacement estimate (16) there holds in every fixed $L^{2k}$. In its martingale proof expand $|a+b|^{2k}$ at the preceding partial sum $a$ and the new difference $b$. The linear contribution averages to zero. The remaining terms have expectations bounded by $C_k\sum_{j=2}^{2k}\|a\|_ {2k}^{2k-j}s^j$. Induction bounds the $2k$-th moment through $n$ by $C'_ k n^k s^{2k}$. Subtract the forward and transported reverse sums as in that proof. Hölder now bounds the skew projection after a walk of length $n$ by $C_p s^3\sqrt n$ on the unaveraged symmetric input. Sum the geometric lengths and the Green factor $\mu^{-2}$ to obtain the displayed order.

Together with (4) this makes the full perturbation of $R_x$ in (5) of temporal spin $O_p(s^{2/3})$ and its skew projection $O_p(s)$ for every fixed moment. On a fixed small neighborhood use the polar Taylor formula with the quadratic remainder in $L^p$ bounded by $C_p s^{4/3}$. Off it use boundedness of the orthogonal estimates and Markov with a sufficiently high fixed moment. Thus $\|\widehat R_x-R_x\|_p\le C_p s$. Conditional Jensen and the triangle inequality give (1).

## 4. A common center on a connected patch

For every fixed $\eta>0$ and any predetermined nearest-neighbor connected patch of at most $s^{-P}$ sites, with probability different from one by a negligible amount there is a **single** $z\in Z(SU(3))$ such that

$$
                      \max_y r(V_y(zV'_y)^{-1})\le s^{1-\eta}
                                                                    \tag{5}
$$

on the entire patch. This follows site by site from (1), the smooth inverse of the adjoint embedding modulo the center on its compact image, and Markov with arbitrary fixed moments. Initially the center element may depend on the site. On every internal bond both original plaquette chords are at most $s|\log s|$ outside a negligible event by their common marginal. The identity

$$
           W'_{yz}=(A_{yz}g_z A_{yz}^{-1})W_{yz} g_y^{-1},
                         \qquad g_y=V'_y V_y^{-1}
$$

then forces the nearby centers to be identical on each such bond, by their fixed positive separation. Connectivity proves (5). For this last argument take $0<\eta<1$, which also implies the larger-tolerance cases.

This conclusion also holds with the reference sample $V'$ changed by any fixed-stencil rotations of size $O_p(s)$ in all finite moments, by the same union bound. The common center can be different in different temporal layers. It disappears for a test invariant under the global center of its layer. This statement concerns a prescribed polynomial patch and does not require the absence of a defect anywhere in a much larger torus.
