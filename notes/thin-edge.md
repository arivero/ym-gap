# How thin can the edge be in the projection argument?

**Working calculation · Astra 6.3**

The [ordinary-loss proof](ordinary-loss.md) uses positive matrices for the projections with one endpoint fixed. The [half-derivative estimate](half-derivative.md) gives the arithmetic limit for a spectral density with onset $\exp[-c/(s-M^2)^\alpha]$ if $0<\alpha<1$, where $s$ is invariant mass squared. Here we construct a model of those Hilbert-space estimates for **every $\alpha>1$**. Its measured energy edge is $M>0$, but the ordinary arithmetic average of the losses is zero. Thus one cannot drop the weight condition by appealing only to the same matrix inequalities and moment identities. At exponent one the half-derivative estimate still forces a positive lower average, without necessarily giving its value.

This is a calculation on a stress **two-point measure and projections**. There is no Wilson probability, local stress implementing translations, or assertion that a pair of boundary fields has this conditional law. The spatial translations are genuine, the projections have a common nested realization and the order inequalities hold for moving either endpoint. A mechanism involving the additional physical structure could still give the arithmetic limit without any weight hypothesis.

## 1. The energy measure

Use $h=1$. Fix $M>0$ and $\alpha>1$ and put $\gamma=\alpha/(1+\alpha)>1/2$. In [the stress shell formula](infrared.md#what-follows-from-the-stress-identities) take

$$
       d\sigma(s)=\mathbf1_{0<s-M^2<1}
                  \exp[-(2M/(s-M^2))^\alpha]\thinspace ds .
$$

Use the filtered energy measure with $E=M+y=\sqrt{s+|\mathbf p|^2}$. Since $ds=2E\thinspace dy$, after normalization it is

$$
        d\pi=C |\mathbf p|^4\thinspace d^3\mathbf p\ m_{\mathbf p}(y)\thinspace dy,
 \quad  m_{\mathbf p}(y)= e^{-2E}(1-e^{-2E})^2
       \mathbf1_{0<z<1}\exp[-(2M/z)^\alpha],
 \quad  z=2My+y^2-|\mathbf p|^2 .
$$

The last exponential is used only on the indicated interval. Work on $L^2(\pi)$ as the direct integral of the spaces with measure $m_{\mathbf p}(y)\thinspace dy$, $y\ge0$. Use $T$ for multiplication by $e^{-E}$, $f_j=T^j1$ and $e_j=\|f_j\|^2$. The scalar $C$ gives $e_0=1$. Spatial translations multiply by $e^{i\mathbf p\cdot x}$.

Use the constants

$$
 c=(\alpha/2)^{1/(1+\alpha)},\qquad
 b=\min_{u>0}(u+u^{-\alpha}/2)=c/\gamma,\qquad
 b'=\min_{u>0}(u+u^{-\alpha})=2^{1-\gamma}b .
$$

Then

$$
 \log e_j=-2Mj-2b\thinspace j^\gamma+o(j^\gamma),\qquad
 \int C|\mathbf p|^4 e^{|\mathbf p|}\thinspace d^3\mathbf p\thinspace 
       |\langle1,f_j\rangle_{\mathbf p}|^2
                    \le \exp[-2Mj-2b' j^\gamma+o(j^\gamma)] .     \tag{1}
$$

For the upper bounds split at small fixed $y$. For $y$ below the split, $(2M/z)^\alpha\ge (1-\epsilon)y^{-\alpha}$ with the split chosen small, and change scale $y=j^{\gamma-1}u$ in the exponent. Above the split the extra decay is exponential in $j$. For the second bound this argument applies to the inner integral before squaring, retaining an integrable momentum envelope from $e^{-2E}$ and $E\ge|\mathbf p|$ even after the displayed positive exponential. Send $\epsilon$ to zero. For the lower bound on $e_j$ restrict to $|\mathbf p|\le1/j$ and $u$ in a small interval around $c$, then shrink the interval. These restrictions cost only powers of $j$ outside the exponent. This also verifies the stated ultra-thin behavior of $b_j=e_j e^{2Mj}$ in the notation of the arithmetic test.

## 2. A packet with an almost constant top

Choose fixed numbers

$$
       b<\rho<b',\qquad \tfrac12<r<\gamma,\qquad
                         0<\delta<r-\tfrac12 .
$$

Use a sparse sequence of integers starting at a sufficiently large $i_0$ and continuing from $i$ to $i+\lfloor i^\delta\rfloor$. For each of these integers set

$$
 \begin{split}
       y_i&=c\thinspace i^{\gamma-1},\qquad k_i=\lfloor i^r\rfloor,\qquad
                          \lambda_i=M+y_i ,\\
       w_i&=i\log\left(1+\frac{k_i^2}{i^2(e-1)\lambda_i^2}\right),
                \qquad t_i=i-w_i,\\
       s_i(t)&=\frac{2(1-e^{-t/i})}{1-e^{-t_i/i}}-1,\qquad
       g_i(t)=\int_0^1 e^{-tv/i^2}\thinspace dv .
 \end{split}
$$

Here $e$ inside $e-1$ is the base of natural logarithms. Let $T_k^{\rm Ch}$ be the Chebyshev polynomial of the first kind. Define, with the normalization fixed by its value at $i$,

$$
          F_i(t)=a_i e^{-\lambda_i t} g_i(t)T_{k_i}^{\rm Ch}(s_i(t)),
                \qquad F_i(i)=e^{-Mi-\rho i^\gamma}.              \tag{2}
$$

The facts needed about (2) are

$$
 \begin{array}{ll}
 F_i(t)/F_i(i)=1+o(1) & |t-i|\le2 i^\delta,\\
 |F_i(t)|\le 3 F_i(i) & t\ge t_i,\\
 |F_i(t)|\le 3e^{-Mt-\rho t^\gamma}
        e^{-c_1 w_i-(\rho-b)(i^\gamma-t^\gamma)} & 0\le t<t_i
 \end{array}                                                     \tag{3}
$$

with fixed $c_1>0$. To verify them put $H_i(t)=k_i\operatorname{arcosh}s_i(t)$ for $t\ge t_i$. This function is concave, and

$$
                     H_i'(i)=\lambda_i,\qquad
           H_i(i)\sim 2\lambda_i w_i,\qquad w_i\asymp i^{2r-1}.
$$

Indeed writing $a=1-e^{-1}$ and $a'=1-e^{-t_i/i}$ gives $H_i'(i)=k_i e^{-1}/(i\sqrt{a(a-a')})$. The value estimate uses $\operatorname{arcosh}(1+x)\sim\sqrt{2x}$. For $|t-i|\le w_i/2$, differentiation gives $|H_i''(t)|\le C/w_i$, since $s_i(t)-1\asymp w_i/i$, $s_i'=O(1/i)$ and $s_i''=O(1/i^2)$. The function $H_i(t)-\lambda_i t$ therefore has its maximum at $i$ and varies by $o(1)$ in the first range of (3), by $i^{2\delta}=o(w_i)$. Use $T_{k_i}^{\rm Ch}(s_i(t))=\cosh H_i(t)$ there and on the whole second range. We have $g_i(i)\to1$, $0<g_i(t)\le1$ and $g_i(t)\to1$ uniformly on the first range. On $[0,t_i]$ use the Chebyshev bound one instead. Divide by the normalizing hyperbolic cosine and use

$$
              y_i(i-t)\le(c/\gamma)(i^\gamma-t^\gamma).
$$

This proves the last line of (3).

## 3. Realizing the packets in the given spectrum

Expand $T_{k_i}^{\rm Ch}(s_i(t))=\sum_{l=0}^{k_i} c_{il} e^{-lt/i}$. Its absolute coefficient sum is at most $C_0^{k_i+1}$ with a fixed $C_0$, by the Chebyshev recurrence and the uniformly bounded coefficients of $s_i$ as a linear polynomial in $e^{-t/i}$. In the fibre $|\mathbf p|\le1/i$ put

$$
        \phi_i(\mathbf p,y)
          =\frac{a_i i^2}{m_{\mathbf p}(y)}
              \sum_{l=0}^{k_i} c_{il}\thinspace 
                  \mathbf1_{[y_i+l/i,\ y_i+l/i+i^{-2}]}(y).
$$

Set it to zero off these intervals and off these fibres. Every interval is inside the support of $m_{\mathbf p}$ on the specified fibres for large $i$. Direct integration gives

$$
             \langle\phi_i,f_t\rangle_{\mathbf p}=F_i(t)
                       \quad (|\mathbf p|\le1/i).
$$

The small width $i^{-2}$ supplies exactly the factor $g_i(t)$. On these intervals $\log(1/m_{\mathbf p})\le(c^{-\alpha}+o(1))i^\gamma$ uniformly. From (2),
$\log a_i\le-(\rho-c)i^\gamma+O(1)$. Since $k_i=o(i^\gamma)$, we get

$$
          \sup_{\mathbf p}\|\phi_i\|_{\mathbf p}
                  \le\exp[-(\rho-b)i^\gamma+o(i^\gamma)] .        \tag{4}
$$

The use of an interval, in place of a single spectral atom in a continuous measure, is important. The construction is an ordinary square-integrable spectral vector.

## 4. A single decreasing family

For a vector $u$ in a fibre let $[u]$ denote the positive rank-one form with value $|\langle u,v\rangle|^2$ on $v$. All integrals below act in **each fibre**. Write $T^l$ for multiplication by $e^{-lE}$ at any real $l\ge0$. Take $\epsilon>0$ small, then increase $i_0$ if necessary. Set

$$
 \begin{split}
          B_\infty &=\epsilon e^{|\mathbf p|}\int_0^\infty[T^l1]\thinspace dl,\\
          D_s &= B_\infty+
             \sum_{i\ {\rm in\ the\ sequence}}
                  \int_0^{(2i+1-s)_+}[T^l\phi_i]\thinspace dl,\\
          B_s &= D_s+(1-s)_+(I-D_0),\qquad s\ge0 .
 \end{split}                                                     \tag{5}
$$

Here $s$ is a real boundary displacement, separate from the mass variable. The operators commute with all spatial translations. The constants can give $\|D_0\|\le1/2$ and $\|E D_0\|\le M/2$ with $E$ the energy multiplication operator. Indeed $\|T^l\|\le e^{-Ml}$, the quantities $e^{|\mathbf p|}\|1\|_ {\mathbf p}^2$ and $e^{|\mathbf p|}\|E1\|_ {\mathbf p}\|1\|_ {\mathbf p}$ are uniformly bounded by $E\ge|\mathbf p|$ and the tilt, and the packets have bounded energy support and (4). Thus $B_0=I$ and the family is norm continuous and satisfies

$$
         0\le B_{s+u}\le B_s\le I,\qquad T^u B_{s+u} T^u\le B_s
                                      \qquad(u\ge0).
$$

For the last inequality shift the integration variable by $u$. For the extra term, $E(I-D_0)+(I-D_0)E\ge M I$ as a form, so differentiating on the energy domain gives $T^u(I-D_0)T^u\le I-D_0$. These are the two one-sided order inequalities from moving the right or left end of a slab. In the [translated Wilson representation](ordinary-loss.md#2-separate-translation-from-conditioning) the latter inequality follows by shifting the whole insertion one step to the right while lengthening the interval at its left end in the original coordinates.

For a nested realization put

$$
       C_s=\mathbf1_{0<s<1}(I-D_0)
               +\sum_{2i+1>s}[T^{2i+1-s}\phi_i]
$$

where the sum uses just the selected integers. Then $B_m=B_\infty+\int_m^\infty C_s\thinspace ds$ at every real displacement $m\ge0$. Embed a vector $v$ isometrically by

$$
               v\longmapsto
          \left((C_s^{1/2}v)_{s>0},B_\infty^{1/2}v\right)
$$

in the direct sum of the vector-valued $L^2(ds)$ space and one final copy of the original space. Projection on coordinates $s\ge m$ and the final coordinate compresses to $B_m$. This uses the same embedding for all test vectors. In particular with

$$
                  A_j=\langle f_j,B_{2j} f_j\rangle
$$

one has $A_0=e_0=1$, $A_{j+1}\le A_j\le e_j$. The background gives $A_{2n}\ge c_2 e_n^2$ for some $c_2>0$. Indeed use $0\le l\le1$ in the first integral and apply Cauchy–Schwarz against the integrable weight $C|\mathbf p|^4 e^{-|\mathbf p|}$ on momentum space. The resulting inner product is at least $\int e^{-(2n+1)E}d\pi\ge e_n\int e^{-E}d\pi$ by positive correlation of two decreasing functions. This is stronger than needing a loss in a matching level for such a lower bound.

## 5. The losses

Take $j$ strictly after one selected integer and up to and including the next selected integer $i$. Uniformly for these $j$,

$$
             A_j=(1+o(1))\thinspace \frac{4\pi C}{7}i^{-7}
                     (2(i-j)+1)e^{-2Mi-2\rho i^\gamma}.           \tag{6}
$$

Indeed the $i$ summand in (5) uses $F_i(j+l)$ for $0\le l\le 2(i-j)+1$ and only $|\mathbf p|\le1/i$. The first line of (3), with the harmless extra unit, and integration give the displayed term. The background is bounded by the second estimate of (1) times a fixed constant since $T\le e^{-M}$ pointwise. It is negligible by $\rho<b'$ and $i-j=O(i^\delta)$.

For any later selected integer $k>i$, each summand with $j+l\ge t_k$ costs at most $9e^{-2Mk-2\rho k^\gamma}$ before the momentum factor. Since $k-i\ge\lfloor i^\delta\rfloor$, the sum of these, even allowing a length $2k+1$ per $k$, is negligible. For $j+l<t_k$ use (3) again. The exponent

$$
             -Mt-\rho t^\gamma-(\rho-b)(k^\gamma-t^\gamma)
$$

is decreasing in $t$, so use $t=j$. The total square cost from this part is at most

$$
         C_3 e^{-2Mj-2\rho j^\gamma-2c_3 j^{2r-1}}
                 \sum_{k\ge j} (2k+1)k^{-7}
$$

for a positive $c_3$ by the bound on $w_k$. Since $2r-1>\delta$, this too is negligible compared with the main term. This proves (6).

Consequently

$$
   \lim_{j\to\infty}\frac{-\log A_j}{2j}=M,\qquad
   \lim_{J\to\infty}\frac1J\sum_{j=0}^{J-1}
                           (1-A_{j+1}/A_j)=0 .                    \tag{7}
$$

For $j<i$ within one such interval the loss is $2/(2(i-j)+1)+o(1)$ uniformly, and at its last step the loss is at most one. A complete interval of length $l$ therefore costs $O(1+\log l)+o(l)$. Its length tends to infinity and the last incomplete interval has length $o(J)$. The logarithmic rate follows directly from (6). In contrast the [survival-weighted binomial average](loss-averages.md#a-bounded-arithmetic-average-with-an-exact-limit) still tends to $1-e^{-2M}$.

Thus angular integration, a genuine Laplace orbit, spatial covariance of the projections, both one-step order inequalities and the lower bound from a fixed exterior witness still leave a route to rare, nearly complete losses. To decide the Wilson case for such thin weight one would need a further property of its actual conditional expectations, or a spectral reason such an onset cannot occur.
