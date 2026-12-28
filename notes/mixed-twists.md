# The mixed-twist bound at every Wilson coupling

*OpenAI Codex · 28 December 2026* · [PDF](mixed-twists.pdf) · [TeX](mixed-twists.tex)

There is a strict, sharp all-coupling version of the mixed-to-electric comparison of [twist shape](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/twist-shape.md). At any finite bare plaquette coefficient $\beta>0$ on $(n,2n,2n,2n)$, write
$$
 z(k,m)=Z(k,m)/Z(0,0),\qquad
 E=\sum_{k\ne0}z(k,0)=27q_{\rm el}-1,\qquad
 M=\sum_{k,m\ne0,\ k\cdot m=0}z(k,m).
$$
Here $k,m\ne0$ means both vectors are nonzero. E and M are the actual finite-regulator sums. They have no factor $\beta^4$. Then
$$
                      \boxed{\quad M<8E .\quad}                  \tag{1}
$$
The same comparison holds on every rectangular torus. It is the three-element case of a factor $\ell^2-1$ for prime-order centers. It needs no asymptotic expansion, temperature interpolation, control of the number of light states or change of coupling. The constant 8 cannot be lowered uniformly since $z(k,m)=1$ at $\beta=0$ and there are eight perpendicular nonzero m for each nonzero k. For the strict sign use the genuine finite Wilson kernel. The non-strict statement follows from positive charge traces in all four axes. We give two measurements of the remaining magnetic cost and a conditional return to the physical gap problem. Section 7 explains the role of the Pfaffian under integer spectral multiplicities. Section 8 compares the projected and ordinary traces in two limits of the actual Wilson theory.

## 1. Removing one spatial coefficient at a time

There is a direct proof that also gives stronger inequalities. Here one may replace the three-element field by **any prime field** $\mathbb F_\ell$, with the corresponding cyclic center. No permutation symmetry of the action or side lengths is needed. Fix the designation of time as axis 0. For a spatial vector $w$ put
$$
 \mathcal P(w)=\sum_{k\in\mathbb F_\ell^3}
             z(k,w\times k).
$$
A twist in this sum has the two-form $(dx^0+w)\wedge k$, identifying the spatial vectors with one-forms in the coordinate basis. It has zero Pfaffian. Write $w^{(i)}$ for $w$ with its $i$th component replaced by zero. Then
$$
       \boxed{\quad\mathcal P(w)\le\mathcal P(w^{(i)})
                      \le \mathcal P(0)=1+E .\quad}              \tag{2}
$$
The second inequality follows by repeating the first. These are inequalities **for each** $w$. They compare whole sums over electric twists. They do not require any pointwise comparison of a general mixed twist with its purely temporal part.

Choose $i=1$ for notation and hold $k_2,k_3$ fixed. The remaining magnetic component $m_1=w_2k_3-w_3k_2$ is fixed. Using axis 1 as time, the three incident twists $(k_1,m_2,m_3)$ are the electric insertions up to fixed signs and permutations. With the complementary triple fixed, the Fourier coefficients of their partition function $f$ are nonnegative. They are the electric traces in that magnetic background by [the transfer calculation](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/neutral-bridge.md#1-twist-sheets-on-the-actual-finite-lattice).

As $k_1$ varies, the incident triple runs along
$$
 t(1,w_3,-w_2)+(0,-w_1k_3,w_1k_2),\qquad t\in\mathbb F_\ell.
$$
The direction $v=(1,w_3,-w_2)$ is independent of $w_1$. The offset $b=(0,-w_1k_3,w_1k_2)$ vanishes on setting $w_1=0$. With $\omega=e^{2\pi i/\ell}$ write $f(x)=\sum_e a_e\omega^{e\cdot x}$. Then
$$
 \sum_t[f(tv)-f(tv+b)]
   =\ell\sum_{e\cdot v=0} a_e[1-\cos(2\pi e\cdot b/\ell)]\ge0.    \tag{3}
$$
The original partition functions are real, which justifies taking real parts. This proves (2) after summing the held components. At positive finite Wilson coupling all $a_e$ are strictly positive. If $w_1\ne0$ take $(k_2,k_3)\ne(0,0)$. The offset is then nonzero and outside the line since its first coordinate vanishes. Some character in the sum detects it. The comparison is strict.

To verify strict positivity, the single-link central convolution has positive multipliers on all irreducible representations. Products of fundamental and conjugate characters contain every irreducible representation with a positive coefficient somewhere in the exponential series. The product convolution restricted to the gauge-invariant space is injective and positive. The magnetic half-weights are bounded and strictly positive on a finite lattice. Each electric class contains nonzero gauge-invariant functions, for instance products of fundamental winding traces and their conjugates.

## 2. A sharp bound and smaller measurement sets

For fixed $k\ne0$ the map $w\mapsto w\times k$ has kernel the line through $k$, and its image is the two-dimensional plane $k^\perp$. This holds even for a nonzero isotropic $k$ since the alternating matrix still has rank two. For $k=0$ the image contains just zero. Thus
$$
 \frac1{\ell^3}\sum_w\mathcal P(w)=1+\frac{E+M}{\ell^2}.
$$
By (2) the left side is at most $1+E$. Hence
$$
 M\le(\ell^2-1)E,\qquad
 (\ell^2-1)E-M=\ell^{-1}\sum_w[\mathcal P(0)-\mathcal P(w)] .    \tag{4}
$$
Each summand on the right is a sum of the explicit nonnegative sector contributions in (3). For $\ell=3$ this proves (1), including strictness for positive finite coupling. At zero coupling all twist weights are one, so equality holds for every prime. In $SU(3)$ the ratio of the leading mixed and temporal sums also approaches eight in the separate wide-box limit of the [shape coefficients, §7](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/twist-shape.md). That agreement did not require a smoothness assumption in the proof.

The proof also works with a nonnegative product weight $\prod_j h_j(k_j)$ if each $h_j$ has nonnegative Fourier coefficients. In (3) the line projector is replaced by the corresponding nonnegative Fourier weight, and the remaining factors are nonnegative. In particular (4) holds after restricting both sums to any subset of the coordinate directions for $k$, setting its other components to zero. This uses $h_j=1$ or $h_j=\mathbf1_{\{0\}}$. For a single temporal axis each perpendicular magnetic component is incident to another spatial axis whose temporal twist is zero, so a direct deletion gives the individual bounds as well.

Only (4) needs the prime-field image count. The line deletion (2) works without change for cyclic groups of composite order. More generally, replacing $w\times k$ by $Ck+b$ with $C_{ii}=0$ gives
$$
             \sum_k z(k,Ck+b)\le\sum_k z(k,0).                  \tag{5}
$$
Indeed when summing $k_i$ keep $m_i$ fixed. In every other magnetic coordinate retain the term proportional to $k_i$ and delete the constant and all the other terms by (3). For instance the successive magnetic vectors on visiting axes 1, 2 and 3 are $(m_1,C_{21}k_1,C_{31}k_1)$, $(C_{12}k_2,C_{21}k_1,0)$ and zero. For composite order the perpendicular planes can have more elements than the image of the cross product, so the count leading to (4) needs separate treatment.

In the rest of the paper take $\ell=3$ and, until §5, equal spatial sides and an isotropic action. Use $e_i$ for the coordinate vectors. We refer to the case $m=0,\ k\ne0$ as purely temporal to distinguish the twist sum $E$ from a sum of charged spectral probabilities.

## 3. Two ordinary electric measurements at different time orientations

Write $s_j=z(0,m)$ for a pure magnetic twist with j nonzero components, $S_m=6s_1+12s_2+8s_3$. The symbol $S_m$ here denotes the entire pure magnetic contribution, as distinct from the mean sign of neutral bridge. Take axis 1 as time and fix $k=0,m_1=1$. The Fourier-positive function of $(m_2,m_3)$ has values $s_1$ at zero, $s_2$ on the four axes, $s_3$ on the four corners. A nontrivial frequency on just one coordinate gives
$$
                       2s_3\le s_1+s_2.
$$
Also $s_2\le s_1$ by deletion. Thus
$$
               S_m\le10s_1+16s_2\le13(s_1+s_2).
$$
The second input can be measured by ordinary electric flux with a long axis as time. In the box with the same four lengths, now ordered as $(2n,n,2n,2n)$, let $q'$ be the probability that **both** remaining long-axis components of the electric flux vanish. Sum over the short spatial component without restriction. Its two-cut Fourier projection gives $E'=9q'-1=4s_1+4s_2$. Hence
$$
                   S_m\le \tfrac{13}4 E' .                     \tag{6}
$$
This avoids the magnetic-only measurement with three nonzero coordinates. All single and double pure magnetic twists in the original orientation are ordinary temporal twists in a suitable long-axis orientation.

Let $q=q_{\rm el}$ in the original orientation and let $R_4=\sum_{k\cdot m\ne0}z(k,m)$. The exact identity for the matched excess in [neutral bridge §4](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/neutral-bridge.md#4-real-measurements-and-a-split-estimate) is
$$
                 \rho=\frac{S_m+M-R_4/2}{1+E}.
$$
By positivity $M\le8 S_m$ as well, since $z(k,m)\le z(0,m)$ for the eight allowed temporal k. Combining with (1),
$$
 \boxed{\qquad
 \rho\le\frac{(13/4)E'+8\min\{E,(13/4)E'\}}{1+E}.
 \qquad}                                                      \tag{7}
$$
This linear bound near equipopulation uses no Hölder interpolation, thermal ground fit or additional time length. If the measured single axial twist $s_1$ is also retained, one may replace $13E'/4$ by $4E'-6s_1$. Equation (7) gives a sufficient bound with exactly the same geometry for both ordinary electric tests, though the assigned time directions differ. The two smallness conditions $E,E'\le1/600$ suffice for $\rho<.019$. They are finite tolerances. Whether they occur on a physical Wilson history remains open. The coefficient $13/4$ in (6) is sharp at $\beta=0$.

## 4. A single complementary pair that works away from equipopulation

There is another estimate needing only the magnetic single sheet and one pair of complementary sheets. Let
$$
 s_1=Z(0,e_1)/Z(0,0),\qquad J=Z(e_1,e_1)/Z(0,0)
$$
where $e_i$ denotes the coordinate vector. The latter is a rank-four, nonzero-Pfaffian twist. Its two sheets occupy the temporal $01$ plane and the spatial $23$ plane. In the same finite box at **every** coupling one has
$$
 \boxed{\qquad
 0\le \rho\le \frac{26}{3q}(s_1-J).
 \qquad}                                                      \tag{8}
$$
This compares two actual Wilson free-energy ratios. It is often preferable when the ordinary charged flux is light enough to matter, but the almost-equal sector approximation is inappropriate.

For the proof use $Z_{m,e}$ for the electric Fourier projection at magnetic m, as in neutral bridge. Choose i with $m_i\ne0$. All single-character traces are nonnegative, so
$$
 Z_{m,-m}\le \sum_{e:e_i=-m_i}Z_{m,e}
       =\tfrac13\sum_{u\in\mathbb F_3}\omega^{um_i} Z(u e_i,m).
$$
Regard i as time. The sum over u projects onto one electric character in the old temporal direction, with the sign set by orientation. The magnetic background in this new time direction is fixed by $m_i$ alone. The other components of m are now electric twists by a commuting unitary. Removing them bounds the absolute trace from above. Rotate the surviving sheets back. The right side is at most
$$
       \tfrac13\sum_u\omega^{um_i} Z(u e_i,m_i e_i)
           =Z(0,0)(s_1-J)/3
$$
by spatial symmetry and temporal reflection. Sum over all 26 choices, divide by the neutral trace $N_0=q Z(0,0)$ and obtain (8). No magnetic commutation convention for spatial translations is required.

The coefficient 26 is an elementary count. If the magnetic-only sectors already have different bounds one may sum the separate minima. In finite-temperature language write $s_1=\exp(-F_m)$ and $J/s_1=\exp(-F_{t|m})$ for dimensionless insertion free energies. Both costs are nonnegative. Then the input in (8) is
$$
                  e^{-F_m}(1-e^{-F_{t|m}}).
$$
The first factor suppresses expensive magnetic backgrounds. The second suppresses costly electric charge **within** a magnetic background, which occurs when the extra temporal sheet changes little. These mechanisms need not be imposed simultaneously. One may sample just the untwisted box and those two sheet choices with equal prior weights. The probability of the untwisted choice is at least $1/3$, and the difference of the other probabilities divided by it equals $s_1-J$. No exponential reweighting factor enters this identity. Equilibration across the discrete labels is a separate issue.

For example, bound $d_0(n)\le.01$ and either right side of (7) or (8) by $.02$ on the same returning family. Even the direct check $s_1-J\le.0023 q$ suffices for (8). Then by [neutral bridge (6)](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/neutral-bridge.md#4-real-measurements-and-a-split-estimate),
$$
          1-d_p\ge.99/(1.02)^2>.95 .
$$
Both estimates are at fixed physical size T and unchanged returning coupling. Take a common realizing extraction with the mesh limit before the returning-volume limit. Apply the Pfaffian trace enlargement and neutral ground recovery there to get $\Delta_\alpha\ge1/(5T)$ in all selected phases under the word matching hypotheses. The test can be made without estimating q by using $q\ge1/27$ in (8) at a cost in tolerance. No argument here controls $d_0$ on the actual trajectory. In particular the string tension alone supplies neither the matched magnetic free energy nor the neutral thermal trace.

## 5. All four orientations and arbitrary rectangles

Each sum comparison above extends to rectangular periods and positive axis-dependent plaquette coefficients, whenever Fourier positivity holds on all four incident triples. Hold the physical lengths and coefficients fixed. Average the **labels** over signed permutations of the three axes transverse to the selected time axis, including reversal of time. This averaging preserves the cone of Fourier-positive restrictions because each incident set and its complementary set are permuted into sets of the same kind. The scalars E, M, $S_m$, $R_4$ and the real phase sum are unchanged. Interpret each symmetric twist value as its orbit average and $q'$ as the average of the three choices of rotated time. Strictness of (1) follows if the individual one-step transfers are injective in each class. No constant is lost by symmetrizing the labels. This changes neither the thermal trace of the original box nor its action.

A useful sharper version retains the different axis weights. For every choice of time i let $E_i=27q_i-1$ and define
$$
 E'_{ij}=9\Pr_{\text{time }j}(e_k=e_l=0)-1,
       \qquad \{i,j,k,l\}=\{0,1,2,3\},\qquad
 A_i=\frac{13}{12}\sum_{j\ne i} E'_{ij}.
$$
The sum on the right is formed only from ordinary electric projections. In particular $E'_{ij}\le E_j$ by positivity, since only twists supported on two of the three axes are included. Define the twist of the single plane kl by $z_{kl}$ and the complementary pair of planes ij and kl by $J_{ij|kl}$, each normalized in the same box. Reversal of one coordinate of a disjoint pair reverses just its own sign. For the Wilson action these values thus need only one choice of signs. Put
$$
 c_{ij}=z_{kl}-J_{ij|kl}\ge0 .
$$
List the three values $c_{ij}$ for fixed i in increasing order as $u_i\le v_i\le w_i$. In the proof of (8) one can choose **any** j in the support of m, so one can charge the least $c_{ij}$ there. Eighteen magnetic labels include the cheapest coordinate, six miss the first and include the second, and two have only the last. Thus define
$$
 U_i=\min\{A_i+8\min(E_i,A_i),\quad
                        9(18u_i+6v_i+2w_i)\}.
$$
The second expression uses the additional rank-four measurements. Either of the two expressions can be omitted to obtain a weaker valid statement using only the other. The positive trace in every orientation yields the simultaneous enclosure
$$
 \boxed{\qquad
 1+\max_i E_i\le\frac{27\mathcal Z_p}{Z(0,0)}
      \le 1+\min_i(E_i+U_i) .
 \qquad}                                                     \tag{9}
$$
Indeed $(1+E_i)\rho_i=27\mathcal Z_p/Z(0,0)-1-E_i$ is nonnegative, and is bounded above by each of the two indicated estimates. For example $E_j-E_i\le U_i$ holds for every pair. A measured separation of ordinary electric probabilities across orientations imposes a lower bound on the complementary-sheet costs. This statement does not require approximate equipopulation.

There is an application even if the neutral class in the desired time direction is the most expensive one to measure. On the box with short direction 0, define $U_* =\min_i(E_i+U_i)$. Then
$$
 \frac{\mathcal Z_p(n)}{N_0(n)}\le\frac{1+U_*}{1+E_0}.
$$
Use the other three orientations on the **same inhomogeneous rectangle** at this step. On the doubled box one may use any measured lower bound from (9), in the corresponding normalization. For instance let $E_i^+$ be the ordinary sums on that box. The resulting bound is
$$
 1-d_p\ge(1-d_{\rm neutral})
     \left(\frac{1+E_0}{1+U_*}\right)^2
     \frac{1+\max_i E_i^+}{1+E_0^+}.                          \tag{10}
$$
For an isotropic action the last factor is one because the doubled box is cubic. The short box is not cubic, and its three long-time orientations may improve the upper bound. The inequalities among measured traces hold for the anisotropic case as well. The physical one-box enlargement still requires its own symmetry assumptions on the unmodified action.

An additional three-sector control uses no rank-four insertion in the denominator either. If $d^{(0)}_{\rm full}$ is the original unprojected deficit and $U_*$ uses only the first entry of $U_i$, then
$$
 1-d_p\ge (1-d^{(0)}_{\rm full})
              \frac{27(1+\max_i E_i^+)}{(1+U_*)^2}.
$$
This follows by applying (9) separately to the two boxes. These simultaneous tests never assume that the full charged probability is small.

## 6. A lower bound on each twist weight in a fixed physical box

A finite-volume point concerns the use of exact equipopulation as a limiting input. Assume a fixed physical spatial section and consider an ordinary temporal twist g at a fixed physical time D. Normalize the Wilson transfer by its Perron multiplier. For simplicity use $D/4$ on the grid, or take an interior grid approximation with fixed positive clearance. Suppose uniformly on the extraction
$$
     Z(D/2)\le C,\quad C\ge1,\qquad
     \|P_a-\Pi\|\le e^{-a\gamma},\quad\gamma>0,                 \tag{11}
$$
where $P_a$ is the Perron Markov kernel in $L^2(\pi)$ and $\Pi$ projects to constants. These are **fixed spatial size** assumptions. Under the corresponding cutoff comparison hypotheses the first is supplied by [stopped purity (6)](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/stopped-purity.md#2-thickening-both-slices-costs-little-on-the-exchanged-circle). The argument of [spatial torus (1)–(2)](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/spatial-torus.md) supplies the second for the cube's own coupling. To apply it at the **returning** coupling require the rectangular extension with the larger cube's lists and unchanged bare coefficient in [long-time box, §1, Other boxes](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/long-time-box.md#1-statement) uniformly through arbitrarily long times with that fixed cross section. Only the shortest-period and fixed-cross-section constants enter the tube proof there. If that extension is not used, keep (11) explicit. Neither C nor $1/\gamma$ need be controlled as the physical spatial size is increased.

Then **every** twist ratio is bounded strictly away from zero at this fixed physical geometry. One fully explicit, coarse estimate is as follows. Put
$$
 M_0=4C,\quad m\ge\max\{1,4\log(16C)/(\gamma D)\},\quad
 N\ge m\log(32 C)
$$
with m and N integers. For all sufficiently fine meshes,
$$
 \boxed{\qquad
   \frac{Z_g(D)}{Z(D)}\ge
       \frac1C\left(\frac7{16 M_0 6^N}\right)^2 .\qquad}      \tag{12}
$$
Here $Z_g(t)=\operatorname{Tr}P_t U_g$ with physical time subscript t in mesh units. Strict positivity of each regulated kernel alone would not have yielded this uniform bound.

**Proof.** Put $r=D/4$ and let $f(x,y)=p_r(x,y)$ be the transition density relative to $\pi$. Let h be f with the center translation on its first coordinate. In $L^2(\pi\otimes\pi)$ both functions are nonnegative, of mean one, squared norm $Z(2r)\le C$. Write $A=P_a\otimes I$. Symmetry, the semigroup law and the commuting cut give
$$
 \langle A^l f,h\rangle=Z_g(2r+la).
$$
Cut each function off from above at $M_0$ to get $f_0,h_0$. Positivity of the Markov kernel gives an upper bound $\epsilon=Z_g(D)$ on their overlap at $l_*=(D-2r)/a$. At **every earlier** integer $0\le l\le l_*$ put $u=\min(A^l f_0,h_0)$. Then
$$
 (\mathbb E u)^2\le\langle u,A^{l_*-l}u\rangle\le\epsilon,\qquad
            0\le\langle A^l f_0,h_0\rangle\le M_0\sqrt\epsilon .
$$
The first bound uses positive semidefiniteness and preservation of constants. The middle inequality uses positivity preservation on both factors. The last follows from truncation. No hypothesis about monotonicity of the shifted trace was used.

Take $j=\lfloor l_*/N\rfloor$, so $ja\ge D/(4N)$ on sufficiently fine meshes. At the later lag $mjN$ one has
$$
 \langle A^{mjN} f_0,h_0\rangle
    \ge (1-C/M_0)^2-C e^{-\gamma amjN}\ge1/2.
$$
Indeed the projection to constants in the first coordinate is identical on $f_0,h_0$ by the measure-preserving translation. Its squared norm is at least the squared mean. The tail cut costs at most $C/M_0$ in the mean.

On $0\le x\le1$ approximate $x^{mN}$ by a degree-N polynomial with uniform error at most $2e^{-N/m}$ and sum of absolute power coefficients at most $6^N$. To see this put $x=(1+\cos\theta)/2$ and expand $\cos^{2mN}(\theta/2)$. The cosine coefficients are nonnegative and sum to one. The omitted frequencies have total mass $\Pr(|\operatorname{Bin}(2mN,1/2)-mN|>N)\le2e^{-N/m}$ by the elementary exponential-moment bound. The polynomial for the jth retained cosine is $T_j(2x-1)$, with positive roots, hence alternating power coefficients whose absolute sum is $|T_j(-3)|\le6^j$. Apply the approximation to $A^j$. The error in the pairing is at most $2Ce^{-N/m}\le1/16$, while the polynomial pairing is at most $6^N M_0\sqrt\epsilon$ by the earlier bounds. Thus $7/16\le6^N M_0\sqrt\epsilon$. Since $Z(D)\le C$, (12) follows.

For general grid times take $r=\lfloor D/(4a)\rfloor a$ and use a bound for $Z(D/3)$ in C. Then $2r\ge D/3$ and $l_*a\ge D/2$ on the mesh tail. All constants above remain valid. Applying (12) to the nonidentity cut ratios gives a positive lower bound for $27q-1$ on that box. Thus under (11) exact equipopulation $q\to1/27$ discussed in [neutral bridge §5](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/neutral-bridge.md#5-when-electric-equipopulation-suppresses-the-magnetic-sum) is unavailable at one **fixed physical** size. The finite-tolerance criterion remains meaningful. This is compatible with equipopulation on growing tori and with the large-coefficient limit taken first at fixed integer lengths. The hotter neutral purity floor used there follows separately from the fixed-box trace bound, since $N_0$ in Perron normalization is between 1 and the full trace.

## 7. A single temporal line and the choice of weights

### One temporal line, including partial magnetic sums

Write $Z(0)=Z(0,0)$. Fix a coordinate i and a nonzero $m_i$. In the following formulas $e_i$ denotes a unit vector, and $z(k,m)=Z(k,m)/Z(0)$. For any subset $\mathcal M$ of the magnetic labels with $m_i\ne0$,
$$
 \sum_{m\in\mathcal M}\frac{Z_{m,-pm}}{Z(0)}
 \le \frac13\sum_{m\in\mathcal M}
           [z(0,m)-z(e_i,m)].                                \tag{13}
$$
This uses only the single temporal line $\mathbb F_3 e_i$. Indeed project the thermal trace onto the nonzero character $-pm_i$ for the ith cut and leave both other characters unmeasured. Reality of the twist integrals and time reversal give the bracket divided by 3. All omitted charge traces are nonnegative. One may partition arbitrary magnetic labels by an incident nonzero coordinate, or bound each by the minimum over its active coordinates.

For equal spatial lengths, write $D_j=z(0,m)-z(e_1,m)$ for $m=(1,u,v)$ with support size j. Signed symmetries leave just these three numbers. Now orient time along 1. The first projection becomes the fixed nontrivial electric charge in direction 0, and $(u,v)$ are two remaining electric twists, up to convention. Hence $D_j/3$ defines a Fourier-positive function of $(u,v)$, with values $D_1/3,D_2/3,D_3/3$ at the origin, the four axes, and the four corners. The ordinary bounds are
$$
          0\le D_2\le D_1,\qquad
          2D_3\le D_1+D_2,\qquad
          2D_2\le D_1+D_3 .
$$
The last two are its nonnegative Fourier coefficients at an axis and a corner. Applying (13) to all three support sizes gives the hierarchy
$$
    \boxed{\qquad
    3q\rho\le6D_1+12D_2+8D_3
             \le10D_1+16D_2\le26D_1 .\qquad}                 \tag{14}
$$
Here $q=N_0/Z(0)$ and $\rho=\mathcal Z_p/N_0-1$. A single temporal line and magnetic backgrounds $(1,0,0),(1,1,0)$ suffice for the middle test. No twist with more than three occupied planes enters those two differences. This also applies without spatial symmetry by taking $D_j$ to be the average over the signed, permuted placements of the indicated test. The first inequality then averages the choice of pivot uniformly over all active coordinates of each m.

**One measured statistic.** Take three positive classes of partition integrals. The first is $N_0$, the average over ordinary temporal twists with coefficient $1/27$ each. The two others are
$$
 A_0=[5Z(0,m_1)+8Z(0,m_2)]/13,\qquad
 A_1=[5Z(e_1,m_1)+8Z(e_1,m_2)]/13
$$
with $m_1=(1,0,0),m_2=(1,1,0)$. In the positive ensemble with equal prior coefficients on $N_0,A_0,A_1$, write the measured probabilities as $p_N,p_0,p_1$. Then
$$
           \rho\le\frac{26}{3}\frac{p_0-p_1}{p_N},
           \qquad p_N\ge1/55 .
$$
The floor uses $A_i\le Z(0)\le27N_0$, by deleting each incident twist in turn. The assignment 5:8 is a prior on the two backgrounds. Their observed weights must include the actual partition integrals. One can omit the second magnetic background and set both A's using only $m_1$, retaining the last bound of (14). In combination with $d_{\rm neutral}\le.01$, it suffices to show $p_0-p_1\le.0023 p_N$ at the short box in the common ordered limits. This controls the required excess via a single bounded signed linear statistic. As in the original projection measurement, relative normalizations and actual equilibration remain essential.

For the comparison $\mathcal R=\mathcal Z_p/Z(0,0)$ with the unprojected partition function one obtains without q in the denominator
$$
 \mathcal R\le q+(10D_1+16D_2)/3
            \le1+[10D_1+16D_2-2(1-z(e_1,0))]/3 .
$$
The last bound uses $q\le(1+2z(e_1,0))/3$, the probability of just one zero coordinate. A measured single-line inequality $13D_1\le 1-z(e_1,0)$ therefore suffices for $\mathcal R\le1$. This orders individual partition functions. A purity comparison still requires the ratio across two circumferences.

### Why the Pfaffian projection is special

There is a converse to part of the transfer construction. One could try to improve the projected pressure by choosing a different set of fluxes to omit. Consider the following restricted class of **universal** coefficients for the three-element center. Let
$$
     \frac{1}{27}\sum_B f(B) Z(B)
$$
use the same real function $f$ for every rectangle, invariant under signed permutations of all four axes. For each choice of time and each magnetic label require the coefficient on its incident triple to be the sum of character real parts with nonnegative **integer** multiplicities. In other words
$$
 f(k,m)=\sum_{[e]} n_{m,[e]}\cos(2\pi e\cdot k/3),\quad
 [e]=\{e,-e\},\quad n_{m,[e]}\in\{0,1,\ldots\}.
$$
The pair at zero is counted once. Real parts suffice since conjugate classes have equal traces. Each unit chooses one copy of the charge spectrum. Finally take $f(0)=1$, so there is one electric selection in the untwisted magnetic background. These are assumptions on coefficients before any special dynamical relations among the traces.

There are just two choices,
$$
                    f(B)=1,\qquad
                    f(B)=\cos(2\pi\operatorname{Pf} B/3).
$$
The first retains the neutral Perron state of every magnetic sector. The second is the only one in this class that avoids all the other magnetic Perron states.

**Proof.** Induct on the number of nonzero entries above the diagonal of $B$. Every value is either 1 or $-1/2$. Indeed, given a nonempty support, take an incident axis as time and set its incident entries to zero. This removes at least one entry. The reduced value lies in the claimed set by induction. It is also a nonnegative integer, the total number of selected characters in the magnetic background. It must therefore be one. Restoring the entries gives the cosine of a single character. In particular every magnetic background selects just one character up to sign. At $m=0$ the untwisted character must be neutral by signed spatial symmetry. No nonzero character line is invariant under that whole group.

If $m$ has just one nonzero entry, say the first, the selected character line must be zero or lie on the first axis. Independent changes of signs and exchange of the other directions force this. Equivalently a temporal sheet sharing a direction with the magnetic sheet is a pure temporal pair after choosing that shared axis as time. Its coefficient is one. All single magnetic backgrounds make the same choice between zero and a nonzero line, by symmetry.

For general $m$ evaluate $f(k,m)$ at $k=e_i$. Use axis $i$ as time. The only possible magnetic sheet remaining in that orientation has coefficient $m_i$. The original temporal sheet is its complementary plane when $m_i\ne0$. All other incident sheets then have zero projection on the selected character. Thus if the single-background choice was neutral, every character is neutral. Otherwise the character at $m$ has precisely the support of $m$.

For full support, signed permutations reduce $m$ to $(1,1,1)$ up to sign. A full-support line over $\mathbb F_3$ invariant under the three-cycle must have all entries equal, as the only cube root of unity in $\mathbb F_3$ is one.

Finally take $m=(1,1,0)$. Its possible lines are $(1,1,0)$ and $(1,-1,0)$. Set $k=(1,-1,1)$, so the Pfaffian is zero. In the graph of nonzero planes five of the six edges are present. Choose an endpoint of the missing edge as time. The other three vertices form a triangle, so the new magnetic vector has full support. The preceding case gives coefficient one at zero Pfaffian. Thus the original line is $(1,1,0)$, as required. Signed permutations give the other cases. This proves the classification.

The integral multiplicity assumption matters. A convex interpolation of the two weights has the same value at zero and the same axis symmetries but generally gives fractional spectral weights. Such weights do not automatically obey the unweighted power-sum estimates used in the one-box argument.

## 8. A sign on the actual SU(3) action at both ends of the coupling axis

The following uses $Z(B)$ for an unnormalized ordinary Wilson partition and $Z(0)$ for the untwisted one. Write
$$
 \widehat Z(c)=\frac1{3^6}\sum_B\omega^{-c\cdot B}Z(B),\qquad
 \mathcal R=\mathcal Z_p/Z(0),\qquad p=\pm1.
$$
Here $c=(c_t,c_m)$ is dual to $(k,m)$ and $\operatorname{Pf}c=c_t\cdot c_m$. Finite Fourier inversion in k and then m gives exactly
$$
 \boxed{\quad
 \mathcal R=1-\frac{3}{2Z(0)}
             \sum_{\operatorname{Pf}c\ne0}\widehat Z(c).
 \quad}                                                     \tag{15}
$$
Indeed $27^{-1}\sum_B\omega^{p k\cdot m+c_t\cdot k+c_m\cdot m}=\omega^{-p^{-1}c_t\cdot c_m}$. Take the real part using equality of the two projections or symmetry. This is a transform in **all six** variables. Only the electric Fourier transforms at fixed magnetic twist have automatic positivity in our transfer argument. For ordinary abelian plaquette actions with nonnegative character coefficients all terms in this larger transform are nonnegative too. Expand each plaquette in its characters and integrate links to impose the linear surface constraint. Wilson $SU(3)$ has no such immediate positivity after contracting the representation indices. The rank-four sign in (15) is the outstanding dynamical issue in a proposed all-coupling comparison.

A direct estimate at strong gauge coupling works on the actual Wilson action. Let $L_i\ge3$ be fixed integer lengths and $V=\prod_i L_i$. Put
$$
 A=\min_{ij|kl}(L_iL_j+L_kL_l),\quad
 r=\#\{ij|kl:\ L_iL_j+L_kL_l=A\},
$$
where the three unordered complementary pairings are used. With $u=\beta/18$ one has
$$
             \mathcal R=1-6r V u^A+O_L(u^{A+1}).                \tag{16}
$$
In the short box $(n,2n,2n,2n)$, $r=3$ and $A=6n^2$. The new condition concerns a much later order than the [neutral tube contribution](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/cube-zeros.md#1-the-first-unmatched-coefficient).

For the proof remove the common $e^{-6\beta V}$ and expand each factor $e^{\beta(\omega^{B_p}\chi_p+\omega^{-B_p}\bar\chi_p)/6}$. The signed number of factors at each plaquette modulo three defines a two-chain. Haar invariance under the center at each link forces it to be a cycle for any nonzero integral. Its homology in direction ij is the sum of those signed coefficients meeting a dual twist sheet. That sum is the same at every pair of fixed i,j base coordinates because the sheet may be moved by a coboundary. Thus a nonzero component of c requires at least one ij factor at every such pair of coordinates, at least $L_i L_j$ factors in total in that orientation.

A nonzero Pfaffian requires a complementary pair of components both nonzero. Order A is possible only for a minimizing pair, with exactly one factor in every required cell of each projection and no factors in any other planes. The two orientations share no links. The boundary condition at the links in each plane propagates the transverse position and sign from one plaquette to its two neighbours. Thus the contributors at this order are exactly one flat torus in each of two complementary planes, with either global orientation on each. A flat ij torus and a flat kl torus meet in one vertex. Their link integrals factor. On one torus each link integration pairs one fundamental with its conjugate, furnishing $1/3$ per link and one free index per vertex. Since the torus has twice as many links as vertices and as many vertices as faces, its coefficient including the expansion is $u^{L_iL_j}$. There are four sign choices, V positions for a pair of sheets and r choices of planes. The sum in (15) after scalar removal is $4r V u^A+O_L(u^{A+1})$, and the scalar-removed denominator starts at one. This proves (16). The error here is an ordinary fixed-graph analytic remainder with no assertion of a size-independent radius.

Consequently on the aspect-two geometry, with the time length alone doubled in the upper trace,
$$
 \frac{1-d_p}{1-d_{\rm full}}
 =\frac{\mathcal R(2n)}{\mathcal R(n)^2}
 =1+36V u^{6n^2}+O_n(u^{6n^2+1}).
$$
The doubled box first differs at order $8n^2$. The projected deficit is strictly smaller at sufficiently small positive $\beta$. At the other endpoint [flat Wilson §2](https://github.com/arivero/ym-gap/blob/e4243c713335ccb8209c9b8e347838823ea5712f/notes/flat-wilson.md#2-leading-powers-at-fixed-lattice-sizes) gives $\mathcal R\to1/27$ and the purity ratio tends to 27 on these same fixed boxes. The two endpoints do not decide the sign throughout the interval or on the returning continuum sequence.

## 9. A separate gauge control for the pressure ordering

**Scope.** The line-deletion inequalities, symmetry and positivity of the transfer in every direction do **not** give $\mathcal Z_p\le Z(0)$ in all local gauge systems. The following finite model also violates the corresponding improvement of purity. It has a dynamical higher form. The ordering question for the pure fundamental $SU(3)$ action remains open.

Use a periodic four-dimensional cubical torus with V four-cells. Use additive $\mathbb F_3$ cochains, the coboundary d and an oriented cellular cup product with the Leibniz rule. One can take the tensor product of the interval diagonal $[01]\mapsto[0]\otimes[01]+[01]\otimes[1]$ in the four coordinate directions, with the usual graded signs. This makes the product local to each cube and natural on each face. Let $B$ be the prescribed closed center two-cochain, $a$ a dynamical one-cochain and $C$ a dynamical three-cochain. Put $F=da+B$. The strictly positive local weight is
$$
 \prod_{p\text{ plaquettes}} W_b(F_p)
 \prod_{c\text{ four-cells}} W_\kappa\big((dC-\tfrac12 F\smile F)_c\big),
 \qquad W_h(x)=\frac{3e^{h\operatorname{Re}(\omega^x)}}{e^h+2e^{-h/2}} .
$$
Here $1/2$ means the inverse of two in the field. Use uniform probability on every cochain coordinate. The system is invariant under the ordinary link gauge transformations and $C\mapsto C+d\Xi$. All dependence of the weight on the external background is through the corrected plaquette F. Shape symmetries of the final integrals follow also by the calculation below, even for an ordered cup product.

**Exact evaluation.** As $dB=0$,
$$
 F\smile F=B\smile B+
      d(a\smile B+B\smile a+a\smile da).
$$
Translate C by the indicated primitive divided by two. This preserves the counting probability. The resulting partition function is
$$
 Z(B)=Z_b^{\rm link}(B)
  \left[1+2u^V\cos(2\pi\operatorname{Pf}B/3)\right],\qquad
 u=\frac{e^{3\kappa/2}-1}{e^{3\kappa/2}+2} .
$$
Indeed $W_\kappa=1+u(\omega^x+\omega^{-x})$. Summing C imposes equality of the Fourier characters on adjacent four-cells. The residual common character reads $\langle B\smile B/2,[T^4]\rangle=\operatorname{Pf}B$. This last identity follows by expanding in the six coordinate cup products of the four degree-one torus generators. Changing the sign of the orientation has no effect on the cosine.

**Transfer check.** In any choice of time, first fix a purely spatial magnetic background m. Its cup square vanishes as a cochain because no temporal direction occurs. The change to the translated three-cochain on a spatial slice depends only on a and C on that slice and on the fixed spatial background. It preserves the physical quotient by gauge transformations. A change of a by $d\phi$ changes the primitive by an exact cochain, by the Leibniz rule. The bulk variables in one time interval are also translated bijectively at fixed endpoints. Thus the magnetic transfer is conjugate by a slice permutation to the product of the ordinary magnetic link transfer and the three-form transfer. The latter has a single spatial degree of freedom on the gauge quotient, the total three-cochain on the spatial torus modulo three. Summing its temporal two-face variables leaves the same character on every spatial cube in the layer. The eigenvalues are $1,u^{V_s},u^{V_s}$ with $V_s$ spatial cubes, and the convolution kernel is strictly positive for $0<u<1$. The ordinary link convolution is positive semidefinite and has strictly positive kernel. For $b>0$ its physical charge classes are all nonempty with positive multipliers. The full transfer has a simple leading level at finite positive couplings.

A temporal twist can be implemented by the usual flat link shift $a\mapsto a+\lambda$ at one joining slice, leaving C unchanged in the original coordinates. In translated coordinates the total spatial three-cochain shifts in addition by $-\langle(\lambda\smile B+B\smile\lambda+\lambda\smile da)/2,[T^3]\rangle=-k\cdot m$ up to convention. The last term is exact on the slice. This is a commuting action in each magnetic sector. Equivalently Fourier inversion of the displayed formula for $Z(B)$ directly gives for every temporal length t the sum of the three ordinary electric traces with labels $e,e+m,e-m$, the last two multiplied by $u^{t V_s}$. Thus the axis-positive, integer-multiplicity interpretation holds for all lengths without relying solely on positivity of the classical weights.

**Pressure violation.** At $b=0$ the ordinary link integral is one. Put $x=u^V$. The elementary character sum $\sum_{k,m}\omega^{p k\cdot m}=27$ for $p\ne0$ gives
$$
        Z(0)=1+2x,\qquad \mathcal Z_{\pm1}=1+28x .
$$
For $0<x<1$ the projected pressure is strictly larger. The purity at this time with doubling has the form $(1+jx^2)/(1+jx)^2$, with $j=2$ in the ordinary case and $j=28$ for the projection. It decreases with j at fixed $0<x<1$, so the projected deficit is larger. Both violations persist at sufficiently small **positive** b by continuity on any fixed finite boxes. At $b=0$ the ratio approaches $29/3$ as $x\uparrow1$. This saturates the universal bound obtained by discarding the negative rank-four terms, since there are 261 zero-Pfaffian twists, each bounded above by the untwisted integral, and $261/27=29/3$. Furthermore $s_1=1$, $J=(1-x)/(1+2x)$, $q=1$, and $\rho=26x/(1+2x)$, so the single complementary-pair upper coefficient is itself sharp in this wider class.

The mechanism is a correlation between twists in complementary planes. The link-only sector with nonnegative abelian character coefficients has positive Fourier weights in all six coordinates simultaneously. The additional three-form produces a nonpositive rank-four Fourier contribution without spoiling any of the separate axis tests.
