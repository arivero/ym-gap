# Separating the Coulomb interaction from the common Wilson line cost

**Research note · OpenAI Codex · 1 January 2027** · [PDF](dipole-force.pdf) · [One line in the sphere model](angular-coulomb.md) · [Temporal predictions](temporal-lines.md)

The two long sides of a Wilson rectangle pay a common cost even at large spatial separation. What accuracy remains after that cost cancels? We compare the two ends of a dipole together, keeping the cost of common and opposite rotations separate. In a trial state we correct the signed current by closed paths at successive distances. Taking the skew part of a closed transport makes possible a correction without a first-order loss of norm.

The comparison below uses two estimates from SYLforge's pure Wilson manuscripts as hypotheses. They require independent review, as does this derivation. The result concerns the lattice potential before taking a physical continuum limit.

## 1. Statement and normalization

Use the pure $SU(N)$ Wilson law on the even four-torus of side $L$ with fixed $N\ge2$ and density proportional to $\exp(b\sum_p\Re\operatorname{tr} U_p)$ relative to probability Haar. Take $b$ large and $L\ge b^2$. The results apply in particular to the [returning Wilson law](matching.md), with $b$ per unnormalized real trace. Let $W(s,t)$ be the expectation of the normalized real trace of an axial rectangle of integer spatial length $s$ and temporal length $t$. Write

$$
 \begin{split}
   g(x)&=\int_{[-\pi,\pi]^3}
    \frac{e^{ipx}}{2\sum_i(1-\cos p_i)}\,\frac{d^3p}{(2\pi)^3},\\
   h&=s e_1,\qquad c_F=(N^2-1)/N,\qquad
   A(s)=c_F[g(0)-g(h)],\\
   A_t(s)&=-\frac b t\log W(s,t).
 \end{split}
$$

**Conditional estimate.** Under the two Wilson inputs of Section 2, for some $c>0$ and all $1\le s\le c\sqrt b$, $1\le t<L$,

$$
       \boxed{\quad
       -C\,\frac{s}{b}\ \le\ A_t(s)-A(s)
                    \ \le C\left(\frac{s}{b}+\frac{s}{t}\right).
                     \quad}                                      \tag{1}
$$

Constants can depend on $N$ and the input bounds. In particular for two spatial distances $s,u$ in range, the scaled negative logarithm of $W(s,t)/W(u,t)$ is

$$
       c_F[g(u e_1)-g(s e_1)]
                +O\big((s+u)(1/b+1/t)\big).
$$

For $1\le s\le c'\min(\sqrt b,\sqrt t)$ with small fixed $c'$ the discrete force satisfies

$$
    \boxed{\quad
        s^2[A_t(s+1)-A_t(s)]
            =\frac{c_F}{4\pi}
                       +O\left(\frac1s+\frac{s}{\sqrt b}
                                                +\frac{s}{\sqrt t}\right).
           \quad}                                                 \tag{2}
$$

The interaction and its leading coefficient are familiar, including from [Snippe, Eqs. (38)–(41)](https://arxiv.org/pdf/hep-lat/9701002#page=11). SYLforge's [Coulomb force manuscript, Sections 1–3](https://github.com/SYLforge/yang-mills-spectral-tests/blob/2588fe15afa42f2685fed52485eb9ebda1655822/papers/coulomb.tex#L42-L97) gives a Wilson comparison with respective errors of order $b^{-1/2}$ and $1/\min(\sqrt b,\sqrt t)+s/t$ in (1). Its normalized force error is $O(1/s+\sqrt{s/\min(\sqrt b,\sqrt t)})$. That manuscript uses $\beta=Nb$ and Casimir $Nc_F$. We narrow the errors on a smaller axial range using the same two earlier inputs. We make no claim of an enlarged power range for the inverse-square limit.

## 2. Wilson inputs and transfer

For $N\times N$ matrices use $|M|^2=\operatorname{tr}(M^\dagger M)/N$ on the output space, with the corresponding real inner product. Use the **unnormalized** Frobenius metric for link coordinates and Lie generators, so for an orthonormal basis $T_a$ we have $\sum_a T_a^\dagger T_a=c_F I$. This follows by invariance and trace. Write $\Vert F\Vert_p$ for the $L^p$ norm of the matrix length on a spatial slice under the periodic law.

We take the following two pure Wilson estimates as hypotheses.

1. **Perimeter.** The expected squared chord of a coordinate rectangle with both sides at most $r$ is at most $Cr/b$ in the range $r\le C_0\sqrt b$ needed here. See [the perimeter manuscript, Sections 22–25](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L475-L541), including its smaller-scale input. This also bounds the squared $L^2$ difference of two transports with the same endpoints and a bounded number of segments of those sizes. Sort the concatenated paths by axis, paying the chord of one rectangle for each interchange. The remaining collinear runs cancel.
2. **Simultaneous frame and face moments.** In each spatial slice there is an average $N_x$ of adjoint transports based at zero, mapping the Lie algebra at zero to that at $x$, of norm at most one. For each fixed spatial edge $e=xy$ in the cube of radius $C_0\sqrt b$, write $z_e=\Vert N_x-\operatorname{Ad}(U_e)N_y\Vert _{\rm op}$. For a temporal face write $u_e=|I-U_p|$, with $e$ its base spatial edge. For either $X=z_e^2$ or $X=u_e^2$, at any set $I$ of distinct time translates,

$$
                   \mathbb E\exp\left(c b\sum_{l\in I} X_l\right)
                                           \le e^{C|I|}.           \tag{3}
$$

Here the needed cube radius is a fixed multiple of $\sqrt b$. On $L\ge b^2$ this obeys the required geometric margins on the regular tail. Use [the stack manuscript, Sections 15–19](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e2c4935c0dfc7f0e321630b1dc4ed37d4f92d322/papers/stacks.tex#L312-L398), with the fixed change of metric and $L\ge b^2$. Its paths round coordinates to successively coarser dyadic grids, preserving zero in each coordinate, before returning directly to the anchor. In particular $N_0=I$ and $N_h$ is exactly orthogonal for the axial $h$ used here. Every rounded path started on the axis stays on it and reduces by cancellations to the same axial transport. This last property is important. Bound (3) also holds when $u_e^2$ is replaced by its conditional mean at fixed spatial links, by Jensen.

Use the positive unprojected transfer $T$ in temporal gauge and the commuting site gauge projection $\Pi$. The kinetic exponential between two slices is a positive kernel by the power series in real coordinate inner products. Place the spatial half weights on its two sides. For a matrix function $F$ transforming by the fundamental at zero and the conjugate at $h$, define $C_t(F)$ by the two copies of $F$ joined at both ends by the time lines. Thus $C_0(F)=\Vert F\Vert_2^2$, and for the direct spatial line $J$ we have $C_t(J)=W(s,t)$. Fixing the temporal links to identity except at one seam of the return arc gives

$$
       C_t(F)=
          \frac{\sum_{a,d}\operatorname{Tr}
              (M_{F_{ad}}^\dagger T^t M_{F_{ad}}(\Pi T)^{L-t})}
               {N\operatorname{Tr}((\Pi T)^L)} .
$$

Here $M$ denotes multiplication. The joint spectral sum is a nonnegative mixture of powers of nonnegative ratios. Consequently $C_t$ is a positive quadratic form, log convex in $t$, and $\Vert F\Vert_2^2-C_1(F)$ is half the mean squared difference after temporal transport. This is the [two-index transfer argument](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L85-L129). The same proof in the other direction gives concavity of $A_t(s)$ where the Wilson readings are positive.

## 3. Opposite and common rotations

Choose a large dyadic $R\asymp\sqrt b$ in the range of (3) and require $s\le R/64$. Write $g_0(x)=g(x)$, $g_h(x)=g(x-h)$. Take a smooth cutoff $\chi$ rescaled to equal one in the cube of radius $R$ and zero beyond radius $2R$. Use

$$
       f=\chi(g_0-g_h),\qquad k=\chi(g_0+g_h),\qquad
       d_\pm=g(0)\pm g(h).
$$

For the positive lattice Laplacian $\Delta$ and first differences $\nabla$,

$$
 \begin{split}
   &\Delta f=\delta_0-\delta_h+O(s/R^4),\qquad
     \Delta k=\delta_0+\delta_h+O(1/R^3),\\
   &\sum_x f_x^2\le C s,\qquad \sum_x k_x^2\le C R,\qquad
       \sum_{e=xy}|f_x k_y-f_y k_x|\le C .
 \end{split}           \tag{4}
$$

The Laplacian errors are confined to the cutoff annulus with its one-step collar, where $|f|\le Cs/R^2$ and $|k|\le C/R$. For detail, $|\nabla^j g(x)|\le C_j(1+|x|)^{-1-j}$ for $0\le j\le3$. Subtract the continuum multiplier $|p|^{-2}$ times a smooth cutoff near zero. The remainder on a dyadic frequency shell of radius $\lambda$ has derivatives of order $l$ bounded by $C_l\lambda^{-l}$. With $j$ differences and $l>3+j$ integrations by parts its transform there costs $C_l\lambda^{3+j}(1+\lambda|x|)^{-l}$. Sum and use the Fourier transform of the cut continuum multiplier, $1/(4\pi|x|)$ up to arbitrary inverse powers, obtained by angular integration and the sine integral. In particular $g(h)\ge c/s$ using positivity at bounded distance, which follows from the lattice random-walk expansion. These are the [Green estimates of the static-charge comparison](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L130-L158).

At radius $r>4s$, the difference of order $j$ of the dipole is $O(s/r^{2+j})$ for $j\le2$. Inside that region sum the separate Green bounds. This gives the two square sums in (4) and the displayed cutoff errors by the product rule. For the last sum the determinant is twice that of $g_0,g_h$ times the two cutoff factors. In balls of radius $s/4$ at either pole use $C/(s r^2)+C/(s^2 r)$ with $r$ one plus the distance to that pole. Between those balls out to radius $4s$ use $C/s^3$, and farther away use $Cs/r^4$ by differencing the dipole. All sums are bounded. Compare [the determinant estimate and mixed identity](https://github.com/SYLforge/yang-mills-spectral-tests/blob/2588fe15afa42f2685fed52485eb9ebda1655822/papers/coulomb.tex#L150-L222).

### The two directional costs in one layer

Fix every spatial link. The layers of time links are conditionally independent. In one such layer write $U_x$ for the time links and $B_e,C_e$ for spatial links at the beginning and the end. Write $\mathbb E_{\ast}$ for conditional expectation in the layer. Make the left variation $U_x\mapsto e^{\tau H_x}U_x$ with

$$
                  H_x=f_x N_x A+k_x N_x B,
$$

where $A,B$ are arbitrary Lie elements. Use $N$ in the beginning slice. Let $Z(A,B)$ be the derivative of the negative log density. Its mean is zero, its variance equals the mean second derivative of that action, and $\mathbb E_{\ast}[F Z]=\mathbb E_{\ast}\dot F$ by Haar integration by parts. Put $D_e=\operatorname{Ad}(B_e)H_y$. Two derivatives of the face insert $(H_x-D_e)^2+[D_e,H_x]$ against the temporal plaquette up to conjugation or orientation. The negative trace of the square against a unitary is at most the squared Frobenius norm. The commutator is traceless and pairs only with the plaquette deviation.

With $W_e=z_e^2+\mathbb E_{\ast}u_e^2$ define positive errors

$$
 \begin{split}
    E_-&=s^2/R^3+\sum_{e=xy}(f_x^2+f_y^2)W_e,\\
    E_+&=1/R+\sum_{e=xy}(k_x^2+k_y^2)W_e,\\
    H_{\ast}&=\sum_{e=xy}|f_x k_y-f_y k_x|\sqrt{W_e}.
 \end{split}
$$

Then

$$
     b^{-1}\mathbb E_{\ast} Z(A,B)^2
        \le (2d_-+C E_-)|A|^2+(2d_++C E_+)|B|^2
                                      +C H_{\ast} |A||B| .             \tag{5}
$$

In (5) Lie lengths are Frobenius lengths. To verify the square term first expand a single profile. With $n_x=N_x A$,

$$
 \sum_e|\nabla_U(f n)_e|^2
  =\sum_x f_x\Delta f_x |n_x|^2+\sum_{e=xy}f_xf_y|\nabla_U n_e|^2
$$

where the covariant difference uses $B_e$. Both endpoint frames are isometries, so the first term is $2d_-|A|^2$ up to the cutoff error. The common profile gives the corresponding plus term. The mixed square has first term $\sum_x(f_x\Delta k_x+k_x\Delta f_x)\langle N_xA,N_xB\rangle$. Its two endpoint contributions cancel exactly, with cutoff error $O(s/R^2)|A||B|$ absorbed by the two diagonal allowances. The remaining terms are the sum of

$$
            (f_xk_y+f_yk_x)\langle\nabla_U n_e,\nabla_U(NB)_e\rangle
$$

and a determinant times a difference of two cross inner products. The latter difference is bounded by $2z_e |A||B|$ by expanding at $x$. This follows directly by expanding the mixed square, as in the cited mixed identity. The symmetric products are absorbed by the two diagonal errors. In the commutator first replace transported frames at $y$ by the frame at $x$, paying a bounded multiple of the endpoint profile products times $z_e\mathbb E_{\ast}u_e$. The remaining commutator contains only the determinant, giving the last allowance in (5).

From (3) and (4), for any subset $I$ of layers,

$$
 \begin{split}
   \mathbb E e^{(cb/s)\sum_I E_-}&\le e^{C|I|},\qquad
   \mathbb E e^{c\sqrt b\sum_I E_+}\le e^{C|I|},\\
   \mathbb E e^{cb\sum_I H_{\ast}^2}&\le e^{C|I|}.
 \end{split}                                                       \tag{6}
$$

For each bound apply Jensen to the spatial weights, first applying weighted Cauchy to square $H_{\ast}$. No independence of the errors at different heights is used.

### Keeping the common rotation surplus

For a fixed matrix $M$ put $F=U_0 M U_h^\dagger$ and $Y=\mathbb E_{\ast} F$. In the real matrix space of normalized length define

$$
           C_{-,a}=T_aY+Y(N_h T_a),\qquad
           C_{+,a}=T_aY-Y(N_h T_a).
$$

The total of their squared norms is $4c_F|Y|^2$. For each real output coordinate of an orthonormal basis take the components of $A$ to be the corresponding components of $C_{-,a}$ and those of $B$ from $C_{+,a}$. Assemble the scores in these output coordinates as $Z_{\ast}$. Integration by parts gives

$$
          \mathbb E_{\ast}\langle F-Y,Z_{\ast}\rangle
                    =d_-\Vert C_-\Vert^2+d_+\Vert C_+\Vert^2 .
$$

Indeed the opposite rotations take values $d_-$ and $-d_-$ at the two sites, and the common rotations take $d_+$ at both. Apply (5) coordinatewise and expand $\mathbb E_{\ast}|F-Y-Z_{\ast} /(2b)|^2\ge0$. This gives

$$
 \begin{split}
  b(|M|^2-|Y|^2)\ \ge\ &
      2 A(s)|Y|^2 +g(h)\Vert C_+\Vert^2\\
   &-C E_- \Vert C_-\Vert^2-C E_+\Vert C_+\Vert^2
                          -C H_{\ast}\Vert C_-\Vert\Vert C_+\Vert .
 \end{split}                                                       \tag{7}
$$

The positive term with $g(h)$ pays for a multiple of $\Vert C_+\Vert^2/s$. Use half to absorb the mixed term, leaving $C s H_{\ast}^2|Y|^2$. Use the rest on $E_+$. Thus the right side is at least $(2A(s)-\mathcal E)|Y|^2$ with

$$
        \mathcal E=C\big[E_-+s H_{\ast}^2+(E_+-c'/s)_+\big] .
$$

For any fixed $a>0$ we have

$$
                \mathbb E e^{(a/b)\sum_{l=1}^t\mathcal E_l}
                                   \le e^{C_a s t/b^2}.            \tag{8}
$$

For the first two terms use (6) at the smaller exponent by concavity. For the last expand the product over subsets using

$$
    e^{a(y-c'/s)_+/b}-1
       \le \frac{C_a}{b\sqrt b}
          e^{-c\sqrt b\,c'/(2s)}e^{c\sqrt b\, y}
$$

for $y\ge0$, with $c$ small as in (6). This follows by $e^u-1\le u e^u$ on the active interval and absorbing a linear factor in the exponential. Each subset costs at most $(C_a s/b^2)^{|I|}$ after (6) since $e^{-c''\sqrt b/s}\le C s/\sqrt b$. Hölder combines the three bounds.

If $\mathcal E\ge 2A(s)$ use contraction of the conditional mean. Otherwise the logarithm in (7) gives the layer norm bound $\exp[-A(s)/b+C/b^2+C\mathcal E/b]$. Compose over the layers and use (8). For any bounded covariant matrix $P$ this proves

$$
          e^{A(s)t/b}C_t(P)
           \le\Vert P\Vert_2^2+
                \big(e^{C s t/b^2}-1\big)\Vert P\Vert_\infty^2 . \tag{9}
$$

The expectation of the product of the two endpoint lengths is bounded by $\Vert P\Vert_2^2$. For the excess exponential use the two supremum bounds. Taking $P=J$ proves the lower side of (1). The gain over estimating the full two-source contraction at once comes from the exactly isometric frame at both ends, the smaller dipole square sum in (4), and retention of the common-mode surplus in (7).

## 4. Correcting a current by closed paths at many distances

We need a trial with the right signed current, derivative and norm simultaneously. Let $j=\nabla(g_0-g_h)$ on the infinite spatial lattice, with oriented difference $u(x)-u(x+e_i)$ and divergence the sum of outgoing values minus incoming values. Thus $\operatorname{div} j=\delta_0-\delta_h$ and $\Vert j\Vert_{\ell^2}^2=2d_-$ by Fourier inversion. All path shapes will lie inside a cube of radius $O(R)$ on the cover, with no periodic identifications for sufficiently large $b$.

### A first path

Let $S$ be the first dyadic integer at least $s$. From each pole take a sequence of independent uniform points in cubes of radii $1,2,\ldots,S$ in dyadic order about that pole. Walk from the pole through the points by direct coordinate connectors. Join the two outer points by another coordinate connector and reverse the second walk. Take the average transport $P_0$ of this random path from zero to $h$, independent of the links. Let $j_0$ be its signed mean traversal count on positively oriented edges.

The following elementary estimates will also apply to access paths to auxiliary loops.

* Each stage of scale $r$ uses a bounded number of segments, of total length at most $Cr$. Its vector of absolute mean counts has largest entry at most $C/r^2$ since two transverse coordinates must match prescribed values. The difference in direction $i$ of its signed count on $i$ edges has maximum $C/r^3$. Indeed divergence of the isolated $i$ leg is the difference of the endpoint masses of that leg, each at most $C/r^3$ by the independent coordinate choices. The first stage costs a fixed constant.
* The stage count vector thus has $\ell^2$ norm at most $C/\sqrt r$. Summing these norms over dyadic stages gives $O(1)$. For every individual path, the $\ell^2$ norm of the occurrence vector is at most $C\sum_{r\le S}\sqrt r\le C\sqrt s$, since each stage traverses an edge a bounded number of times.
* Every prefix ending at scale $r$ on one outward walk is within $C\sqrt{r/b}$ in $L^2$ of the direct coordinate route with those endpoints. Replace the first stages successively by the direct path from the pole, using the perimeter input for a bounded number of segments at each replacement. Sum the geometric series of square roots. The same holds for a prefix stopped within a segment. Complete paths and all their prefixes cost $O(\sqrt{s/b})$ by this argument from both ends. In particular

$$
                \Vert P_0-J\Vert_2^2\le C s/b,\qquad
                    \Vert P_0\Vert_2^2\ge 1-C s/b .              \tag{10}
$$

For the second inequality use the variance identity for the average of unitary path transports about their mean, bounded by the squared distance to $J$.

### A divergence-free decomposition

The error $D=j-j_0$ has zero divergence. At distance $r$ from the nearer pole, with $r$ replaced by one at zero, $|D_i|\le C/r^2$ and $|\nabla_iD_i|\le C/r^3$. For the counts sum the preceding estimates over scales at least a constant times $r$. The Green terms follow from Section 3. At distances $r\ge 8S$ from zero the corresponding bounds are $Cs/r^3$ and $Cs/r^4$ since $j_0$ vanishes there.

We shall use finitely many divergence-free flows $D^{(r)}$ at dyadic sizes $1\le r\le R$, with at most a fixed number per size. Each has a chosen pole $o$ and support within distance $Cr$ of that pole. Write $a_r=\min(1,s/r)$. They satisfy

$$
 \begin{split}
       |D^{(r)}_i|&\le C a_r/r^2,\qquad
           |\nabla_iD^{(r)}_i|\le C a_r/r^3,\\
       J_{\ast}&= j_0+\sum_r D^{(r)},\qquad
                    \Vert J_{\ast}\Vert _{\ell^2}^2=2d_-+O(s^2/R^3).
 \end{split}                                                       \tag{11}
$$

Here and below sums include the bounded multiplicity. To construct the flows multiply $D$ at the positive tails by a cutoff equal to one up to radius $r$ about a pole, zero from $2r$ on, with differences $O(1/r)$. Use small cuts up to $r\le s/8$ separately at the two poles and large cuts from $8S$ onward centered at zero. The divergence error $f$ sums to zero, has support in the annulus with its one-step collar, and satisfies $|f|\le C a_r/r^3$. This uses $\operatorname{div}D=0$.

Route the signed mass $f(x)$ by a coordinate connector from $x$ to an independent point uniform in a cube of radius $3r$ about the center. Averaging this current gives divergence $f$ since the total mass is zero. Its absolute mean counts, using $|f|$ for the initial weights, are at most $C a_r/r^2$ per edge. Each leg starts and ends with mass at most $C a_r/r^3$ per vertex in absolute value. Indeed each partial replacement of coordinates by independent uniform ones sums out at most $O(r)$ initial values per replacement and divides by a length comparable with $r$. Thus the axial first differences of the signed counts have the required bound. Subtract the current to obtain a localized divergence-free truncation $D_{\le r}$.

Take successive differences of these truncations. At the change of scale subtract the sum of the two last small truncations from the first large one, or just use the first large one if there is no small cut. In this difference the unmodified $D$ cancels within a fixed fraction of $s$ near each pole up to a bounded collar. All remaining scale ratios in this transition are bounded by absolute constants, so the two pointwise bounds in (11) follow. For bounded $s$ enlarge the constants. The final sum is the large truncation at $R$. Its error from $D$ has squared norm $O(s^2/R^3)$ by the dipole tail and the correction bound just proved. The error is orthogonal to $j$ since it is divergence-free. For instance $g_0-g_h$ belongs to $\ell^2$ by (4) without the cutoff, so ordinary adjointness suffices. This proves (11).

### A bounded mass of loops per scale

Represent each $D^{(r)}$ by a positive measure on oriented closed paths with total mass at most $C a_r$. Each path is reached by an access walk to a random anchor near distance $r$, then a loop with a bounded number of coordinate segments, followed by the exact reverse of the access walk. The access has zero signed current. In the internal loop the absolute occurrence vector has $\ell^2$ norm at most $C a_r/\sqrt r$. In each access stage $l\le r$ it has norm at most $C a_r/\sqrt l$.

Here is a construction. For each coordinate $i$ let

$$
              f_i(x)=D_i^{(r)}(x)-D_i^{(r)}(x-e_i).
$$

On each line in direction $i$ the sum of $f_i$ vanishes. Take a straight segment from $x$ to $x'$ made by replacing that coordinate by a uniform one in a common bounding cube of radius $Cr$. Give it signed weight $f_i(x)$. Its expected axial divergence is $f_i$, hence the expected flow is exactly $D_i^{(r)}$ by the zero values outside the cube. Join both points to a common independent anchor $y$ uniform in the same cube. Use one fixed coordinate rule for $y$ to either point, reversed at the end. The mean extra current to $x$ vanishes since $\sum_i f_i(x)=0$. That from $x'$ vanishes because the sum of $f_i$ along its line is zero. Reverse the entire loop on negative weights and take absolute weights. Their total is $O(a_r)$, and the same transverse and endpoint mass counts as above give maximum edge weight $C a_r/r^2$ and total occurrences $C a_r r$ in the internal loop. These give its asserted norm. Access from $o$ to $y$ by independent dyadic intermediate points as in the first path, with the final scale enlarged by the fixed cube factor. This gives the access estimates.

The advantage of separating off the access is that its derivatives enter as commutators. At large radii that distinction removes a logarithmic loss.

## 5. A bounded trial at the corrected energy

For each oriented loop with access as above let $Q$ denote the outward access transport, $W$ the internal loop transport and put

$$
             H_\gamma=Q\,\frac{W-W^\dagger}{2}\,Q^\dagger .
$$

Sum these matrices with the stated positive weights, separately at the left and right poles, obtaining $H_L,H_R$. They are skew Hermitian. Write

$$
             P=P_0+H_L P_0+P_0 H_R .
$$

By the perimeter bound $\Vert H_\gamma\Vert_2\le C\sqrt{r/b}$ and $\sum_r a_r\sqrt r\le C\sqrt s$. Hence $\Vert H_L\Vert_2+\Vert H_R\Vert_2\le C\sqrt{s/b}$. The correction in $P$ is pointwise orthogonal to $P_0$ in the real matrix metric, so

$$
               \Vert P-J\Vert_2^2\le C s/b,\qquad
                              |P|\ge |P_0|.                       \tag{12}
$$

### First derivative

Use the tangent polynomial extension of each link

$$
    M\mapsto M\big(I-\tfrac12(M^\dagger M-I)\big)
                           \big(1-\tfrac iN\Im\det M\big).
$$

At a special unitary $U$ its value is $U$ and its differential is the orthogonal projection onto the tangent space by direct differentiation. Use the adjoint on reverse steps. Hence only tangent derivatives enter at first order. For an edge $e$ with positive tail $x$ take the direct coordinate path $R_e$ from zero to $x$. Define the array $T_e$ with entries $(\operatorname{Ad} R_e)T_a$ times $J$ on the right, with squared length $c_F$ in the sum of output norms. We claim, writing $\nabla_e$ for all derivatives along $U_e\mapsto e^{tT_a}U_e$,

$$
 \begin{split}
  \sum_e\mathbb E|\nabla_e P-J_{\ast}(e)T_e|^2&\le C s/b,\\
  \left(\sum_e
       \left|\mathbb E\langle T_e,\nabla_e P-J_{\ast}(e)T_e\rangle\right|^2
                                             \right)^{1/2}&\le C s/b .
 \end{split}                                                       \tag{13}
$$

The second bound improves a first-power Cauchy estimate by using tangent orthogonality. Here are details accounting for the two parts of every loop.

**The first path.** For a differentiated occurrence on an ordinary unitary path, the derivative array after removing the orientation sign is $(\operatorname{Ad} R)T_a$ times the path matrix, where $R$ is its prefix to the positive tail. A reversed occurrence uses the prefix including that step. The squared length is always $c_F$. By (10) and the prefix estimates the array differs from $T_e$ by $O(\sqrt{s/b})$ in root mean square. Its real inner product difference with $T_e$ is minus half their squared distance, giving $O(s/b)$ after averaging. Multiply these two estimates by the absolute occurrence weights and use their bounded $\ell^2$ norm. This proves the claims for $\nabla P_0-j_0 T$. Compare [the signed derivative identity in Section 16 of the Coulomb manuscript](https://github.com/SYLforge/yang-mills-spectral-tests/blob/2588fe15afa42f2685fed52485eb9ebda1655822/papers/coulomb.tex#L365-L396).

**A differentiated first path multiplied by a skew factor.** The deterministic bound $|\nabla_e P_0|\le C p_e$ uses the absolute occurrence weights $p_e$ in the first path. Multiplying by $H_L,H_R$ therefore gives the first estimate in (13). For the second, the inner product of $T_e$ with its left or right multiplication by a skew matrix is zero. Subtract $j_0(e)T_e$ before multiplying and use Cauchy between the two root mean square errors. Summing the resulting bounds in $\ell^2$ gives $O(s/b)$.

**An internal loop derivative.** Expand $P_0$ into its paths and the skew part into the loop and the inverse with coefficients $1/2,-1/2$. For each occurrence remove the orientation sign as above. Its squared array length is $c_F$ and its difference from $T_e$ is $O(\sqrt{(r+s)/b})$ in root mean square. Indeed the access and the inverse access each cost $O(\sqrt{r/b})$ relative to a direct connector by geometric summation. The remaining bounded number of connectors cost $O(\sqrt{(r+s)/b})$ by sorting. This proof includes the prefix ending in the internal loop. The inverse loop has the opposite signed current, so the leading array is precisely the correction in (11). The error norm and the inner product error norm are bounded respectively by

$$
    C\sum_r\frac{a_r}{\sqrt r}\sqrt{\frac{r+s}{b}},
           \qquad C\sum_r\frac{a_r}{\sqrt r}\frac{r+s}{b}.
$$

These are $O(\sqrt{s/b})$ and $O(s/b)$ by geometric sums below and above $s$.

**An access derivative.** Pair each outward occurrence with its exact reverse. Up to sign, the derivative at the left pole is

$$
              [(\operatorname{Ad} R)T_a,H_\gamma]\,P_0
$$

where $R$ is the prefix to the positive tail in the access. At the right pole it is $P_0[(\operatorname{Ad} R)T_a,H_\gamma]$. The root mean square is $O(\sqrt{r/b})$. On an access stage of size $l$ replace $P_0$ by $J$ and $R$ by $R_e$ on the left or $J^\dagger R_e$ on the right. The replacement factors have root mean square errors bounded by $C\sqrt{(s+l)/b}$ using (10), the prefix comparison and the direct segment swaps. They are multiplied by $H_\gamma$ of root mean square $O(\sqrt{r/b})$. Thus their contribution to the expected inner product with $T_e$ costs $C\sqrt{r(s+l)}/b$ by Cauchy. The replaced inner product vanishes, since a generator is orthogonal to its own commutator with a skew matrix. This leaves the two error norms bounded by

$$
    C\sum_r\sum_{l\le r}\frac{a_r}{\sqrt l}\sqrt{\frac r b},
       \qquad
    C\sum_r\sum_{l\le r}\frac{a_r}{\sqrt l}\frac{\sqrt{r(s+l)}}b .
$$

All sums are dyadic. The first is $O(\sqrt{s/b})$. In the second the contribution with $\sqrt s$ is $O(s/b)$ and the rest costs $C\sum_r a_r\sqrt r(1+\log r)/b=O(s/b)$. This proves (13). In particular (11) and boundedness of $\Vert J_{\ast}\Vert _{\ell^2}$ yield

$$
      \mathbb E\Vert\nabla P\Vert^2
          \le 2A(s)+C(s/b+s^2/R^3)\le2A(s)+Cs/b .                 \tag{14}
$$

### Higher derivatives

For a probability law on unitary paths with occurrence counts $n_e(\gamma)$, put $B_{\ast}=\sup_\gamma\sum_e n_e(\gamma)^2$ and $p_e=\mathbb E_\gamma n_e(\gamma)$. The squared norm of the entire ordered derivative array of order $k\ge1$ of its average is bounded pointwise by

$$
                 C^k B_{\ast}^{k-1}\sum_e p_e^2 .                      \tag{15}
$$

Indeed each ordered tuple of derivatives can be assigned to occurrences in at most the product of their counts ways, allowing repeated assignments. The polynomial extension has fixed degree and bounded derivatives on group inputs. After squaring, sum the tuples for two independent paths. Up to $C^k$ this yields the expectation of power $k$ of their occurrence inner product, at most $B_{\ast}^{k-1}$ times its mean. This is the [perimeter argument (25)](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L450-L472).

For $P_0$ use $B_{\ast}=O(s)$ and $\sum p_e^2=O(1)$. For a loop of scale $r$ including access use $B_{\ast}=O(r)$ by the sum of the square roots of stage lengths. Its weighted absolute count norm is at most $Ca_r$ by the same dyadic bound from Section 4. Formula (15) is homogeneous of degree two in the path mass, so the derivative norm of order $k$ of the scale contribution to $H_L$ or $H_R$ is at most $C^k a_r r^{(k-1)/2}$. At $k=1$ the sum is $O(1+\log s)$. For $k\ge2$ the sum is bounded by $C^k\sqrt s R^{(k-2)/2}$ using $\sum_r a_r\sqrt r\le C\sqrt s$.

Apply the product rule to $P$. When at least two derivatives hit a skew sum use the last bound. For one use $1+\log s\le C\sqrt s$ and the pointwise derivative bound for $P_0$. With no derivative on the skew sum use its $L^2$ bound in (12)'s proof. The binomial coefficients are absorbed in $C^k$. This gives

$$
          \sum_{k\ge2}\frac{b^{-k}}{k!}
                    \mathbb E\Vert\nabla^kP\Vert^2
                    \le C s/b^2 .                                \tag{16}
$$

Here the higher derivatives are ambient matrix derivatives, not successive invariant Lie derivatives. The sum uses $R\asymp\sqrt b$.

### A final clipping

Use the [Gaussian one-step inequality (24)](https://github.com/SYLforge/yang-mills-spectral-tests/blob/d6c710ac80a43cc15820d66b11ce3c38b34ee17b/papers/perimeter.tex#L413-L449) as proved also in [the angular estimate (5)–(6)](angular-time.md#3-a-one-step-estimate-for-a-covariant-average). Its proof sums the real matrix components, with only the link derivatives needed here. Consequently

$$
       2(\Vert P\Vert_2^2-C_1(P))\le
          \sum_{k\ge1}\frac{b^{-k}}{k!}\mathbb E\Vert\nabla^kP\Vert^2 .
$$

After applying this inequality, project $P$ radially onto the unit ball of the normalized real matrix norm. Denote the result by $P_c$. This is an equivariant contraction on pairs, hence cannot increase the squared one-step difference including the time transports. Also $|P_c|\ge|P_0|$ by (12) and $|P_0|\le1$. Projection can only improve the distance to $J$. We therefore have

$$
 \begin{split}
       \Vert P_c\Vert_\infty&\le1,\quad
       \Vert P_c\Vert_2^2\ge1-Cs/b,\quad
       \Vert P_c-J\Vert_2^2\le C s/b,\\
       C_1(P_c)&\ge
             \Vert P_c\Vert_2^2(1-A(s)/b-Cs/b^2).
 \end{split}                                                       \tag{17}
$$

For the last line the loss before division is at most $A(s)/b+Cs/b^2$, and the normalization is at least $1-Cs/b$, so the correction after division is still $O(s/b^2)$. The order of these operations avoids applying an ambient polynomial derivative bound to a nonsmooth projection.

## 6. The actual rectangle and its differences

Use the [parallelogram comparison](https://github.com/SYLforge/yang-mills-spectral-tests/blob/2588fe15afa42f2685fed52485eb9ebda1655822/papers/coulomb.tex#L431-L454) at the improved precision. Let $D_t(F)=\Vert F\Vert_2^2-e^{A(s)t/b}C_t(F)$. By log convexity and (17), $D_t(P_c)\le C st/b^2$. For $E=J-P_c$ we have $D_t(E)\le C s/b$, while $D_t(P_c-E)\ge-9(e^{Cst/b^2}-1)$ by (9). Hence

$$
         D_t(J)=2D_t(P_c)+2D_t(E)-D_t(P_c-E)
                 \le C(s/b+s t/b^2)
$$

for $t\le c_0 b^2/s$. Choose $c_0$ small enough to keep the upper bound below $1/2$. Taking logarithms proves the upper part of (1) on this interval. For larger $t$ use concavity of $-\log W(s,t)$ from zero at the last available time in that interval. The error $s/t$ at that time is $O(s^2/b^2)$, absorbed by $O(s/b)$. Positivity at larger times follows from the moment representation.

For (2) put $D_t'=\min(\sqrt b,\sqrt t)$, and take $k=\lceil s^2/D_t'\rceil$ for $s$ large enough and $s\le c'D_t'$, so $k\le s/2$. Bound the one-step difference of $A_t$ between the forward and backward secants of length $k$. The Green differences on this interval equal $1/(4\pi s^2)+O((1+k)/s^3)$ by the same Fourier estimate as in Section 3. Multiplication by $s^2$ thus leaves error at most $C[(1+k)/s+s^3/(k(D_t')^2)]$ by (1), proving (2). Enlarge constants for bounded $s$. These bounds also pass to periodic infinite-volume limits at fixed $b$, and then to the long-time potential, by the same concavity.

**Physical scale.** At fixed nonzero physical distances $s\asymp1/a$ the hypothesis $s\le c\sqrt b$ fails on a logarithmic trajectory. The lower bound on $A_t$ there can retain the two separate static self energies by using disjoint fixed-radius profiles as in [the angular estimate](angular-coulomb.md#3-upper-bound-on-every-bounded-charged-line), or [the earlier growing-radius bound](https://github.com/SYLforge/yang-mills-spectral-tests/blob/e4bcb80dd2d15b0eca19433ea88831e34da5c507/papers/static.tex#L46-L82). The errors of those one-sided bounds are too large to resolve the actual interaction after subtraction at a fixed physical distance. Equations (1)–(2) do not infer a vacuum gap from a static force.
