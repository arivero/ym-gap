# A positive spatial comparison for the Wilson purity deficit

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This gives sufficient conditions. The interacting neutral spatial excess has not been bounded by the required small constant.

Working derivation, 30 December 2026.

**Result.** In $SU(3)$ measure the two zero-electric, zero-magnetic partition functions with Euclidean time fixed at $2T$. Shorten one spatial side from $2T$ to $T$. Write $C$ for the cube and $L$ for the shorter box. Put

$$
          E=9(L/\sqrt C-1).
$$

This is nonnegative. For $0\le E\le1/5$ put $h=(1-\sqrt{1-4E})/2$. For the matched Wilson test, with **the short side now used as time**, the entire deficit satisfies

$$
 \boxed{\quad d_p\le1-(1+7h/4)^{-2},\qquad p=\pm1.\quad}       \tag{1}
$$

This pays for the mixed flux terms as well as the excited neutral trace. The right side needs two positive integrals of the local projective weight in [center reconstruction §§11–12](../center-reconstruction.md), both with three spatial periods zero. The same three directions are used on both boxes. The remaining estimate is smallness of this particular spatial free-energy difference. Finite interaction range by itself provides no such upper bound.

The calculation also gives a test for which fluxes can remain thermally important. Conditional on $E\le1/5$, the nine largest levels in a specified direct sum occupy exactly the nine pure electric sectors or exactly the nine pure magnetic sectors at three colors. This statement concerns the transfer on the given box and does not assume any global choice of lift for a projective field.

## 1. One coupling and two orientations

Use an even $n=T/a$ and sides $(l,2n,2n,2n)$, $l=n,2n$, with the same returning bare coefficient $b=\beta_{a,R}/q$ throughout, $q$ the number of colors. Let $Z(k,m;l)$ be the Wilson integral with positive Haar probabilities and center twist

$$
     k=(B_{01},B_{02},B_{03}),\qquad
     m=(B_{23},B_{31},B_{12}),\qquad
     \omega=\exp(2\pi i/q).
$$

In orientation zero set

$$
 Q(e,m;l)=q^{-3}\sum_k\omega^{-e\cdot k}Z(k,m;l)
         =\operatorname{Tr}T_m^l P_e .
$$

Here $T_m$ includes the static spatial half-weights with twist $m$, and $P_e$ is the orthogonal electric projector. See [neutral bridge §§1–2](../neutral-bridge.md) for the positive trace representation. The same argument uses center characters at any $q$. Write $Q_i(0,0;l)$ for the neutral trace taken with time along a long axis $i$, and define

$$
    N=Q(0,0;n),\qquad L=Q_i(0,0;n),\qquad
    C=Q(0,0;2n)=Q_i(0,0;2n).
$$

In particular $N$ and $L$ use different period projections on the same short geometry.

Use three finite-volume comparisons,

$$
 0\le Q(e,m;l)\le Q(0,m;l)\le Q(0,0;l),\qquad
 Q(e,m;l)\le Q(e_j\hat j,m_j\hat j;l) .                        \tag{2}
$$

The first upper bound is the triangle inequality in the positive $Z$ sum. The second follows by removing the two transverse magnetic twists using axis $j$ as time and then repeating on another axis. The last, with the electric label retained, is [ym-subgroups §16, (26)](projective-collars.md). It uses the two equal halves in the $j$ direction. A uniform flat spatial center field at the temporal join represents the temporal twist average. Its normal character splits into a half-path phase and the conjugate reflected phase. Its remaining phases are readable on the reflection wall. The two magnetic shifts involving $j$ act there by a measure-preserving center translation. The Cauchy bound drops this translation and these remaining phases, leaving the indicated normal components. We use this last result only in reducing the list of high sectors for general composite rank and in controlling sectors with all three components present.

## 2. A nonnegative excess over a forced count

Fix $i=1$ by spatial symmetry and use the label set

$$
         V=\{(e,m):e_1=m_1=0\}\simeq(\mathbb Z/q)^4 .
$$

The following identity is exact on both boxes,

$$
          \sum_{(e,m)\in V} Q(e,m;l)=q^2 Q_1(0,0;l).              \tag{3}
$$

Indeed summing over $e_2,e_3$ leaves $k_2=k_3=0$. The remaining sum over $k_1,m_2,m_3$ has prefactor $q^{-1}$ and consists of all the twists involving axis 1 alone. Its neutral projection in direction 1 has prefactor $q^{-3}$.

List the nonnegative eigenvalues $\lambda$ of $T_m$ on the $P_e$ spaces for $(e,m)\in V$, with their actual multiplicities. Set $u=\lambda^n/\sqrt C$, and

$$
    x_{e,m}=Q(e,m;n)/\sqrt C,\qquad
    y_{e,m}=Q(e,m;2n)/C .
$$

Thus $x$ and $y$ sum respectively $u$ and $u^2$ in a sector. Since $y_{e,m}\le1$ by (2), every $u\le1$. Zero eigenvalues can be included throughout. Equation (3) gives

$$
  \sum u=q^2L/\sqrt C,\quad \sum u^2=q^2,\quad
  \boxed{\quad E_q=q^2(L/\sqrt C-1)=\sum u(1-u)\ge0.\quad}       \tag{4}
$$

Equivalently $2\log L-\log C$ is the order-two Rényi entropy of the normalized list $u/\sum u$ less $2\log q$. The subtracted number follows from the axis change, regardless of which sectors are large. The neutral contribution to (4) alone is $N/\sqrt C-1$. In particular

$$
        0\le N/\sqrt C-1\le E_q .
$$

There is no physical-sector degeneracy assumption in the subtraction.

## 3. Cube Fourier identity and rounding

On the cube $y$ on $V$ is a real positive definite function with $y(0)=1$. To check the signs, write $e,m,f,g$ in coordinates $2,3$ and $a\wedge b=a_2 b_3-a_3 b_2$. Swap axes 0 and 1 in the $Z$ integral. The new temporal and magnetic triples are $(-k_1,m_3,-m_2)$ and $(0,-k_3,k_2)$. Invert the new temporal Fourier expansion. Summing $k_1$ sets the first new electric component to zero. Consequently

$$
        y(e,m)=q^{-2}\sum_{f,g}
             \omega^{\,f\wedge m-e\wedge g}\, y(f,g).            \tag{5}
$$

The cube symmetry here concerns even improper coordinate permutations of the real Wilson integrals. The right side is a probability average of characters by (3). The triangle inequality in their $L^2$ space yields

$$
           1-y(v+w)\le 2(1-y(v))+2(1-y(w)).                     \tag{6}
$$

Suppose now $E_q\le1/5$, and put $h(1-h)=E_q$ on the branch $h\le1/2$. Each $u$ is in $[0,h]$ or in $[1-h,1]$. For $0\le u\le1$,

$$
            |u^2-\mathbf1_{u>1/2}|\le3u(1-u).
$$

The count above $1/2$ differs from $q^2$ by an integer of magnitude at most $3E_q<1$. Also $2(1-h)^2>1$, so these $q^2$ high levels are in distinct sectors. Write $H\subset V$ for those sectors. The rest of the levels have

$$
  \sum_{\rm low}u\le E_q/(1-h)=h,\qquad
  \sum_{\rm low}u^2\le h^2,\qquad
  \sum_{\rm high}(1-u^2)=\sum_{\rm low}u^2.                       \tag{7}
$$

Thus

$$
 \begin{split}
 v\in H&\ \Rightarrow\ y(v)\ge1-h^2,\quad
 v\notin H\ \Rightarrow\ y(v)\le h^2,\\
 \sum_{v\notin H}y(v)&=\sum_{v\in H}(1-y(v))\le h^2 .
 \end{split}                                                     \tag{8}
$$

By (6) the sum of two elements of $H$ has $y\ge1-4h^2>h^2$, hence belongs to $H$. This makes $H$ a subgroup. The equality $y(0)=1$ places the origin in $H$.

If $(e,m)\in H$, (2) puts $(0,m)$ there. Subtraction puts $(e,0)$ there too. The one-coordinate projection in (2) and the spatial permutations interchanging the two remaining axes now give

$$
              H=A^2\times B^2,\qquad
       A,B\subset\mathbb Z/q\ \text{subgroups},\qquad |A||B|=q. \tag{9}
$$

Indeed each component of a pure high vector defines a pure high axis vector. Conversely the sum of two such axis vectors is high. For odd $q$ the one-coordinate projection in this step can be replaced by adding the vector to its image under a sign change of just one of its two components and dividing by two in the subgroup. For the magnetic vector one uses the pseudovector sign rule or combines the reflection with negation.

For prime $q$ this leaves only the pure electric and pure magnetic alternatives, **including at two colors**. For composite $q$, $A=d\mathbb Z/q$ and $B=(q/d)\mathbb Z/q$ for some divisor $d$ of $q$. If $A\cap B\ne0$, matching $e=\pm m$ can itself select extra high levels. This is a genuine distinction between the arithmetic cases in this criterion.

## 4. Paying the matched term

For $q=3$, write $E=E_3$ and

$$
      M_p(l)=\sum_m Q(-pm,m;l),\qquad d_p=1-M_p(2n)/M_p(n)^2 .
$$

Let $r_j$ be $x_{-pm,m}$ for a single magnetic vector supported on $j$ axes. These are constant on the indicated classes by the spatial signed permutations and $Q(e,m)=Q(-e,m)$. The axial-vector transformation of $m$ can change the matching sign, which has no effect on the trace. By (2), $r_3\le r_1$.

All mixed sectors in $V$ are low. Both matching signs occur disjointly away from the origin. In $V$ the two signs together have weight $8r_1+8r_2$. The neutral sector has just one high level, with $u\le1$. Therefore by (7)

$$
       N/\sqrt C-1+8r_1+8r_2\le h .
$$

In the full sum with one matching sign we have

$$
    \frac{M_p(n)-N}{\sqrt C}
       =6r_1+12r_2+8r_3
       \le 14r_1+12r_2\le\frac74(8r_1+8r_2).                   \tag{10}
$$

This proves $M_p(n)\le\sqrt C(1+7h/4)$. Since $M_p(2n)\ge C$, (1) follows. Repeating the count for the $y$ weights gives the stronger doubled-box bound

$$
                   0\le M_p(2n)/C-1\le 7h^2/4 .                \tag{11}
$$

In the notation of [neutral bridge](../neutral-bridge.md), $\rho(n)=(M_p(n)-N)/N$ obeys the bound in (10) since $N\ge\sqrt C$. In particular no measurement of a small character difference is needed for either inequality.

There is also a positive alternative at prime $q$. If $H$ is magnetic, select $Z(0,0;l)=\sum_e Q(e,0;l)$. If $H$ is electric, select $\sum_m Q(0,m;l)$, the unphased sum of all twists with prefactor $q^{-3}$. Call the selected trace $J(l)$. Denote the sums over low nonzero labels on one specified axis and two specified axes of this type by $s_1,s_2$, respectively, using $x$ weights. Then $N/\sqrt C-1+2s_1+s_2\le h$. By (2) the sum on three axes is at most $(q-1)^2s_1$. Thus

$$
 \frac{J(n)}{\sqrt{J(2n)}}\le1+B_q h,\qquad
             B_q=\max\{3,[3+(q-1)^2]/2\}.                       \tag{12}
$$

The same counting gives (10) with constant $B_q$ in place of $7/4$ at any prime, and $B_q/2$ at odd primes using disjoint matching signs. At $q=2$ only one sign is available. The symmetry and positive spectral representations of the projected sums follow directly from the twist formulas. The choice of $J$ is held fixed across any subsequent enlargements.

## 5. The scalar quantity left in the projective action

Take the finite-range weight $W_r$ of [center reconstruction (33), (40)](../center-reconstruction.md) on each box. On its accepted set let $m^{(i)}$ be the three periods on planes **not containing $i$**. With $i=1$ these vanish for $m_1=k_2=k_3=0$. Define

$$
       W^{(i)}_l=\int W_r(A)\mathbf1_{m^{(i)}=0}\,dA.
$$

Since $Q_i(0,0;l)\ge q^{-3} Z(0,0;l)$, (33) gives relative precision for these sums, even if some individual twists are very small. With $\epsilon$ the larger error at the two sizes,

$$
  2\log L-\log C
       =2\log W^{(i)}_n-\log W^{(i)}_{2n}+O_q(\epsilon),\qquad
  1+E_q/q^2=\frac{W^{(i)}_n}{\sqrt{W^{(i)}_{2n}}}(1+O_q(\epsilon)).
                                                                    \tag{13}
$$

The powers $q^{-3V}$ cancel at this volume ratio. On a given physical box, $\epsilon=o(a^s)$ for any prescribed fixed $s$ if $r$ was chosen in advance with $r c_q\liminf b/\log(1/a)>4+s$, $c_q=q\sin^2(\pi/q)$. All positivity and spectral steps above concern the **original** Wilson integrals. No transfer positivity of $W_r$ has been assumed.

Separating the pressure of the interaction from the period probability is possible. Write $W_l=\int W_r$ and $p_l=W_l^{(i)}/W_l$. Then the right side of the logarithmic formula is

$$
       2\log W_n-\log W_{2n}+2\log p_n-\log p_{2n}+O_q(\epsilon).
                                                                    \tag{14}
$$

In the fine tail $p_l\ge q^{-3}-O_q(\epsilon)$ by (2) applied in direction $i$ to the sum over magnetic twists. The two displayed terms must be combined. For example at $b=0$ the exact Wilson unphased sum is $q^3$ on each box and the exact projected fraction is $q^{-3}$, giving opposite contributions $3\log q$ and $-3\log q$. This check uses the exact twist formulas and requires no large-$b$ approximation there.

For $SU(3)$ define

$$
        h_*=\frac47(\sqrt{20/19}-1),\qquad E_*=h_*(1-h_*).
$$

A sufficient small-box input now is

$$
 \liminf_{R\to\infty}\liminf_{a\downarrow0}
         \big[\,2\log W^{(1)}_n-\log W^{(1)}_{2n}\,\big]
                           \le 2\log(1+E_*/9).                    \tag{15}
$$

On a realizing extraction this gives the $1/20$ test for $d_p$. Under precisely the returning, matching, density and selected-phase assumptions of [neutral bridge §3](../neutral-bridge.md) the consequence would be $\Delta_\alpha\ge1/(5T)$ for each selected phase. Equation (15) is a sufficient condition. Its small numerical margin has not been proved on the running Wilson family.

## 6. Composite ranks and a weighted all-axis trace

A way to accommodate the intermediate subgroups in (9) is to allow fractional spectral weights. Let $H_1=A\times B$ in $(\mathbb Z/q)^2$, of order $q$, with $A^\perp=B$ for the ordinary cyclic pairing. At a single axis use

$$
     c(u,v)=\mathbf1_{u=v=0}+q^{-1}\mathbf1_{(u,v)\notin H_1}.
$$

Set

$$
   J_H(l_0,l_1,l_2,l_3)
       =\sum_{e,m}\left(\prod_{j=1}^3 c(e_j,m_j)\right)
                             Q(e,m;l_0,l_1,l_2,l_3).             \tag{16}
$$

This avoids every nonzero high axis label, including the case of nontrivial $A\cap B$. The original neutral trace has coefficient one. Every retained eigenvalue has weight at least $\kappa=q^{-3}$. Its maximum multiplier is bounded by the untwisted Perron multiplier by (2) at arbitrarily large time powers with the transverse box held fixed. This Perron vector occurs with unit coefficient. Other possible ties can be treated as part of the remainder.

For shape symmetry take the unnormalized Fourier transform of $c$ in $u$,

$$
       \sum_u c(u,v)\omega^{-ku}
            =\mathbf1_{v=0}+\mathbf1_{k=0}
                - |B|^{-1}\mathbf1_{v\in B,\ k\in B}.            \tag{17}
$$

This function is symmetric in $k,v$ and insensitive to either sign. In (16) the coefficient of a twist is $q^{-3}$ times its product over the three complementary pairs of coordinate planes. These pairs permute, and their two entries may interchange under any permutation of the four axes. Thus (16) has the same positive weighted power-sum representation in any direction, with the same $H_1$. Individual coefficients in (17) may have either sign.

To price (16) at the initial shape put $I=q^2-q$. For a given single axis let $t_1$ be the sum of $x$ over labels outside $H_1$, with the other axes zero. Use $t_2,t_3$ for the sums with every label outside $H_1$ on a given pair or on all three axes. Spatial symmetry applies since $H_1$ is stable under sign changes. Equations (2), (7) and (9) give

$$
   t_3\le I^2 t_1,\qquad
       N/\sqrt C-1 +2t_1+t_2\le h .
$$

Consequently

$$
 \frac{J_H(n)}{\sqrt{J_H(2n)}}\le1+\frac{B_q}{q}\,h,\qquad
    B_q=\max\{3,[3+(q-1)^2]/2\},                                  \tag{18}
$$

where $J_H(l)$ abbreviates the same two shapes as before. Indeed the nonneutral part divided by $\sqrt C$ is $3t_1/q+3t_2/q^2+t_3/q^3$, bounded by $(B_q/q)(2t_1+t_2)$. Here $B_q/q\ge1$ for every $q\ge2$.

### Why fractional weights can be enlarged

We give the modification to [box purity §2](../box-purity.md), which credits the one-site transverse enlargement to the mathphysics project. It is important to retain the unit coefficient of a top state in every direction. With this condition, for any power sum $Z(s)=\sum_j c_j\Lambda_j^s$ as in (16), $Z(vs)\le Z(s)^v$ for $v\ge1$, since each $\Lambda_j^s\le Z(s)$. Noninteger coefficients of order smaller than one at the other levels cause no loss here.

Remove one such top state, let $x_j$ be the other ratios to the top raised to the starting short length $l$, and put $s_v=\sum_j c_j x_j^v$. Write

$$
  p(v)=2\log(1+s_v)-\log(1+s_{2v}),\qquad
  \phi_\kappa(w)=2\log(1+\kappa w)-\log(1+\kappa w^2).
$$

If $p(1)=\phi_\kappa(w)$ with $w<1/10$, then $s_1\le\kappa w$ and all $x_j\le w$. Indeed $p(1)\ge\log(1+s_1)$ first gives $s_1<\kappa$. Next $s_2\le s_1^2/\kappa$ gives $p(1)\ge\phi_\kappa(s_1/\kappa)$, increasing in the argument up to one. This also excludes extra top states on the small branch.

With $a_j=x_j^v$ the nonnegative coefficients in $-v p'(v)/2$ multiplying $\log(1/a_j)$ are

$$
         c_j\left(\frac{a_j}{1+s_v}
                       -\frac{a_j^2}{1+s_{2v}}\right).
$$

They are nonnegative for $v\ge1$ since $a_j\le w$ and $s_v\le s_1$. Zero modes have zero contribution. Thus $w_v=\phi_\kappa^{-1}(p(v))$ decreases and $a_j\le s_v/\kappa\le w_v$. The sum of the coefficients satisfies

$$
    \frac{e^{p(v)}-1-s_v}{(1+s_v)^2}
       \ge\frac{e^{p(v)}-1-\kappa w_v}{(1+\kappa w_v)^2}
       =\tfrac12 w_v\phi_\kappa'(w_v).
$$

It follows that $v(\log w_v)'\le\log w_v$, hence $w_v\le w^v$.

In the transverse step from $2l$ to $2l+2$ at short length $l$ use $v=1+1/l$. As in the cited proof, subtract twice the nonnegative transverse power-sum cost at short length $l$, and retain the one at short length $2l$. Shape symmetry identifies that latter cost with $v\log(1+s_2)-\log(1+s_{2v})$. By convexity it is bounded by

$$
   l^{-1}\left(\log(1+s_2)+2\sum_j c_j x_j^2\log(1/x_j)\right)
             \le l^{-1}\kappa w^2(1-2\log w),
$$

using $\sum_j c_j x_j\le\kappa w$ and monotonicity of $x\log(1/x)$ below $1/e$. Thus the upper increment of $p$ is $l^{-1}[p+\kappa w^2(1-2\log w)]$. At every intermediate step the other two transverse lengths can be held fixed.

For the iteration the analogue of the function $B$ of box purity is

$$
   D_\kappa(w)=
       \frac{\phi_\kappa(w)+\kappa w^2(1-2\log w)}
                   {w\phi_\kappa'(w)}\le D_1(w).
$$

Indeed $\phi_\kappa'(w)=2\kappa(1-w)/[(1+\kappa w)(1+\kappa w^2)]$. For the first term integrate $\phi_\kappa'(zw)/\phi_\kappa'(w)$ over $0\le z\le1$. This ratio increases in $\kappa$, as does the second term directly. Since $D_1$ is increasing in $w$ on the small branch, the same iteration applies. Explicitly, fix $w_0<w_1<1/10$ with $-\log w_0>3D_1(w_1)$, and choose $3D_1(w_1)<c_*<-\log w_0$. For $l$ large enough, three transverse steps starting at $w_l\le w_0$ stay below $w_1$ and increase $\log w$ altogether by at most $3D_1(w_1)/l$. This follows by integrating $1/(w\phi_\kappa'(w))$ against the pressure increment, bounding $D_\kappa$ by $D_1(w_1)$ and the increasing numerator of $D_\kappa$ from below by its initial value. Increasing the short side to $l+1$ now gives

$$
             \log w_{l+1}+c_*\le (1+1/l)(\log w_l+c_*).
$$

A zero cost remains zero by the same upper bounds. The choice of $H_1$ is frozen at the initial shape. There are finitely many choices at fixed rank and all bounds are uniform over them.

In particular $E_q\le1/5$ together with

$$
            2\log(1+B_q h/q)\le\phi_{q^{-3}}(w_0)                \tag{19}
$$

suffices for exponential suppression of the untwisted neutral excited trace on the enlarged boxes. In Perron normalization that trace is at most

$$
    \kappa e^{-c_*}\exp[-(-\log w_0-c_*)\,l/n]
$$

at short length $l\ge n$ and transverse sides $2l$. This statement is a finite-regulator implication at each rank. Any use for a physical theory requires its own returning and matching assumptions. For $SU(3)$ the matched estimate (1) has the better threshold.

## 7. A single positive connected response at the short shape

Keep the same coupling on the short box with $n=2d$, spatial sites per section $A_0=(2n)^3$. Split its 0 direction into two strips of $d$ slices each. Modify just the two joining layers of plaquettes containing axis 0. Denote the sums of their dimensionless Wilson actions $q-\operatorname{ReTr}U_p$ by $S_1,S_2$, including the prescribed twist phases. Give those layers coefficients $\sigma,\tau$ in $[0,b]$. Let $L(\sigma,\tau)$ be the same positive long-axis projection as in §1, so $L(b,b)=L$. The labels restricted in this sum are $m_1=k_2=k_3=0$. A temporal twist can be placed at either join. In the actual normalized positive mixture,

$$
  \partial_\sigma\partial_\tau\log L(\sigma,\tau)
                  =\operatorname{Cov}_{\sigma,\tau}(S_1,S_2).
$$

Take the connected expectation after mixing the allowed twist labels. Define

$$
   I=\int_0^b\int_0^b\operatorname{Cov}_{\sigma,\tau}(S_1,S_2)
                      \,d\sigma\,d\tau
     =\log\frac{L(b,b)L(0,0)}{L(b,0)^2}.                        \tag{20}
$$

With fractional strengths $s,t$ the integrand acquires $b^2$ and both limits become one. The equal cross terms follow by translating a half period.

In the transfer along 0 use all magnetic sectors with $m_1=0$ and project only onto $e_1=0$. Write $T$ for their direct sum after projection and $K_\sigma$ for the same step with the temporal part at coefficient $\sigma$. Each has the unchanged spatial half-weights. With

$$
             R_\sigma=T^{(d-1)/2}K_\sigma T^{(d-1)/2}
$$

the traces satisfy

$$
   q^2 L(\sigma,\tau)=\operatorname{Tr} R_\sigma R_\tau,\qquad
   R_b=T^d,\qquad \operatorname{Tr}R_b^4=q^2 C .                  \tag{21}
$$

All these statements are at finite lattice. Zero modes cause no problem, and one can take $d\ge2$ in using real powers. In each magnetic block the kinetic kernel at zero is constant. The half-weights are invariant under the electric cuts. Consequently $R_0$ has rank at most $q^2$ and its support has **all** electric components zero. Cauchy gives $I\ge0$. Schatten Hölder gives

$$
    \operatorname{Tr}R_b R_0\le
           (\operatorname{Tr}R_b^4)^{1/4}(q^2)^{1/4}
                       (\operatorname{Tr}R_0^2)^{1/2}.
$$

Combining with (4), (20) and (21) proves

$$
      \boxed{\quad 0\le 2\log L-\log C\le2 I,\qquad
                    E_q\le q^2(e^I-1).\quad}                     \tag{22}
$$

The rank factor in Hölder cancels the compulsory count from the projection. No term for a possible magnetic multiplicity remains in this inequality.

### Direct estimate of the electric and neutral tail

Write $\Lambda_0$ for the original untwisted top multiplier. In Hilbert–Schmidt norm the squared distance of $R_b$ to the span of $R_0$ is

$$
                D=q^2 L(1-e^{-I}).
$$

Every sector in $V$ with $e\ne0$ contributes its full squared norm. In the $(0,0)$ sector the comparison has rank at most one, so even the best such comparison costs at least $N-\Lambda_0^n$. Moreover the squared projection length $q^2 L e^{-I}$ is at most $q^2\Lambda_0^n$, by the rank bound and $\|R_b\|_{\rm op}\le\Lambda_0^d$. Thus

$$
 \frac{N-\Lambda_0^n+\sum_{(e,m)\in V,\ e\ne0}Q(e,m;n)}
       {\Lambda_0^n}\le q^2(e^I-1).
$$

At $q=3$ the count in (10) gives, without a smallness restriction on $I$,

$$
            \boxed{\quad M_p(n)/\Lambda_0^n-1
                      \le \frac{63}{4}(e^I-1).\quad}             \tag{23}
$$

In particular $d_p\le1-[1+63(e^I-1)/4]^{-2}$. An ordered lower limit $I\le\log(1+4(\sqrt{20/19}-1)/63)$ on this one shape would suffice for the $1/20$ test. This is a new scalar response condition under the same physical hypotheses as (15).

The proof also works on the fully untwisted transfer or its neutral subspace with rank one at zero. For the matched sum with $p$ a unit modulo $q$, only $m=0$ survives at a zero seam, again with rank one. The latter interpolation has a signed twist expansion. Formula (20) with $L$ uses a positive probability throughout.

### What the response includes

At any pair of strengths, $I(\sigma,\tau)=\log[L(\sigma,\sigma)L(\tau,\tau)/L(\sigma,\tau)^2]$ is nonnegative. It is the integral of the same connected response over the square between those strengths. Its exponential with factor $-1/2$ is the inner product of the normalized operators $R_\sigma/\|R_\sigma\|_2$ and $R_\tau/\|R_\tau\|_2$. In particular the diagonal covariance is their squared speed, by differentiating the Gram kernel. There is no assumed pointwise sign of the off-diagonal covariance or monotonicity of the rectangular cross terms.

For a fixed field on both sides, the joining variables $V_x\in SU(q)$ have density proportional to

$$
    \exp\left[\sigma\sum_{x,j}
           \operatorname{ReTr}\left(\omega^{k_{xj}}
                   V_x U^+_{xj} V_{x+\hat j}^{\dagger}
                          (U^-_{xj})^\dagger\right)\right].       \tag{24}
$$

The flat twist $k_{xj}$ is present at the chosen join. This is a three-dimensional nearest-neighbor spin field coupled to the two boundary gauge fields. Strengths of order one occupy a width of order $1/b$ in $s$. That observation does not suppress (20), since the Jacobian is $b^2$. The next two sections treat these variables without a large-stiffness approximation.

## 8. Uniform treatment down to zero joining strength

All bounds here are for a fixed rank and fixed physical shape. In addition to the periodic fields consider the open strip $X_D=I_D\times\mathbb T^3$ of $D$ spatial slices, $D-1$ joining layers and unchanged spatial terms. Its free-end Wilson integral with static magnetic twist $m$ is $A_m(D)$. Put $V_D=D A_0$. Denote by $\Lambda_0$ the untwisted top multiplier on this spatial torus at full $b$.

### A deletion estimate requiring no reflection through a weak layer

Let $F$ be any bounded native set of **strong** plaquettes within bounded distance of a root. For a seam strength as in §7 the unnormalized integral with the terms in $F$ deleted is at most

$$
          (1+b)^{C_F}\, Z_{\sigma,\tau}(0,0)                     \tag{25}
$$

for any fixed full twist, where the right side is the untwisted integral on the same geometry. The same bound holds on a free strip relative to its untwisted integral. Constants are uniform for all $\sigma,\tau\in[0,b]$. There is no estimate on the conditional density at an arbitrarily prescribed pair of boundary fields.

Here are details. Remove the twist by the spatial reflection argument of [ym-subgroups §15](projective-collars.md). In a spatial direction the components involving that direction are translations of the boundary fields by a flat center cochain. They drop by Cauchy, with the tangential components retained. This works also for a temporally varying coefficient since all reflections are spatial. The free ends merely restrict the tangential links available. Every two-plane contains at least one spatial direction. After the three spatial directions no twists remain and the number of deleted factors is at most $8|F|$. The descendants are still within the original time window.

Use unit spatial cells containing the entire time extent, apportioning boundary terms equally. The untwisted Wilson action with nonnegative time-dependent strengths has site-plane reflection positivity in each spatial direction by the two-half factorization. The spatial chessboard inequality bounds the deletion ratio by

$$
                (Z_{\rm band}/Z_{\rm orig})^{K_F/A_0}.
$$

Indeed, for each cell incident on a deleted plaquette, delete its portions of **all** terms in a common fixed-width time window containing the indicated plaquettes. This increases the integrand, since all actions are nonnegative. At most $K_F$ cells are marked. Disseminating one mark by spatial reflections deletes the corresponding band throughout space. Equivalently one can use the repeated one-axis Schatten inequality on the unit cell factors. No time reflection is used.

For the periodic input $Z_{\rm orig}\ge\operatorname{Tr}T_0^n\ge\Lambda_0^n$ since reducing either coefficient increases the unnormalized integrand. Likewise $A_0(D)\ge\operatorname{Tr}T_0^D\ge\Lambda_0^D$ for a sufficiently long free strip, by adding an independent end join. Here $A_0(D)$ denotes $A_m(D)$ at $m=0$, distinguished by its argument from the spatial area $A_0$. On the upper side delete both special joins and every term touching a bounded interval of slices around the band. The retained components are ordinary free strips. A component of $j\ge1$ slices costs at most $\Lambda_0^{j-1}$, since

$$
                  A_0(j)=\langle g,T_0^{j-1}g\rangle,
              \qquad g=\exp(-b S_{\rm spatial}/2),\quad\|g\|_2\le1 .
$$

Thus the band ratio is at most $\Lambda_0^{-C_F}$. Finally $\Lambda_0\ge (1+b)^{-C_q A_0}$ for large $b$. For example, take $A_0(2)$ and restrict its links to balls of radius $(1+b)^{-1/2}$ at the identity. Its integral is at least this large and $A_0(2)\le\Lambda_0$. This proves (25).

Consequently the weighted probability of $S_F\ge u$ is at most $(1+b)^{C_F}e^{-bu}$ at fixed twist **relative to the corresponding untwisted partition**, by removing those factors. For the mixture $L(\sigma,\tau)$ the twist count is bounded and the denominator contains the untwisted term with coefficient $q^{-3}$. Thus the estimate is uniform for its normalized probabilities too.

### Free ends and a purely projective endpoint formula

On $X_D$ the center-averaging factor is

$$
             q^{-3V_D+A_0+2}.
$$

There are $4V_D-A_0$ links and the kernel of the center coboundary on one-cochains has size $q^{V_D-1+3}$. The three periods of a closed two-cochain are the spatial magnetic periods. Let $\mathcal A_m(D)$ be its projective integral with the finite-range weight constructed below and the specified three periods. Then

$$
  A_m(D)=q^{-3V_D+A_0+2}\mathcal A_m(D)
                       +O(\epsilon A_0(D)),\qquad
      \epsilon=C_{q,r}V_n(1+b)^{C_{q,r}} e^{-r c_q b}.            \tag{26}
$$

The endpoints with a zero layer obey the exact formulas

$$
        L(b,0)=q^{-2}\sum_{m_1=0} A_m(n),\qquad
        L(0,0)=q^{-2}\sum_{m_1=0} A_m(d)^2.                      \tag{27}
$$

A temporal twist can be moved to the free join. With two free joins the two strips still have the same magnetic twist. Equations (13), (26) and (27) give

$$
 \boxed{\quad
     e^I=q^2\,\frac{W^{(1)}_n
                      \sum_{m_1=0}\mathcal A_m(d)^2}
                    {(\sum_{m_1=0}\mathcal A_m(n))^2}
                       (1+O_q(\epsilon)).\quad}                  \tag{28}
$$

In the denominator all terms are positive. For the sum of squares, (26) gives relative precision for the full sum by Cauchy since it contains the square of the untwisted strip. The factor $q^2$ reflects the shared magnetic label at a cut. In particular (28) retains *all* strengths in the integrated response without applying a low-temperature expansion to a weak bond.

### The interpolation with the joining spins retained

For the actual law at every $\sigma,\tau$, retain the ordinary spatial $SU(q)$ links on the four bounding slices of the two strips and the ordinary joining links $V$ of (24). Project all other links. For counting choose the actual boundary links as their own lifts. Center changes in each strip are relative one-cochains, zero on the two bounding spatial slices. In a strip of $D=d$ slices the integrated center variables number $4V_D-7A_0$. The kernel has size $q^{V_D-2A_0+1}$, from gauges on interior sites and one relative temporal generator. Hence the prefactor per strip is

$$
                       q^{-3V_D+5A_0+1}.                         \tag{29}
$$

Require the two-cochain $v$ to equal $B_m$ on boundary spatial plaquettes, and its difference from $B_m$ to have zero periods on the three cylinders $I_D\times\gamma_j$ for spatial generators $\gamma_j$. These are exactly the relative constraints. One can see sufficiency directly by summing the temporal-spatial components to choose a primitive in temporal gauge starting on the first boundary. On the other boundary the primitive is closed, with its three periods zero by the cylinder condition. A site gauge on the final boundary then kills it there too. The residual kernel is counted by interior gauges and a common boundary-to-boundary center displacement, as above.

Use the finite-range weight below with these boundary labels and selectors in each strip, multiply by (29) twice and by the unmodified two join factors of (24) with their constant action terms. Integrate the remaining Haar variables and take the same $q^{-3}$ twist sum. The result differs from $L(\sigma,\tau)$ by at most $O_q(\epsilon)L(\sigma,\tau)$, also in total variation of the unnormalized projected and retained fields. This is an integrated estimate. In particular $|\operatorname{Cov}(S_1,S_2)-\widehat{\operatorname{Cov}}(S_1,S_2)|\le C_q A_0^2\epsilon$ for the two normalized mixtures, since $|S_j|\le6q A_0$. The integrated error is at most $C_q b^2 A_0^2\epsilon$, an arbitrarily small polynomial order with sufficiently large fixed $r$ under the logarithmic running assumption. For the endpoint formula alone there is no area loss.

### Why the finite-range construction extends

Use [center reconstruction §§12.1–12.3](../center-reconstruction.md) on the face graph of each open strip, with three-cubes only where present and the prescribed boundary values imposed in the relative case. Here are the adjustments needed for boundary faces.

* On a ball of radius $100r^2$ minimize over closed assignments including any prescribed boundary plaquettes. Test the same action threshold $r c_q$ and consistency on half balls. As in that argument, distinct assignments tie only on a Haar null set in the integrated variables. Even at fixed boundary labels any differing plaquette in the relative problem contains a variable interior edge. The original integrated boundary variables can also be used for the orthogonality test. A true assignment obeying the action bound on all balls passes these tests by the common-component exchange. The discrepancy on a half ball has fewer than $r$ faces by the two-assignment action inequality. In the relative problem its restriction to boundary plaquettes is zero, so exchanging a complete component respects the boundary values.
* Every closed discrepancy component of fewer than $r$ faces has trivial periods for sufficiently large transverse sides. Move a spatial period torus, or a relative cylinder over a winding line, to avoid the component. Relative closure and zero boundary values ensure the latter period is unchanged. The good assignments therefore all occur in the short gas, with the stated selectors. The cost of the omitted configurations follows by (25) and a union bound over the strong-plaquette balls. This is where integrating the retained links, rather than conditioning pointwise on them, matters.
* A nonempty polymer now needs only the trivial minimum size one. The bound $S_{\operatorname{supp}\gamma}(v^*)\ge c_q|\gamma|/2$ for a strong polymer is unchanged. If a connected strong union reaches distance $4r^2$ from a starting face, choose polymers at distances $2rj$, $0\le j\le2r$. Their supports are disjoint, lie in the same half ball and cost more than $r c_q$. Thus all strong clusters have bounded size. For weak polymers take $\eta=e^{-b c_q}$ and graph radius $r$ in the conditional disagreement bound (38) of center reconstruction. This still gives uniform local logarithmic error $C_{q,r}e^{-r c_q b}$ per polymer. The positive weight (40) with these choices and the period selectors gives (26) and (29).

These steps require large $b$ only on the strong strip plaquettes, independently of both join strengths. The remaining thin spin layers at order-one stiffness in (24) have been kept with their actual interactions.

## 9. An explicit weak-layer estimate

At fixed neighboring fields, expand each of the $3A_0$ join factors with action $S_e\in[0,2q]$ into two nonnegative terms,

$$
          e^{-\sigma S_e}=e^{-2q\sigma}
                   +\left(e^{-\sigma S_e}-e^{-2q\sigma}\right).
$$

Call the second term occupied. Conditional on all spin variables the occupation indicators are independent, with probabilities bounded by $p_\sigma=1-e^{-2q\sigma}$. They are thus stochastically dominated by the independent bond law of parameter $p_\sigma$, also after integrating those variables. This argument works with arbitrary boundary gauge fields and arbitrary strengths on the other join.

Choose $\sigma_0>0$ with $5p_{\sigma_0}<1$. For $0\le\sigma\le\sigma_0$, the probability of any occupied cycle noncontractible in the spatial torus is at most

$$
          \delta_\sigma\le C A_0(5p_\sigma)^{2n}.
$$

Indeed a winding cycle contains a simple winding cycle of length at least $2n$, and a path count gives at most $6 A_0 5^{j-1}$ candidates at length $j$. For any occupied graph with no such cycle, a flat temporal twist on that join is exact on the graph. Site-center changes of the joining spins remove it from that term. Thus a common part of the expansion accounts for a fraction at least $1-\delta_\sigma$ of the integral at every twist. Moving the entire temporal twist to this join gives

$$
   \frac{Q(e,m;\sigma,\tau)}{Q(0,m;\sigma,\tau)}
      \le \delta_\sigma\qquad (e\ne0).                            \tag{30}
$$

In this formula $Q(e,m;\sigma,\tau)$ means the temporal Fourier projection on the short box with those two join strengths. The terms are nonnegative by the trace of the product of the two positive $R$ operators in each sector. For the upper bound the common part cancels from the nontrivial Fourier sum. The estimate holds even in a rare fixed magnetic sector.

Let $\zeta_\sigma$ be the fraction of $\|R_\sigma\|_2^2$ in $e\ne0$ in (21). For $\sigma\le\sigma_0$ equation (30) gives $\zeta_\sigma\le(q^2-1)\delta_\sigma$. The two orthogonal electric projections in the Hilbert–Schmidt inner product give

$$
      e^{-I(\sigma,b)/2}
         \le\sqrt{(1-\zeta_\sigma)(1-\zeta_b)}
                         +\sqrt{\zeta_\sigma\zeta_b}.             \tag{31}
$$

Thus any surviving positive electric fraction at full strength requires a positive integrated response on the square $[\sigma_0,b]^2$ in the fine limit. This estimate says which part of the sweep must account for such a signal.

For a separate bound on the scalar interaction, restrict the join expansion to forests. Their integrated contribution $F(\sigma)>0$ is independent of the neighboring fields. Successive Haar integrations of leaves give the same one-edge integral, also in the presence of the twist. For independent bonds of parameter $p_\sigma$, the probability of a forest is at least $\prod_\gamma(1-p_\sigma^{|\gamma|})$, with the product over simple cycles. Indeed avoidance events are decreasing, hence positively correlated under an independent product by conditioning one coordinate at a time. Domination gives the same lower bound for the actual forest probability. Since every simple cycle has length at least four, the path count above yields

$$
       0\le\log\frac{L(\sigma,\tau)}
                         {F(\sigma)L(0,\tau)}
                        \le C_{q,\sigma_0} A_0 p_\sigma^4.        \tag{32}
$$

The integral of the connected covariance over $[0,\sigma]\times[\tau_1,\tau_2]$ is bounded in absolute value by the right side, without an absolute value inside the integral. The region $\sigma=o(n^{-3/4})$ therefore contributes negligibly in this sense. This estimate does not control the scalar response at all fixed order-one stiffness. The exact spin representation or the endpoint formula (28) remains necessary there. In particular (30) cannot be interpreted as disappearance of the neutral interaction.

## 10. Direct enlargement of the positive spatial comparison

The lead Codex analysis proposed enlarging $Q_i(0,0)$ directly, using the subtracted entropy in (4) and retaining an equal side during the transverse steps. The finite argument here works backwards for the last, short-axis interpolation. It avoids (2)'s mixed-sector reflection, the classification of fluxes and the fractional trace of §6. Only the domination of each sector by $Q_0(0,0)$ in the chosen orientation and the exact sum (3) are needed.

Throughout write $M=q^2$ and $f=\log Q_1(0,0)$ with axis 1 fixed. At short length $l$ and given other sides let $P$ be $2 f(l)-f(2l)$, changing only axis 0. Put $e=M(\exp(P/2)-1)$, using $e$ in this section only for a scalar. On the regular shape $(l,2l,2l,2l)$ this is precisely $E_q$. Whenever the projected side 1 equals $2l$ the list in (4) still has

$$
      0\le u\le1,\qquad \sum u^2=M,\qquad \sum u=M+e,
$$

even when the two remaining lengths differ. Indeed only exchange of axes 0 and 1 is needed on the doubled geometry. Then $e\ge0$. For $e=h(1-h)$, $h\le1/10$, (7) applies without the group classification. In particular with $D(h)=1-2\log h$,

$$
                     -\sum u^2\log u^2\le h^2 D(h).              \tag{33}
$$

For the high levels use $-z\log z\le1-z$, for the low ones $u\log(1/u)\le h\log(1/h)$ and $\sum_{\rm low}u\le h$. Exactly one high level is neutral, by $\sum_{\rm neutral}u^2=1$ and (7). Zero terms use the continuous convention.

### Three transverse enlargements in a specified order

Enlarge axes $2,3,1$ in that order from $2l$ to $2l+2$, holding the short length fixed. Let $\xi=1/l$ and $v=1+\xi$. For the axis being enlarged let $b_s$ be $v$ times the old $f$ minus the new $f$ at short side $s=l,2l$. The pressure after the step is

$$
                   P_+=vP-2b_l+b_{2l}.
$$

For axis 2 or 3 the trace as a function of its own length is $M^{-1}\sum_j\Lambda_j^{2l}$ at the old length by (3), in that new orientation. Each $\Lambda_j^{2l}$ is at most the ordinary neutral trace in that orientation. The old length equals that of the projected axis 1, so the latter trace equals $e^f$ exactly. Thus $M^{-1}\sum_j\Lambda_j^{2lv}\le e^{vf}$ and $b_l\ge0$. On increasing axis 1 itself the neutral weights are one and $b_l\ge0$ directly.

For the first two steps the old doubled geometry is invariant under exchange of the enlarged axis and 0, with 1 fixed. Its normalized list of powers along the enlarged axis therefore gives $b_{2l}=-\log(M^{-1}\sum u^{2v})$. For axis 1 the old doubled geometry has axes 0 and 1 equal. Interchanging them identifies the powers with the **neutral subset** of the old list, giving $b_{2l}=-\log\sum_{\rm neutral} u^{2v}$. These identifications can also be made using equality of the integer moment sequences. In all three cases convexity and (33) give

$$
          P_+\le (1+\xi)P+\xi\,\frac{\gamma}{M} h^2D(h),\qquad
           \gamma=1,1,M\quad\text{respectively}.                 \tag{34}
$$

This is where subtracting $2\log q$ without verifying the orientation could give an incorrect estimate.

Fix $0<H\le1/10$, $E_H=H(1-H)$, $a_H=H D(H)/(2(1-H))$ and $b_H=E_H/M+H^2D(H)/2$. For $0<e\le E_H$, whenever $e_+>0$ the increase of $\log e$ in (34) is at most

$$
              \xi \exp(\xi b_H)(1+E_H/M)(1+\gamma a_H).
                                                                    \tag{35}
$$

Indeed use $e_+-e=(M+e)(\exp[(P_+-P)/2]-1)$, $P/2\le e/M$ and the monotonicity of $hD(h)/(1-h)$ on this range. The first two resulting costs are nonnegative by the equal-axis argument. For the third, nonnegativity follows from the backward step below, even though side 1 has just changed.

### Backwards on the last short step

All transverse sides now equal $2l+2$. Use the normalized list $u$ on the **final** shape at short length $l+1$ and write $e,h,P$ for that final shape in this paragraph. Put $\alpha=l/(l+1)$, $\eta=1-\alpha$. The cost just before the last short increase is

$$
       P_{\rm b}=2\log(M^{-1}\sum u^\alpha)
                               -\log(M^{-1}\sum u^{2\alpha}).
$$

Since $u^\alpha\ge u$ and $2\alpha$ lies between 1 and 2, log convexity gives $P_{\rm b}\ge (2\alpha-1)P\ge0$. In particular the final cost is small if the preceding one is small, before using any high-level description of the final shape.

Now suppose $0<h\le H$. The crucial gain comes from the low levels,

$$
  \sum u^\alpha\ge M+e h^{-\eta},\qquad
       \sum u^{2\alpha}\le M+\eta h^{2\alpha}D(h).                \tag{36}
$$

Indeed the low levels have sum at least $e$ since there are $M$ high ones of size at most one. For the second estimate, on the high levels use $z^\alpha-z\le\eta(1-z)$ at $z=u^2$. The total is at most $\eta h^2$. On the low ones $u^{2\alpha}-u^2\le2\eta u^{2\alpha}\log(1/u)$, and $x^{2\alpha-1}\log(1/x)$ is increasing up to $H$ for $\alpha\ge3/4$. The low sum is at most $2\eta h^{2\alpha}\log(1/h)$.

Let $e_{\rm b}=M(\exp(P_{\rm b}/2)-1)$. Taking the square root in the denominator of (36) by $\sqrt{1+x}\le1+x/2$ gives the relative estimate

$$
    \boxed{\quad e_{\rm b}\ge
       e h^{-\eta}
       \frac{1-\eta\, h^\alpha D(h)/(2(1-h))}
            {1+\eta\, h^{2\alpha}D(h)/(2M)}.\quad}                \tag{37}
$$

In particular there is no additive mesh error when $e$ is exponentially small. The factor $h^\alpha$ in the numerator is what remains after dividing the uncertainty in the squared norm by $e h^{-\eta}$. Both error factors increase with $h$ on this range. Write $a_{\alpha,H}=H^\alpha D(H)/(2(1-H))$, $c_{\alpha,H}=H^{2\alpha}D(H)/(2M)$. For sufficiently large $l$, taking logarithms yields

$$
 \log e\le(1+\xi)\log e_{\rm b}
       +\xi\left[\frac{a_{\alpha,H}}{1-\eta a_{\alpha,H}}
                       +c_{\alpha,H}-\log(1-H)\right].             \tag{38}
$$

Here $\log h=\log e-\log(1-h)$, and $\eta/\alpha=\xi$ exactly.

### A closed uniform estimate

Define

$$
 \mathcal C(H)=(1+E_H/M)[3+(M+2)a_H]+a_H
                  +\frac{H^2 D(H)}{2M}-\log(1-H).
$$

Take $E_0<E_H$ and $\mathcal C(H)<c_*<-\log E_0$. For all sufficiently large $n$, if the starting $e_n\le E_0$ then

$$
                e_l\le e^{-c_*}
                      \exp[-(-\log E_0-c_*)l/n]\quad(l\ge n).     \tag{39}
$$

Indeed the three bounds (34) and $P_{\rm b}\ge(2\alpha-1)P_{\rm final}$ first keep all intermediate values and the next step below $E_H$ uniformly from $e_l\le E_0$. Then combine (35) and (38). The coefficient of $1/l$ in the resulting upper increment over $(1+1/l)\log e_l$ tends uniformly to $\mathcal C(H)$. Thus $\log e_{l+1}+c_*\le(1+1/l)(\log e_l+c_*)$, preserving the starting bound. A zero cost stays zero by (34) and the backwards nonnegativity bound. Finally the Perron-normalized neutral excited trace at length $l$ is at most $h_l/(1-h_l)\le e_l/(1-H)^2$ by the one high neutral level and (7).

For $q=3$, $H=1/64$, we have $4<\log64<25/6$ by the series $\log2=2\sum_{j\ge0}3^{-2j-1}/(2j+1)$. In fact $\log64>112/27$ by the first two terms. Consequently $a_H<2/27$, $-\log(1-H)\le1/63$ and

$$
  \mathcal C(H)<(1+1/576)(3+22/27)+2/27+1/7000+1/63
                <112/27-1/5 .
$$

By continuity take $H$ slightly larger and $E_0$ slightly above $63/4096$. Thus an ordered lower limit $E_3\le63/4096$ suffices for neutral exponential suppression at rate $1/(5T)$, and for the physical conclusion under [neutral bridge §3](../neutral-bridge.md). The logarithmic response condition $I\le\log(1+7/4096)$ in the same limits would suffice by (22). Both smallness estimates on the actual physical family remain open.

## 11. Uniform bank moments, also at high joining strength

Write $A=A_0=(2n)^3$, $D_G=q^2-1$, $S(X)=q-\operatorname{ReTr}X=\tfrac12\|X-I\|_{\rm HS}^2$. The notation $J_\sigma(X,Y)$ here denotes the spin integral (24) with its constant action term included and **without** the spatial half-weights. Take $b\ge1$ on a running physical tail with $b=O(\log n)$. The following comparisons are uniform in $0\le\sigma,\tau\le b$.

First consider a free end. The lead Codex analysis observed that deleting the entire spatial action of the end yields a better factor than deleting a band. Put $z_b=\int e^{-bS(U)}dU\asymp (1+b)^{-D_G/2}$ by the quadratic minimum and compactness. With $A_0(j)$ denoting the untwisted free integral on $j$ slices, log convexity gives

$$
     \frac{A_0(j)}{A_0(j-1)}\ge\frac{A_0(2)}{A_0(1)}
                \ge e^{-CA}(1+b)^{-3A D_G/2}.                    \tag{40}
$$

In the two-slice integral fix a spanning tree and restrict its $5A+1$ remaining links to balls of radius $(1+b)^{-1/2}$ at the identity. In the one-slice upper bound keep $2A-O(n^2)$ ordinary plaquettes on a spatial cube with its wrapping bonds omitted. To see the count and independence, for each positive $j$-link with some earlier coordinate $x_i>0$, $i<j$, choose the plaquette based at $x-\hat i$ in plane $ij$, taking a single such $i$. Integrate these $j$-links by decreasing $j$, then decreasing sum of earlier coordinates. Each retained plaquette gives exactly $z_b$. The remaining $O(n^2\log(1+b))$ correction fits in $CA$. This proves (40).

The entire spatial end deletion costs $z_b^{3A} A_0(j-1)/A_0(j)\le e^{CA}$ by integrating its now free links in the remaining kinetic factors. Spatial chessboard consequently gives

$$
                E_{\rm open}\exp(bS_p)\le C                      \tag{41}
$$

for any spatial plaquette on either bank of an untwisted free strip of length at least two. In particular with probability at least $3/4$ both ends have $\sum_p S_p\le C_0 A/b$ each, for a sufficiently large fixed $C_0$.

### Covering the typical banks

Fix the spatial gauge along a spanning tree, leaving $2A+1$ product-Haar coordinates. The set with spatial action at most $C_0 A/b$ has a covering by $\exp(CA)$ balls in maximum link distance with radius $(1+b)^{-1/2}$. Indeed a disjoint packing with half the radius has volume per ball at least $e^{-CA}(1+b)^{-(2A+1)D_G/2}$. Every such ball remains within action $C_1 A/b$, by the plaquette triangle inequality in Hilbert–Schmidt distance. This enlarged set has volume at most $e^{C_1 A}A_0(1)$ in the gauge-fixed product measure. Use the same one-slice upper bound as in (40). This proves the covering estimate. A measurable partition subordinate to the covering can be chosen by the first containing cell.

For arbitrary banks, dropping all but a spanning tree of the spin interactions gives

$$
            J_\sigma(X,Y)\le z_\sigma^{A-1}
                           \le e^{CA}\chi_\sigma,\qquad
                   \chi_\sigma=(1+\sigma)^{-A D_G/2}.
$$

For banks in a common cell, with no twist on that join, the converse $J_\sigma(X,Y)\ge e^{-CA}\chi_\sigma$ follows by restricting all spins in those gauges to balls of radius $(1+\sigma)^{-1/2}$ about the identity. The energy per edge times $\sigma$ is then bounded since $\sigma\le b$.

Under two independent identical free strips, reverse the second one. The probability that both pairs of endpoints to be joined fall in common cells is at least $e^{-CA}$ by Cauchy applied to the masses of the ordered pairs of cells. Their sum is at least $3/4$. Thus the untwisted partition function obeys

$$
         e^{-CA}\le
          \frac{Z_{\sigma,\tau}(0,0)}
                   {A_0(d)^2\,\chi_\sigma\chi_\tau}
                    \le e^{CA}.                                  \tag{42}
$$

For a single joining layer the same comparison to $A_0(n)\chi_\sigma$ follows by applying Cauchy to the vectors $T_0^{(n-1)/2}(g\,\mathbf1_{\rm cell})$. Indeed their squared norms sum to the same-cell contribution and the squared norm of their sum is at least $3A_0(n)/4$.

### Cancellation in the replicated deletion bound

In the spatial replication proving (25) take just an end plaquette. After removing the twists by spatial reflection the deleted copies remain on the same bank. In the replicated numerator delete that whole spatial bank and use the uniform upper bounds on both $J$ factors. The extra cost on the remaining free strips is at most $e^{CA}$ by (40). In the denominator use (42). The $\chi_\sigma\chi_\tau$ factors cancel, including at the two endpoints. The spatial root therefore gives

$$
        \boxed{\quad
       E_{L(\sigma,\tau)} e^{b S_p}\le C,\qquad
       E_{L(\sigma,\tau)} S_p^j\le C j!\, b^{-j}
            \quad\text{for all spatial bank plaquettes}.\quad}   \tag{43}
$$

Here $S_p$ is the twist-corrected action and $j$ is a positive integer. The same holds in the untwisted law. A single joining layer has an analogous bound. Also $E\exp(\sigma S_p/2)\le C$ at a plaquette on the join itself. For the latter, replicate the halving of its coefficient in a single spatial cell decomposition. One can decrease all join strengths in that cell to half their value before dissemination. The resulting ratio is bounded by (42) at $\sigma/2$ and $\sigma$ with $\chi_{\sigma/2}/\chi_\sigma\le2^{A D_G/2}$. The case $\sigma=0$ is immediate.

## 12. Comparing a whole joining layer to its flat spin integral

The lead Codex analysis suggested dividing the join by $J_\sigma(I,I)$. Here is a bound uniform in the other joining strength and permitting $\sigma$ to grow. Set $\delta=(1+\sigma)/(1+b)$. On the running tail of §11,

$$
  \boxed{\quad
     0\le \log\frac{J_\sigma(I,I)L(0,\tau)}{L(\sigma,\tau)}
      \le C A\ \delta^{1/3}\big(1+\log(1/\delta)\big)^{2/3}.
      \quad}                                                    \tag{44}
$$

This gives a subextensive error for every $\sigma=o(b)$, including order-one joining stiffness. For the connected integral over $[0,\sigma]\times[\tau_1,\tau_2]$ the upper bound applies in absolute value since the flat term cancels. The estimate is per spatial area. Its absolute error still exceeds the scale required by (22).

The first inequality holds for the full spin integral, by spatial Schatten Hölder. Along one spatial coordinate let $M_j$ be multiplication by the within-plane spin interactions and $F$ the product of the ordinary crossing convolutions with kernel $e^{-\sigma S(UV^\dagger)}$. Each actual crossing kernel is $F U_j$, where $U_j$ is a product of left and right group translations determined by the two banks. These commute with the positive $F$ by centrality. Thus for period $s=2n$,

$$
  J_\sigma(X,Y)=\operatorname{Tr}\prod_{j=1}^s
       [(F^{1/2}M_jF^{1/2}) U_j]
       \le\prod_{j=1}^s
         \big[\operatorname{Tr}(F^{1/2}M_jF^{1/2})^s\big]^{1/s}.
$$

Each factor repeats one plane with both crossing backgrounds removed. Repeat in the other two spatial axes to obtain $J_\sigma(I,I)$. A temporal twist can be absorbed in one of the boundary fields. It is the entire spin integral that is compared here. At fixed edge representations, orienting a bipartite graph from even to odd gives a contraction $\operatorname{Tr}(P_{\rm even}X P_{\rm odd}Y^\dagger)$ with the two vertex-invariant projections generally acting on different partitions of the edge spaces.

### Lower bound via typical banks and nested spatial trees

It suffices for the lower comparison on $L(\sigma,\tau)$ to keep the untwisted term. In $L(0,\tau)$ all terms are bounded by the untwisted one by spatial reflection, with only a rank-dependent finite loss. With $\sigma=0$ the two outer ends have joint density proportional to

$$
      g(X)\,[T_0^{d-1}K_\tau T_0^{d-1}](X,Y)\,g(Y).
$$

The bracketed kernel is positive semidefinite. Both endpoints have spatial action at most $C_0 A/b$ with joint probability at least $3/4$ by (43). In any partition of these typical banks into $K$ cells, Cauchy applied to the square root of the bracketed operator gives probability at least $3/(4K)$ of a common cell.

Take a block scale $L_*\ge1$, much less than $n$. Recursively bisect the spatial cube in each coordinate, with rounded integer splits, down to blocks with sides comparable to $L_*$. In each such bottom block choose an axial tree gauge. Gauge all 1-links in the block to the identity, the 2-links in one chosen 1-plane, and the 3-links in a line in that plane. Choose the 1-plane with minimum sum of $23$ plaquette actions. With $X$ denoting a typical boundary field,

$$
         \sum_{\text{bottom internal edges}} S(X_e)
                               \le C L_*^2 A/b .                  \tag{45}
$$

In fact the variations of a 2-link or 3-link from the selected plane are bounded in norm by the sum of the $12$ or $13$ plaquette distances along the intervening parallel lines. Squaring and summing costs $C L_*^2$ times the corresponding plaquette actions. On the plane the remaining variations of the 3-links from the line are controlled in exactly this way by its $23$ plaquettes. Repetition in the first direction costs at most $C L_*$ and the minimizing-plane choice saves the same factor.

Connect these trees at each coarser scale by a tree of neighboring child blocks. Gauging the added tree edges to identity needs only constant site rotations on each child, preserving (45). Thus the gauge is a tree gauge in each larger block as well. Choose a deterministic rule to resolve ties. Assign every other edge to the smallest parent block containing it, with torus wraps in a last group of scale comparable to $2n$. At any scale $r\gtrsim L_*$ there are at most $CA/r$ such edges, and

$$
                  \sum_{\text{scale }r} S(X_e)\le C A r^{15}/b.   \tag{46}
$$

Indeed the tree path closing the edge in its block has length at most $C r^3$. By interchanging adjacent coordinate steps and canceling inverse steps one can fill the loop in the block with at most $C r^6$ plaquette occurrences. One may first collect all steps in the first coordinate, preserving their order, and then do the same for the second. All intermediate paths stay inside the coordinate box. The plaquette triangle inequality bounds the loop action by $C r^{12}$ times the sum of plaquette actions in the block, even with repetitions. Summing over at most $Cr^3$ edges per block gives (46). At the final torus wraps use the bound $2q$ per edge and $b=O(\log n)$.

On each of these coarser groups partition the edge matrices into cells of diameter $C/\sqrt b$ per edge. By (46) the common refinement needs at most

$$
               \log K\le C A\,\frac{1+\log L_*}{L_*}.             \tag{47}
$$

For details, on $m$ edges at scale $r$ the vectors of real matrix entries relative to identity, multiplied by $\sqrt b$, have Euclidean norm at most $C\sqrt{A r^{15}}$. A unit grid in dimension $2q^2m$ has at most $[C(1+\sqrt{A r^{15}/m})]^{2q^2m}$ cells meeting that ball, by enclosing these cells in the ball enlarged by their diameters and using the elementary volume bound on a Euclidean ball. At $m\le CA/r$ the logarithm is at most $C(A/r)\log(2r)$. This follows also by writing $m=(A/r)t$ and bounding $t|\log t|$ for bounded $t$. Sum the geometric scales. No counting of tree choices is necessary since these are cells of the gauged matrices themselves.

### Controlling the spin integration on a common cell

Use the normalized ideal spin law with all spatial links the identity. Its density on $SU(q)^A$ is a positive definite function. Each $\operatorname{Tr}(V_xV_y^\dagger)$ is a matrix coefficient of the product representation on the two indicated sites with the identity vector in the matrix space. Taking the real part, exponentiating by a nonnegative coefficient and multiplying the bonds preserve positive definiteness.

For every endpoint of a scale-$r$ edge require $\sqrt{S(V_x)}\le r^{-8}$, choosing the smallest radius at shared endpoints. The ideal law of this event $\mathcal B$ is at least

$$
          \mathbb P_{\rm ideal}(\mathcal B)
              \ge\exp[-C A(1+\log L_*)/L_*].                    \tag{48}
$$

In fact the indicator of each radius-$\rho$ ball dominates the nonnegative convolution of the half-radius ball indicator with its inverse divided by the volume of the half-radius ball. This bump is positive definite, bounded by one, and has Haar mean the half-radius volume. The integral of the product of the bumps against the ideal law is at least the product of these means. For instance subtract the trivial component of the positive definite density and use nonnegativity of its quadratic form on the product of the half-ball indicators. The logarithmic cost is at most $C\sum_r (A/r)\log(2r)$ as in (47).

The ideal law conditional on $\mathcal B$ is invariant under common conjugation and complex conjugation. For a bond with spins $V,W$ its expectations of $V^\dagger W$ and $WV^\dagger$ are consequently the same real scalar $z I$, $z\le1$. Expand the action by writing

$$
       VX-YW=(V-W)+V(X-I)-(Y-I)W .
$$

The expected cross term in the squared norm divided by two is $-(1-z)[S(X)+S(Y)]\le0$. Hence the expected change from the ideal action is at most

$$
          \tfrac12 E_{\mathcal B}\|V(X-I)-(Y-I)W\|_{\rm HS}^2 .
$$

For a bottom internal edge this is bounded by $C[S(X)+S(Y)]$. For a scale-$r$ edge the bound is

$$
          C\{ S(XY^\dagger)+r^{-16}[S(X)+S(Y)]\}.
$$

Indeed expand about $V=W=I$ in the last squared norm and use the two pinning radii. On a common cell $S(XY^\dagger)\le C/b$ on each such edge. Equations (45) and (46) now bound the sum of expected action changes by $C A (L_*^2+1/L_*)/b$. Restrict the spin integral to $\mathcal B$ and apply Jensen there. Together with (47), (48) and the probability of a common cell, this gives

$$
    \log\frac{J_\sigma(I,I)L(0,\tau)}{L(\sigma,\tau)}
      \le C + C A\left[\frac{1+\log L_*}{L_*}
                                 +\frac{\sigma L_*^2}{b}\right].
$$

Take $L_*$ comparable to $[\delta^{-1}(1+\log(1/\delta))]^{1/3}$ to obtain (44). The running assumption guarantees that this scale fits inside the spatial torus. This reasoning estimates the interacting spin pressure even away from the convergent small-strength expansion. It leaves open whether the cross response at fixed order-one stiffness can carry a finite part of (20).

## 13. A spin estimate at arbitrary stiffness

The upper comparison in §12 can be sharpened by retaining the spatially constant spin orientation and controlling the nonconstant spin directions by an infrared estimate. Write

$$
     F_\sigma(X,Y)=\log[J_\sigma(I,I)/J_\sigma(X,Y)] .
$$

For any choice of gauges of $X$ and $Y$, and any $\sigma\ge0$,

$$
  0\le F_\sigma(X,Y)\le C\log(2+\sigma)
     + C\sum_e\left[(1+\sigma)S(X_eY_e^\dagger)
                           +S(X_e)+S(Y_e)\right].                 \tag{49}
$$

This distinguishes a mismatch of the two boundary gauge orbits from the cost of the common background. The latter has no factor of the stiffness.

### Infrared bound for the ideal three-dimensional spin law

View $V_x\in SU(q)$ as a real matrix vector with Hilbert–Schmidt metric. For arbitrary vectors $h_x$ in the same ambient space put

$$
       Z(h)=\int\exp\left[-\frac{\sigma}{2}
                    \sum_{xy}\|(V_x-h_x)-(V_y-h_y)\|^2\right]dV .
$$

Then $Z(h)\le Z(0)$. For a direct proof slice in one spatial direction. The Gaussian crossing kernel on vectors of an entire plane is positive definite, by its elementary Fourier representation. Denote by $\Psi(v)$ its unit feature vector. The integral is the trace of the product over planes of the positive operators

$$
     \int |\Psi(V-h)\rangle\langle\Psi(V-h)|
              \times\text{(within-plane shifted weights)}\,dV .
$$

Each plane operator is trace class. Schatten Hölder replaces each factor in the product by its repetition around the circle. The upper bound is the geometric mean of the repeated-plane partition functions. Applying this successively in the other two directions makes $h$ constant, which removes it.

Differentiate twice in a common scalar multiplying $h$. Then

$$
       E_{\rm ideal}\left(\sum_{xy}
                 (V_x-V_y)\cdot(h_x-h_y)\right)^2
                  \le \sigma^{-1}\sum_{xy}\|h_x-h_y\|^2 .
$$

For each matrix coordinate solve the graph Poisson equation with source $\delta_x-\delta_y$. Its energy is the effective resistance, bounded on the three-torus independently of the period $s=2n$. Indeed the Fourier bound is $C s^{-3}\sum_{0<|k|\lesssim s}s^2/|k|^2\le C$ in centered period representatives, by counting integer shells. Hence

$$
         E_{\rm ideal}\|V_x-V_y\|^2\le C_q/\sigma.                \tag{50}
$$

No such size-independent resistance estimate was used for two-dimensional spins.

Condition one spin $V_o$ to lie within distance $(1+\sigma)^{-1/2}$ of the identity. Its Haar cost in the logarithm is at most $C\log(2+\sigma)$. Under common left multiplication the relative configuration $V_o^\dagger V_x$ is unchanged, so (50) and the trivial compact bound give $E\|V_x-I\|^2\le C/(1+\sigma)$ under this condition. The conditioned law is still invariant under simultaneous conjugation and complex conjugation. Thus the cross term calculation of §12 applies. In the remaining square use

$$
           V(X-I)-(Y-I)W
             =(X-Y)+(V-I)(X-I)-(Y-I)(W-I).
$$

The expectation of its squared norm is bounded by $C[S(XY^\dagger)+(S(X)+S(Y))/(1+\sigma)]$. Jensen proves (49).

### Global gauge control by random frames

For a spatial field $X$ write $\mathcal S(X)=\sum_p S(X_p)$. For $1\le r\ll n$ use blocks of side comparable to $r$, enlarged by a fixed factor with bounded overlap. Choose real nonnegative Lipschitz cutoffs $\phi_i$ supported in the corresponding enlarged blocks, with $\sum_i\phi_i^2=1$ and neighboring variation at most $C/r$. For instance take piecewise linear tents at a regular grid of centers with rounded spacings, normalized in squared sum. Choose local frames $g_i(x)\in SU(q)$ as in (45) so that

$$
       \sum_i\sum_{xy\ \mathrm{in\ block}\ i}
          \|X_{xy}g_i(y)-g_i(x)\|^2\le C r^2\mathcal S(X).
$$

Take independent standard complex Gaussian $q$ by $q-1$ matrices $G_i$. Set $B_x=\sum_i\phi_i(x)g_i(x)G_i$. Each marginal is standard Gaussian. Let $\Pi(B)$ be the unitary frame from the thin polar factor $B(B^\dagger B)^{-1/2}$, completed by its unique last column of determinant one. This is equivariant under left $SU(q)$ and defined almost surely. For full column rank inputs,

$$
    \|\Pi(B)-\Pi(B')\|\le
           C\|B-B'\|\,[s_{\min}(B)^{-1}+s_{\min}(B')^{-1}].
                                                                    \tag{51}
$$

Indeed the polar frame $U$ maximizes $\operatorname{ReTr}U^\dagger B$. Replacing it by a frame $U'$ loses at least $s_{\min}(B)\|U-U'\|^2/2$, by expanding against $(B^\dagger B)^{1/2}$. Add the reverse inequality for $B'$. The completing column consists of bounded minors of the first $q-1$ columns. A standard Gaussian here has $\Pr(s_{\min}<t)\le C_q t^4$ for $0<t<1$. If a unit coefficient vector gives norm below $t$, some column is within $\sqrt{q-1}\,t$ of the span of the others. Conditional on the other columns the remaining complex codimension is at least two.

Put $G(x)=\Pi(B_x)$. Apply (51) to $B_x,X_{xy}B_y$. Hölder with exponents $3/2,3$ on the squared inverse singular values and the squared Gaussian difference uses only finite inverse third moments. Thus, for any deterministic set $\mathcal E$ of edges,

$$
 E\sum_{xy\in\mathcal E} S(G(x)^\dagger X_{xy}G(y))
       \le C\left[|\mathcal E|/r^2+r^2\mathcal S(X)\right].        \tag{52}
$$

In detail the second moment of the Gaussian difference is a constant times $\sum_i\|\phi_i(x)g_i(x)-\phi_i(y)X_{xy}g_i(y)\|^2$. The cutoff derivatives give the first term and the local frame errors the second. The sixth moment is bounded by a constant times the cube of that second moment.

For $\mathcal S(X)\le C_0 A/b$ choose $r\asymp b^{1/4}$, obtaining a deterministic gauge with $\sum_e S(X_e^G)\le C A/\sqrt b$ by averaging. In particular

$$
         F_\sigma(X,X)\le C\log(2+b)+C A/\sqrt b
                              \qquad(0\le\sigma\le b).            \tag{53}
$$

The Gaussian variables here and below are only an analytical existence argument and change no Wilson measure.

## 14. Covering the boundary gauge orbits at a coarser scale

Here is a quantitative improvement on the covering in §11. Keep $A=(2n)^3$, $b=O(\log n)$, and fix $C_0$. For $1\le r\le b^{1/5}$ one can partition

$$
          \mathcal U=\{X:\mathcal S(X)\le C_0 A/b\}
$$

into at most $\exp(CA/r^3)$ measurable cells so that

$$
     X,Y\text{ in the same cell}\quad\Longrightarrow\quad
     \inf_{g}\sum_{xy}\|g(x)^\dagger X_{xy}g(y)-Y_{xy}\|^2
                         \le C A r^2/b.                          \tag{54}
$$

All constants here are independent of $n,b,r$ on the stated tail. For $r$ below a fixed large constant use the covering of §11. We give the construction for larger $r$.

### Coarse transition data

Choose coarse centers on a three-torus of mesh between $r$ and $2r$, dividing each period into nearly equal integer parts. Let $B_i$ be an enlarged coordinate box about each center, of radii three times the mesh rounded up, so each elementary coarse cube with its unit collar lies inside all eight corresponding $B_i$. The overlap is bounded. Use nonnegative piecewise multilinear tent weights $\psi_i(x)$ summing to one on sites and with nearest-neighbor variation at most $C/r$. On any given fine edge the weights at its two ends can be taken from the vertices of a common closed coarse cube, since the mesh planes are integral.

Choose local gauges $g_i$ on $B_i$ by (45), and write $C_{ij}(x)=g_i(x)^\dagger g_j(x)$ on overlaps. On any nearest-neighbor coarse pair the sum of squared nearest-neighbor differences of $C_{ij}$ on the rectangular overlap is bounded by the local frame errors of the two gauges. This follows by inserting $X_{xy}$ into both factors. The elementary box Poincaré inequality now gives a constant $R_{ij}\in SU(q)$ such that

$$
       \sum_{\langle i,j\rangle}\sum_{x\in B_i\cap B_j}
           \|C_{ij}(x)-R_{ij}\|^2\le C r^4\mathcal S(X).
                                                                    \tag{55}
$$

One can take the value at a site minimizing this squared sum and use the inverse on reversal. For the box inequality, average the squared difference of two sites and change the three coordinates successively, bounding each line difference by its length times the sum of squared steps. This costs $C r^2$ times the squared gradient sum. Every plaquette of the coarse link field $R$ has a common overlap of volume at least $c r^3$ where the pointwise product of the four $C$'s is identity. Average the plaquette triangle inequality there to obtain

$$
                       \mathcal S(R)\le C r\mathcal S(X).
$$

Write $A_c\asymp A/r^3$ for the number of coarse sites and $b_c=b/r^4$. Thus $\mathcal S(R)\le C A_c/b_c$. The tree covering from §11 applies to the coarse torus at $b_c$, with $\log(1+b_c)$ bounded by a constant times the coarse side length. Change the local frames by right constant rotations on each block to implement that coarse tree gauge. It preserves (55) and the local frame errors. Partition according to that covering of the coarse $R$'s, with cell diameter $C/\sqrt{b_c}$ per edge and at most $\exp(C A_c)$ cells.

For two fields $X,Y$ in one cell let $g_i,h_i$ be their resulting gauges and put $U_i(x)=g_i(x)h_i(x)^\dagger$. On a common overlap the norm of $U_i-U_j$ equals the difference norm of the transitions of the two gauges. For neighbors (55) and the cell diameter therefore give

$$
           \sum_{\langle i,j\rangle}\sum_{x\in B_i\cap B_j}
                      \|U_i(x)-U_j(x)\|^2\le C A r^4/b .
$$

For two vertices of a common coarse cube the same estimate, summed over these cubes on their common interior and unit collars, follows by paths of at most three coarse edges and bounded multiplicity.

Let $U(x)=\sum_i\psi_i(x)U_i(x)$, a matrix of operator norm at most one. The preceding estimates imply

$$
 \begin{split}
   \sum_x {\rm dist}(U(x),SU(q))^2&\le C A r^4/b,\\
   \sum_{xy}\|X_{xy} U(y)-U(x)Y_{xy}\|^2&\le C A r^2/b .          \tag{56}
 \end{split}
$$

For the first compare to one participating $U_i(x)$. For the second, the local errors of $U_i$ are bounded by those of $g_i,h_i$. In the terms differentiating $\psi_i$ subtract a common $U_j$ because the sum of weight differences is zero, then use the overlap bound and the factor $C/r$ on the weight difference.

### Restoring the group values

It matters that the first bound of (56) has an extra $r^2$. Rounding independently at all sites by that bound alone would lose the scale in (54).

Use the following random map $\mathcal R$ on matrices of operator norm at most one. Near $SU(q)$ take the unitary polar factor with its determinant removed by the principal $q$-th root. On a sufficiently small fixed neighborhood this defines a Lipschitz projection $P$ equivariant under independent left and right $SU(q)$ actions. Let $\theta(Z)$ be a Lipschitz function of distance to the group, zero up to distance $\epsilon_0$ and one beyond $2\epsilon_0$, staying within this neighborhood until reaching one. With one common $q$ by $q-1$ standard complex Gaussian matrix $G$ set

$$
     \mathcal R(Z)=\Pi\left((1-\theta(Z))P(Z)_{\rm first}
                                           +\theta(Z)G\right),
$$

where the submatrix denotes the first $q-1$ columns and the first term is zero off the neighborhood. Then $\mathcal R=P$ on the inner neighborhood, and

$$
               E_G\|\mathcal R(Z)-\mathcal R(Z')\|^2
                                    \le C\|Z-Z'\|^2.              \tag{57}
$$

Indeed the first and scalar coefficients in this random interpolation are Lipschitz. Its inputs to $\Pi$ have uniformly bounded inverse third moments of the least singular value. For $\theta\ge1/4$ this follows by the column-distance proof of (51), which permits a deterministic mean. For $0<\theta<1/4$, a least singular value below $t<1/4$ requires $\|\theta G\|\ge1/2$. On this event the Gaussian density is bounded by $C\exp(-c/\theta^2)$ times that of a Gaussian of twice the variance. The same column argument for this latter law gives an upper probability $C(t/\theta)^4$, absorbing the power of $\theta^{-1}$ into the exponential. The case $\theta=0$ is deterministic. Equation (57) follows by (51) and Hölder as in (52).

Call a site bad when $\operatorname{dist}(U(x),SU(q))>\epsilon_0$. The deterministic set $\mathcal E$ of edges incident on a bad site has size at most $C A r^4/b$. Apply (52) at the current scale $r$ separately to $X,Y$ on this set and choose gauges $G_X,G_Y$ with

$$
             \sum_{\mathcal E}\big[S(X_e^{G_X})+S(Y_e^{G_Y})\big]
                                  \le C A r^2/b.                 \tag{58}
$$

Write $Z(x)=G_X(x)^\dagger U(x)G_Y(x)$ and use one common realization of $\mathcal R$ at all sites. On edges outside $\mathcal E$, equivariance and Lipschitz continuity of $P$ control the rounded covariant gradient by the unrounded covariant gradient in (56). On edges of $\mathcal E$ the ordinary difference of $Z$ is bounded by that covariant difference plus the two gauged link distances to the identity. Apply (57) to ordinary differences and then insert the gauged links again, using (58). The expected total squared covariant gradient after rounding is at most $C A r^2/b$. Undo the two gauges to obtain an $SU(q)$-valued relative map with this cost. This proves (54) by averaging. The partition itself used only deterministic coarse labels.

### A consequence for all strengths

In a common cell use (54) and a simultaneous change of gauges putting $Y$ in the global gauge from (52) at scale $b^{1/4}$. Then

$$
         \sum_e S(X_eY_e^\dagger)\le C A r^2/b,\qquad
           \sum_e[S(X_e)+S(Y_e)]\le C A (b^{-1/2}+r^2/b).
$$

Insert these bounds into (49) and use the $(3/4)\exp(-CA/r^3)$ lower probability of a common cell in the proof of (44). Taking $r$ comparable to $\delta^{-1/5}$, bounded by $b^{1/5}$ after rounding down if necessary, proves

$$
 \boxed{\quad
 0\le \log\frac{J_\sigma(I,I)L(0,\tau)}{L(\sigma,\tau)}
      \le C A\left[\left(\frac{1+\sigma}{1+b}\right)^{3/5}
                                       +b^{-1/2}\right].\quad}   \tag{59}
$$

This strengthens (44). In particular all strengths with $\sigma/b\to0$ have a vanishing normalized error per spatial site. At $\sigma$ comparable to $b$ the error remains of order the spatial volume. There is no claim of an absolute small error in the integrated connected response.

## 15. A spatial maximum at flat boundaries

There is a simpler way to obtain the coarse exponential factors needed in §11, also useful for rank-one reference calculations. In the untwisted free strip of $D\ge2$ slices let $B_D(X,Y)$ be the Wilson integral with the spatial links on both bounding slices fixed and their spatial action terms omitted. Thus

$$
          A_0(D)=\int e^{-b\mathcal S(X)-b\mathcal S(Y)}
                             B_D(X,Y)\,dX\,dY .
$$

For arbitrary banks one has

$$
  e^{-Cb\sum_e[S(X_e)+S(Y_e)]}
       \le \frac{B_D(X,Y)}{B_D(I,I)}\le1.                       \tag{60}
$$

This remains true with any fixed temporal kinetic strengths in $[0,b]$ depending on the temporal layer only.

For the upper bound slice along a spatial axis. The dynamical tangential variables on each plane are the temporal links and all tangential spatial links at interior times. Their crossing operator $F$ before gauge integration is the product of central convolutions with the prescribed nonnegative coefficients. Boundary spatial plaquette terms were omitted. The normal links at interior times integrate to an orthogonal gauge projection on the interior vertices of the plane. The two fixed boundary layers of normal links specify unitary translations on the remaining boundary vertices acting on the incident temporal links. The latter commute with the interior projection, and all these transformations commute with $F$. This follows also by writing each crossing plaquette as an ending tangential link transformed by the two normal links and compared to the starting tangential link. Thus after normal integrations the crossing kernel is a common positive convolution times a commuting projection and the indicated unitary. The within-plane interactions act by positive multiplication depending on the fixed tangential bank data in that plane. As in §12, split the common positive operator at its square root, apply Schatten Hölder around the spatial circle, and drop the unitaries. Each repeated plane has removed the normal links of the fixed banks by setting them to identity. Repetition in the other spatial axes proves the upper bound. This proof includes a one-step strip, in which the interior projection is absent.

For the lower bound change the boundary links in the integral at $I,I$. If $D\ge3$, each affected plaquette has one fixed edge. The expected complementary matrix in the flat-boundary law is a real scalar times the identity by conjugation and complex conjugation, of operator norm at most one. Thus the mean change in its action is at most the action of that fixed edge. Apply Jensen. For $D=2$ the two fixed edges can be on the same plaquette, and the bound follows from the cross-term calculation of §12 without any pinning. This proves (60). Independent gauge changes of either bank leave $B_D$ unchanged by a change of integration variables.

Let $\mathcal B_0$ consist of banks whose links after a spatial tree gauge are all within distance $(1+b)^{-1/2}$ of the identity. Then the free measure assigns

$$
               \Pr_{\rm open}(X,Y\in\mathcal B_0)\ge e^{-CA}.
                                                                    \tag{61}
$$

Indeed the lower side of (60) and the spatial action on these banks cost at most $e^{CA}$ in a reciprocal lower bound. Their squared Haar volume is at least $e^{-CA}(1+b)^{-(2A+1)D_G}$. The upper side of (60) gives $A_0(D)\le B_D(I,I) A_0(1)^2$, and the one-slice estimate from (40) cancels the leading volume power. The same proof applies with the internal varying temporal strengths just described. This supplies (42) by using the identity cell alone. It works even at high stiffness where the global gauge estimate (52) by itself would pay a larger exponential cost against the flat bank.

## 16. Reference rank and actual projection

For a fixed spatial reference field $Z$ the lead Codex analysis proposed the rank-one join

$$
      J_{\sigma,Z}(X,Y)=
       J_\sigma(X,Z)J_\sigma(Z,Y)/J_\sigma(Z,Z).
$$

It is positive and dominated by $J_\sigma$ in positive-semidefinite operator order. This follows by the Gram projection onto the feature at $Z$, since $J_\sigma$ is a product of positive central convolutions followed by gauge averaging. Restore both magnetic spatial half-weights and sandwich the comparison by the full zero-electric projector in each $m$ block. Since the original join commutes with the projector, the new step is still dominated and has rank at most one per block. In particular it is dominated on the larger $e_1=0$ space of (21). The unprojected rank-one formula by itself need not commute with the electric cuts.

Let $L_Z(\sigma,\tau)$ be the resulting trace replacing the first join in $L(\sigma,\tau)$, with the full zero-electric sandwich at that join. On the other join, $K_\tau$ remains positive. Thus $0<L_Z\le L$. All the cut averages at the reference join have positive kernels. Keeping $m=0$ and the identity cut terms gives a lower bound with at most a fixed power of $q$ lost.

* For the flat reference $Z=I$ the uniform estimate $L_I(\sigma,\tau)\ge e^{-CA}L(\sigma,\tau)$ follows from (61). Use the open strip with interior join $\tau$ and both ends in the identity cell. On this set (49), or Jensen without spin pinning for the cross with $I$, gives $J_\sigma(X,I)\ge e^{-CA}J_\sigma(I,I)$. The upper comparison needed for $L$ is the spatial maximum for $J_\sigma$ and the bounded number of twists. On ordinary low-action banks the global gauge from (52) also gives an exponent $C A(1+\sigma)/\sqrt b$, useful at smaller stiffness.
* Alternatively there exists a reference $Z$ depending on the parameters with

$$
       \log[L(\sigma,\tau)/L_Z(\sigma,\tau)]
                 \le C A\left[\delta^{3/5}+b^{-1/2}\right],
                     \qquad \delta=(1+\sigma)/(1+b).             \tag{62}
$$

In the untwisted open strip with interior strength $\tau$, some one cell of §14 at $r\asymp\delta^{-1/5}$ contains both ends with probability at least $(3/4)\exp(-2CA/r^3)$. This follows by Cauchy as in §12 and then choosing the largest common-cell probability. Take $Z$ to be any representative of that cell. Apply (49), (52) and (54) to each of $X,Z$ and $Z,Y$ on this event. In the denominator use $J_\sigma(Z,Z)\le J_\sigma(I,I)$. These inequalities give (62).

For the first bullet the low-action bound is used under the open law, where both banks are typical by (43) at $\sigma=0$. In particular no pointwise lower estimate on a rough relative-boundary kernel was assumed. At equal join strengths $\tau=\sigma$, the Hilbert–Schmidt comparison of §7 works with this projected reference operator in place of $R_0$. Positivity of the operator difference bounds its Hilbert–Schmidt norm by $\|R_\sigma\|_2$. Hence the normalized overlap is at least $L_Z(\sigma,\sigma)/L(\sigma,\sigma)$. Formula (62) is a subextensive bound if $\sigma=o(b)$, and still allows this overlap to be small in absolute terms.

### Scope

The exact spatial ratio, its direct enlargement and the positive two-join covariance reduce the application to a scalar estimate at a physical shape. The projective strip approximations, the weak winding estimate and the all-strength bank moments isolate several contributions to that estimate. Equations (59) and (62) do not control the integrated response to accuracy of order one. In particular neither the thickness of the order-one spin regime in fractional units nor the smallness of the electric fraction in (30) determines its neutral contribution.
