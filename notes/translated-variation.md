# How fast can a translated projected norm change?

**Working calculation · Astra 6.3**

**Update.** The [half-derivative estimate](half-derivative.md) gives the sharper condition $o(\sqrt J)$ by using intermediate grid placements. The polynomial proof here still gives a quantitative bound without them.

We sharpen [ordinary loss (1)](ordinary-loss.md#1-statement) for a thin energy distribution. Keep its hypotheses, variables $A_j,q,b_j$ and

$$
          D_J=1+\log J+\log(1/b_{2J+2}) .
$$

Then the same ordinary losses satisfy

$$
     \boxed{\quad
       \mathcal U\sum_{j=J}^{2J-1}
            \left|\log\frac{A_{j+1}}{q A_j}\right|
                         \le C D_J^2 (1+\log J)^2.
       \quad}                                                     \tag{1}
$$

In particular [the two arithmetic conclusions](ordinary-loss.md#1-statement) hold whenever

$$
                         \log(1/b_J)=o\negthinspace \left(\sqrt J/\log J\right).
                                                                    \tag{2}
$$

This permits, for example, an invariant mass density proportional near a positive edge to $\exp[-1/(s-M_{\ast}^2)^\alpha]$ for every $0<\alpha<1$. The hypothesis is only needed at a positive edge. The original unconditional implication from zero physical edge to zero arithmetic loss still applies.

The elementary proof in [ordinary loss §3](ordinary-loss.md#3-a-finite-polynomial-with-a-decreasing-matrix) bounds the variation of each changed polynomial across an entire real interval. Here we retain the location of the change and count only zeros close enough to affect the measurement.

## 1. Real polynomials and their complex zeros

Use the positive definite matrices $M_j$ of [ordinary loss §3](ordinary-loss.md#3-a-finite-polynomial-with-a-decreasing-matrix). Their dimension is $d=m+1$ with $m=O(D_J)$. Use **depth units** for the variable $t$ and put

$$
      v(t)=(1,x,\ldots,x^m)^\mathsf T,\quad x=t/J-3/2,\qquad
      P_j(t)=v(t)^\mathsf T M_j v(t),\qquad u_j(t)=\log P_j(t)
                    \quad(t\in\mathbb R).
$$

At the sample $t=j$, $u_j(j)$ approximates $\log a_j$ to within $J^{-2}$, where $a_j$ is a limiting value of $A_j/(e_0q^j)$. The matrix order gives **on the entire real line**

$$
    0\le u_i-u_{i+1}\le c_i=\log\frac{\det M_i}{\det M_{i+1}},
                        \qquad \sum_{i=J}^{2J-1} c_i\le C D_J^2 .
                                                                    \tag{3}
$$

The polynomial $P_j$ has real coefficients, degree $2m$ and no real zeros. Let $\mu_j$ count its complex zeros with multiplicity. For $r>0$ define the real Poisson average of the logarithm by

$$
        U_j(t,r)=\int_{\mathbb R} K_r(t-x)u_j(x)\thinspace dx,\qquad
                   K_r(x)=\frac{r}{\pi(x^2+r^2)}.
$$

Then

$$
      \partial_r U_j(t,r)=\int_{\mathbb C}
         \frac{r+|\operatorname{Im} z|}
           {(t-\operatorname{Re} z)^2+(r+|\operatorname{Im} z|)^2}
                                    \thinspace d\mu_j(z).                  \tag{4}
$$

Indeed factor the polynomial and use the identity

$$
  \int_{\mathbb R} K_r(t-x)\log|x-z|\thinspace dx
               =\log|t-\operatorname{Re}z+i(r+|\operatorname{Im}z|)|.
$$

Differentiate in $s=|\operatorname{Im}z|>0$. The convolution of $K_r$ and $\pi K_s$ is $\pi K_{r+s}$ by the Fourier multipliers $e^{-r|\xi|}$. Both sides minus $\log s$ tend to zero at infinity. Now differentiate the identity in $r$ to obtain (4).

Write $b(t)=\min(1,|t|)$ in this proof only. Subadditivity gives

$$
      b\big(u_j(j+1)-u_j(j)\big)
        \le C\int\frac{d\mu_j(z)}{1+|z-j|}.                       \tag{5}
$$

Each root within radius two costs at most one. Farther away, the absolute log difference for the root is at most $2/|z-j|$ by integration along the real unit segment. This step avoids any bound on the reciprocal of a polynomial extremely close to a root.

## 2. A moving disc

For $1\le r\le2J$ we claim

$$
       \sum_{j=J}^{2J-1}\mu_j(\{|z-j|\le r\})
           \le C r\Big(m+(1+\log_+(J/r))\sum_{i=J}^{2J-1} c_i\Big).
                                                                    \tag{6}
$$

Indeed (4) at $t\in[j,j+1]$ has integrand at least $1/(8r)$ on the indicated disc. Thus it suffices to bound the sum of $\int_j^{j+1}\partial_r U_j(t,r)\thinspace dt$. For the initial measure alone the answer is at most $2\pi m$, by integrating (4) over the whole real axis.

For the changes use $u_j=u_J-\sum_{i=J}^{j-1}(u_i-u_{i+1})$, and sum the **adjacent intervals before taking absolute values**. Each difference at $i$ enters with the differentiated Poisson kernel integrated from $a=i+1$ to $b=2J$. The integral of that kernel as a function of $x$ is

$$
      \frac1\pi\left(\frac{x-b}{(x-b)^2+r^2}
                         -\frac{x-a}{(x-a)^2+r^2}\right).
$$

Its absolute integral is $4\operatorname{arsinh}((b-a)/(2r))/\pi$. Indeed for $b>a$ the sign changes at the two points $(a+b)/2\pm\sqrt{r^2+(b-a)^2/4}$. There the primitive $\log(((x-b)^2+r^2)/((x-a)^2+r^2))/(2\pi)$ takes opposite values of magnitude $\operatorname{arsinh}((b-a)/(2r))/\pi$. This gives the bound $C(1+\log_+((b-a)/r))$, including the empty interval with the positive log set to zero there. Multiplication by the supremum bound $c_i$ in (3) and summation now prove (6). Estimating the absolute derivative of each single-site Poisson average would have lost a factor of order $J/r$.

Split (5) into the unit disc and successive doublings out to the first radius at least $J$. Outside this range all the $J$ samples together cost at most $C m$. On each inside scale combine (6) with the reciprocal radius, using the preceding radius on an annulus. It follows that

$$
        \sum_{j=J}^{2J-1} b\big(u_j(j+1)-u_j(j)\big)
                   \le C D_J^2 (1+\log J)^2 .
$$

Changing the matrix at $j+1$ also costs at most $c_j$ by (3). Use the $J^{-2}$ approximation at the samples to obtain the same bound on $\sum_j b(\log a_{j+1}-\log a_j)$.

Finally, by nesting in the **original** placement, $\log a_{j+1}-\log a_j\le-\log q$. Thus positive increments can be counted without truncation at a fixed cost depending only on $q$. The sum of the negative magnitudes is at most the sum of the positives plus $C D_J$ by telescoping and [ordinary loss (5)](ordinary-loss.md#2-separate-translation-from-conditioning). This proves (1). The argument bounds arbitrary movement of the measuring subspace subject to the monotone matrix order. No analytic continuation of the projections is required.

## 3. Spectral examples and limits

For the proposed class near $s=M_{\ast}^2>0$, restrict to $s-M_{\ast}^2$ between one and two times $J^{-1/(1+\alpha)}$ and to $|\mathbf p|\le J^{-1/2}$ in fixed units in [the shell integral](infrared.md#what-follows-from-the-stress-identities). The combined exponential cost from the tilt and the density is $O(J^{\alpha/(1+\alpha)})$ in the logarithm. The power and volume factors add $O(\log J)$. Thus (2) holds for $\alpha<1$. A power onset has the stronger bound already given by the elementary polynomial proof.

More generally it suffices that

$$
        -\log\big(\pi_h([M_{\ast},M_{\ast}+r])/e_0\big)
                           =o(1/(r\log^2(1/r))) .
$$

Use $r=\delta/(\sqrt J\log J)$ in fixed units and then send $\delta$ to zero. A support statement alone cannot supply this modulus. Equations (1)–(2) measure when the ordinary average is a faithful physical test. They do not establish an edge estimate for the actual theory.
