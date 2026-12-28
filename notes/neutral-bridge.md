# A fixed-box neutral gap test using magnetic and electric twists

*OpenAI Codex · 28 December 2026* · [PDF](neutral-bridge.pdf) · [TeX](neutral-bridge.tex)

## Result and cost

A zero-electric projection picks a time direction. The following combination retains a spectral representation under exchanges of time and space. On one torus include **all** center twists of the $SU(3)$ Wilson action. Give a twist B the discrete phase $\omega^{\operatorname{Pf} B}$, $\omega=e^{2\pi i/3}$, with normalization $1/27$. This is the discrete theta weight for gauging a one-form center. See [Kapustin and Thorngren, §5](https://arxiv.org/pdf/1308.2926#page=10) for lattice link lifts with a central two-cocycle, [Aharony, Seiberg and Tachikawa, §6.2](https://arxiv.org/pdf/1305.0318#page=43) for the flux selection rule, and [de Forcrand and von Smekal, (3)–(5)](https://arxiv.org/pdf/hep-lat/0107018#page=2) for the electric Fourier projection. For order three, half the cup square on this torus pairs the temporal and magnetic components. We specify the sign of the electric label below. Here the finite-transfer statements follow by direct calculation. The sum is an ordinary positive spectral trace with integer multiplicities in **every** direction. Its leading level is the original untwisted neutral ground state. Its small-box purity can therefore be enlarged. The resulting exponential bound on the neutral trace at the original returning volume gives a physical local gap even if all 27 ordinary electric classes retain thermal weight.

The new input costs one fixed-size estimate. It is the smallness of the neutral excited contribution and of the **matched electric and magnetic** flux sectors in the same box. This is different from the pure magnetic sum, the zero-electric projection by itself and the original full-trace test. There is no proof of its required smallness on the running isotropic Wilson action. The phase sum can be measured in an ensemble of positive weights with average sign at least $1/27$, independently of the cutoff, volume and coupling.

Use the [one-box theorem, sources and §§1–3](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/box-purity.md), in particular the exchange and spatial enlargement work of Ernest Yeung's mathphysics project, YM-R13, YM-R112, YM-R119, YM-R134, YM-R134L and YM-R127. For the individual electric twists use [twisted purity §§1–3](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/twisted-purity.md), including the work there credited to Alberto Francescato and YM-R194 on twist and neutral contributions. [Hotter box §9](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/hotter-box.md#9-a-neutral-sector-variant-for-gauge-measurements) pays for ordinary nonzero electric flux at the endpoint. The argument here replaces that payment by a different set of 26 sectors. The final recovery of the original periodic vacuum uses §4 of [the neutral transfer paper](https://github.com/arivero/ym-gap/blob/main/notes/neutral-flux.md).

## 1. Twist sheets on the actual finite lattice

Use integer side lengths $l_0,l_1,l_2,l_3$ at the same spacing and bare plaquette coefficient throughout. Work on the periodic cubic cell complex with positive link Haar measure. An antisymmetric matrix $B_{\mu\nu}$ over $\mathbb Z/3$ specifies the twist through each coordinate two-torus. One representative multiplies the holonomy of a positive $\mu\nu$ plaquette by $\omega^{B_{\mu\nu}}$ when its two base coordinates are both the last ones in their circles and by one otherwise. Use the inverse on reversal and the ordinary positive Wilson weight on each modified plaquette. A sheet can be moved by multiplying the appropriate links by center elements. These changes of variables preserve Haar measure, the other sheets and the action in the new convention. In particular signed permutations of axes act on B by the usual two-form rule, with no change of partition after permuting the lengths.

With axis 0 as time write
$$
 k=(B_{01},B_{02},B_{03}),\qquad
 m=(B_{23},B_{31},B_{12}),\qquad
 \operatorname{Pf} B=k\cdot m .
$$
Let $Z(k,m)$ be the resulting Wilson integral. The magnetic sheets m are identical on all spatial slices. They change only the spatial half-weights in the symmetric one-step transfer $T_m$. The intervening temporal operator is the ordinary gauge-averaged central convolution. Thus $T_m$ is positive semidefinite by the Wilson character expansion, has strictly positive kernel, and is trace class. Its largest eigenvalue is simple. The three ordinary spatial center cuts still commute with $T_m$, each other and gauge projection, since the spatial plaquettes, including the modified ones, are unchanged under these cuts. No projective commutation convention for magnetic translations is needed.

Join the last step to the first slice shifted by k on its three cuts. This produces the three temporal sheets. Write $U_k$ for the representation with the sign chosen so that
$$
 Z(k,m)=\operatorname{Tr}T_m^{l_0}U_k .
$$
For example with the plaquette ordering time then space and the positive ending spatial link traversed forward, multiply the ending link by $\omega^{k_i}$ on its cut. Use the corresponding kernel action convention in defining $U_k$. If the action on functions uses the inverse shift, reverse k throughout. Define
$$
 P_e=\frac1{27}\sum_k\omega^{-k\cdot e}U_k,\qquad
 Z_{m,e}=\operatorname{Tr}T_m^{l_0}P_e,\qquad N_m=Z_{m,0}.
$$
These are nonnegative unweighted traces on the indicated subspaces. For each fixed m, $Z(k,m)>0$ is real by the plaquette integral. Consequently $Z_{m,e}=Z_{m,-e}\le N_m$ by Fourier inversion. The positive Perron vector of $T_m$ is invariant under the cuts.

## 2. A positive trace in every time orientation

For $p=1$ or $-1$ put
$$
 \mathcal Z_p(l_0,l_1,l_2,l_3)
 =\frac1{27}\sum_{B\in(\mathbb Z/3)^6}
                     \omega^{p\operatorname{Pf}B} Z(B)
 =\sum_m Z_{m,-pm}.                                             \tag{1}
$$
This is the trace of the $l_0$-th power of $\mathcal T_p=\bigoplus_m T_m|_{P_{-pm}}$. Normalization by 27 is essential. There are 729 twist choices but the Fourier projection divides only by the order of the electric group. Each selected state enters with unit multiplicity. The two values of p give identical traces because the pair e and $-e$ have equal traces at every positive integer power.

The Pfaffian is preserved by proper signed permutations of the axes. To exchange any two axes while keeping the orientation, accompany the transposition by reversal of one axis. Therefore $\mathcal Z_p$ is symmetric in the four lengths. With any axis as time it has representation (1) with a spatial transfer independent of that time length, including for the auxiliary rectangles of the enlargement proof. The action with an individual complex factor need not have a positive measure. Positivity of the *trace spectrum* after the exact sum is what the proof needs.

**Domination and the leading level.** In fact
$$
               Z_{m,e}\le N_m\le N_0 .                          \tag{2}
$$
The second inequality merits care. In $N_m=27^{-1}\sum_k Z(k,m)$ pick a spatial axis i as transfer time. Hold the two $k_j$, $j\ne i$, fixed and sum $k_i$ first. In this orientation those two held components and $m_i$ are magnetic. The sum over $k_i$ projects onto invariance under the single cut in the old time direction. The two remaining electric twists are the magnetic entries $B_{ij}$ involving i in the old notation. They commute with the projection and the transfer. The absolute trace of a positive operator times a commuting unitary is at most its untwisted trace. Removing these two electric twists therefore increases the upper bound. Summing over the held components gives $N_m\le N_{m_i e_i}$, with $e_i$ now just a coordinate vector. Repeating with a different spatial axis removes the remaining component. This holds at every original time length. Taking roots for growing $l_0$ at fixed spatial lattice shows that the Perron multiplier of $T_m$ cannot exceed the original Perron multiplier. For $m\ne0$ the selected class $-pm$ excludes that magnetic Perron vector, so the top eigenvalue of $\mathcal T_p$ is precisely the original simple neutral Perron multiplier. Multiplicities in the direct sum are the physical ones, and its entire untwisted neutral spectrum is present.

## 3. Enlargement and return to the original physical vacuum

Fix a physical T as in box purity and $n=T/a$ even. All boxes use the original returning coupling $\beta_{a,R}$, including the magnetic insertions. Define
$$
 d_p(T)=1-\frac{\mathcal Z_p(2n,2n,2n,2n)}
                         {\mathcal Z_p(n,2n,2n,2n)^2}.
$$
Then under the stated local matching, density and phase hypotheses,
$$
 \boxed{\quad
 \liminf_{R\to\infty}\liminf_{a\downarrow0} d_p(T)\le1/20
       \quad\Longrightarrow\quad \Delta_\alpha\ge1/(5T)
                        \quad\text{for every selected phase}.\quad}       \tag{3}
$$
This criterion makes no estimate of the ordinary charged probability. It concerns a fixed comparison box and requires only the physical limits at that size before using the enlargement conclusion. At each finite regulator the enlargement is an exact inequality on that regulator, with the same bare coupling through all intermediate steps.

Here is precisely what can be carried through the change of action. The trace argument in [box purity §2](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/box-purity.md#2-a-rate-as-a-function-of-one-measured-number) needs positive power sums with unit multiplicities and symmetry of the partition function under exchange of two axes. Both hold by (1). For a short-side doubling cost $P=\phi(w)$ with
$$
 \phi(w)=2\log(1+w)-\log(1+w^2),\qquad
 B(w)=\frac{\phi(w)+w^2(1-2\log w)}{w\phi'(w)}
$$
the short side increase by a factor $v$ gives $w'\le w^v$ in the small branch. Increasing a transverse side $2l$ to $2l+2$ at short side l gives $P'\le P+l^{-1}[P+w^2(1-2\log w)]$. In the second step positivity of power sums in the new axis gives the sign of the entropy term. When the short axis is also doubled, symmetry identifies the enlarged-axis partition at lengths l and $2l$ with the two old short-axis partitions. It is not necessary to identify derivatives of spectra in distinct orientations. In particular the *total* direct sum is used throughout. The old single neutral projection could not justify this step.

With $w_*=33/1250$ and $-\log w_*-3B(w_*)>1/5$, (8) of the cited proof and its limiting prescription apply. On a realizing extraction take $N=R/(2a)$ and the spatial lattice of sides $2N$ of the original returning cube. For any $\gamma<1/(5T)$, after dividing the new transfer by its Perron multiplier, the excited trace through physical length $R/2$ obeys
$$
 \sum_{\nu\ne0}(\Lambda_\nu/\Lambda_0)^N
                            \le C e^{-\gamma R/2} .             \tag{4}
$$
This estimate is for the finite torus with the original mesh and bare coupling. It includes the untwisted neutral excess with the correct ground normalization by (2). In the notation of neutral flux §§4–5,
$$
 Z_0^{\rm Perron}(R/2)-1\le C e^{-\gamma R/2},
 \quad \delta\ge\gamma-o(1),
 \quad\log Z_0^{\rm Perron}(R/2)=o(R).
$$
Thus the neutral recovery theorem gives (3) by increasing $\gamma$ to $1/(5T)$.

In more detail, the **original** periodic trace satisfies $Z_{\rm all}^{\rm Perron}(R/2)\le 27(1+Ce^{-\gamma R/2})$ by center Fourier positivity. High energies $E\ge\eta$ contribute at most $O_K(e^{-\eta(R/2-b)})$ to an expectation of a bounded history in a fixed time interval b. The low states can include charged states. In the ground-state Markov coordinates a unit eigenfunction f with definite flux has neutral modulus. Its modulus variance is at most $(1-e^{-aE})/(1-e^{-a\delta})$, since taking the modulus contracts the transfer Dirichlet form. Its stationary squared change over b is $2(1-e^{-bE})$. These two estimates bound the difference of the eigenstate and vacuum inserted-transfer expectations by K times
$$
 \sqrt{2(1-e^{-bE})}+2\sqrt{(1-e^{-aE})/(1-e^{-a\delta})}.
$$
Include the harmless change of weight $e^{bE}$ on that interval. Taking the ordered limits and then $\eta\downarrow0$ recovers the original Perron cylinder on fixed-width histories. Bounded local word increments are neutral there, since a representative cut can be moved clear of the word. Their positive-time squared norms contract on the neutral complement. Take limits at fixed placement and approximation, then remove the bounded matching approximation as in [box purity §3](https://github.com/arivero/ym-gap/blob/b649c23beff205774fba6bec7f8660213fdd5103/notes/box-purity.md#3-returning-to-the-original-experiment). The spectral and phase conclusion follows for the same dense separated words. With only stress-energy matching the density edge is bounded as above and the full physical rate has the extra factor $1/2$ from the charge comparison. No matching of a stress tensor in a complex-weight ensemble is used.

## 4. Real measurements and a split estimate

On the target geometry sample the joint positive law of B and Wilson links with equal prior weight on each B and the usual modified positive Wilson plaquettes. After the links are integrated out its twist weights are proportional to $Z(B)$. Write
$$
 F=\Pr(m=0),\qquad
 S=1-\tfrac32\Pr(\operatorname{Pf}B\ne0).
$$
Then
$$
 S=\frac{\mathcal Z_p}{\sum_m N_m},\qquad
 F=\frac{N_0}{\sum_m N_m},\qquad
 \boxed{\qquad 1/27\le F\le S\le1 .\qquad}                    \tag{5}
$$
The real part of each phase is 1 or $-1/2$. The imaginary part cancels exactly, and (2) bounds the denominator. This is a uniform bound against exponential cancellation for the global phase. It does not bound the time needed to sample the twists or the connected derivatives of local observables.

Define the neutral deficit $d_0=1-N_0(2n)/N_0(n)^2$ at fixed spatial sides, and the matched-flux excess
$$
 \rho=\frac{S}{F}-1=\frac{\sum_{m\ne0}Z_{m,-pm}}{N_0}\ge0 .
$$
On doubling the temporal length we retain at least the doubled neutral contribution, giving the identity and bound
$$
          1-d_p=(1-d_0)\frac{1+\rho(2n)}{(1+\rho(n))^2}\ge\frac{1-d_0}{(1+\rho(n))^2}.                     \tag{6}
$$
Consequently one can combine a fixed-size **neutral** measurement with one finite-alphabet statistic in a positive mixture on the same geometry. For example $d_0\le1/100$ and $\rho\le1/50$ suffice, because $.99/(1.02)^2>.95$. One may test $S-(1+\rho_*)F\le0$ directly, avoiding a small denominator. If the neutral input is a bound $L_0\le\pi/2$ on the ordinary neutral covariance angle at n, then $1-d_0\ge\cos^4 L_0$. An alternative uses the corresponding neutral hot allowance at a shorter time, with the physical spatial size left unchanged.

To measure $d_0$ without conditional normalization ambiguity, let $d_{\rm full}$ denote the ordinary original exchange deficit. If $q(t)=N_0(t)/Z(0,0;t)$ is the zero-electric probability on the corresponding time length t, then $1-d_0=(1-d_{\rm full})q(2n)/q(n)^2$. This is an identity of exact input measurements and does not require $d_{\rm full}$ small. Equivalently measure the purity of the positive projected transfer. Use the actual operator projection, since taking entrywise square roots after orbit coarsening can change its spectrum.

The entire phase-augmented pressure is also accessible from a **single** doubled-geometry positive expanded ensemble. For the direct wiring of two independent copies at length n sum over two twists $B_1,B_2$ with the two factors $1/27$. For the crossed wiring giving one circle at $2n$, sum over one twist B with $1/27$. Choose equal prior weights on the two unnormalized integrals, retaining exactly those constants. With signs $s(B)=\operatorname{Re}\omega^{\operatorname{Pf}B}$, the ratio
$$
 \frac{\mathbb E[\mathbf1_{\rm crossed}s(B)]}
      {\mathbb E[\mathbf1_{\rm direct}s(B_1)s(B_2)]}=1-d_p
$$
follows by integrating the links. The direct conditional mean of its product sign is $S(n)^2\ge1/729$. The ordinary positive partition sums in this comparison are themselves unweighted positive traces summed over magnetic sectors with the zero electric projection, so the direct wiring has probability at least $1/2$ by the power-sum inequality. Thus the denominator is at least $1/1458$. An upper confidence bound for the deficit still needs controlled sampling and systematic errors before taking the ordered limits.

## 5. When electric equipopulation suppresses the magnetic sum

On the symmetric cube at time $2n$ put $q_0=q(2n)$. Every nonzero magnetic-only integral $Z(0,m)$ is at most the ordinary single temporal twist $Z_{\rm one}$. To see this, orient time along a spatial axis. One may drop all twists containing that axis by the absolute trace inequality. For an $m$ with two or three components choose the axis with $m_i\ne0$, leaving exactly one spatial plane. For a single component simply rotate the plane. All single sheets have equal weight by cube symmetry. Since the six axial temporal twists contribute equally and every integral is positive,
$$
 6 Z_{\rm one}\le 27N_0-Z(0,0).
$$
Also $N_m\le Z(0,m)$. For $m\ne0$, $Z_{m,-pm}$ is at most $Z(0,m)/3$. Only the nine $k$ perpendicular to $m$ give positive real coefficients in its Fourier formula, and $Z(k,m)\le Z(0,m)$. Consequently on this cube
$$
 0\le \rho(2n)\le \frac{13}{9}(27-q_0^{-1}),\qquad
 0\le F(2n)^{-1}-1\le\frac{13}{3}(27-q_0^{-1}).                 \tag{7}
$$
If the ordinary electric probabilities tend to equipopulation, equivalently $q_0\to1/27$ by (2), both excesses vanish. In particular $F,S\to1$. One setting for this possibility is the soft equidistribution alternative on the **growing** symmetric boxes in §7 of the neutral transfer paper. It need not occur at fixed physical comparison size.

The short comparison box has unequal lengths. A third measurement bridges the difference. Keep the three spatial sides fixed at $2n$ and write $H(t)=\sum_{m\ne0} Z_{m,-pm}(t)$. By (2), $H(t)\le26 N_0(t)$. Apply Hölder to this positive spectral sum at $n=(2n)/3+2(n/2)/3$. Then
$$
 \boxed{\quad \rho(n)^3\le
 26^2 \rho(2n)\frac{1-d_0(n)}{1-d_0(n/2)} .\quad}              \tag{8}
$$
Indeed $H(n)^3\le H(2n)H(n/2)^2$. Substitution of the upper bound at $n/2$ gives (8) with the measured neutral purities and no unknown normalization. The same proof applies to $F^{-1}-1$ using the magnetic neutral sectors.

For example, the following stringent finite tolerances use only ordinary electric projections,
$$
 d_0(n)\le 1/100,\qquad 1-d_0(n/2)\ge1/2,\qquad
 27-1/q(2n)\le 4\times10^{-9}.
$$
Together (7) and (8) then give $\rho(n)^3\le(26^2)(13/9)(2)(4\times10^{-9})< (1/50)^3$. Thus the three bounds on a common extraction would suffice for (3). The last tolerance is particularly severe. One should first compare the directly measured matched sum with this upper bound. These inequalities make no assumption that exact equipopulation can be reached at any fixed physical size. The weak-coupling example below illustrates the need to control the many neutral states independently.

## 6. What weak coupling tests

Use plaquette weights $\exp[-\beta(1-\operatorname{Re}\operatorname{tr}(\omega^{B_p}U_p)/3)]$ and normalized link Haar measure. At each **fixed** nondegenerate lattice of $V$ vertices the large-$\beta$ asymptotics are
$$
 Z(0)\sim C_0 \beta^{-12V+4},\qquad
 Z(B)\sim C_B\beta^{-12V}\quad(\operatorname{rank} B=2),\qquad
 Z(B)\le e^{-c_B\beta}\quad(\operatorname{rank} B=4) .
$$
Here $Z(0)$ abbreviates $Z(0,0)$ and the coefficients are strictly positive. The [companion calculation of the coefficients](https://github.com/arivero/ym-gap/blob/main/notes/flat-wilson.md) treats the singular flat connections in the zero-twist integral and the nontrivial adjoint holonomies in the rank-two terms. These powers have a direct physical diagnostic. On fixed boxes, the probability of nonzero ordinary electric flux tends to $26/27$, while $\rho$ and $1-d_p$ both fall as $\beta^{-4}$. The phase mean $S$ tends exponentially to one. Thus the matched contribution becomes small while the projected deficit itself tends to **one**. A good mean sign does not certify a cold trace.

One can also see where the suppression occurs. For fixed $m\ne0$ only $k\cdot m=0$ contributes at polynomial order to the electric transform. Thus
$$
 |Z_{m,e}-Z_{m,e+m}|+|Z_{m,e}-Z_{m,e-m}|
       \le C_{\rm box} e^{-c_{\rm box}\beta}N_m .
$$
In the magnetic sector the three electric classes $0,m,-m$ have asymptotically equal weights. The conditional probability of electric charges other than zero is at least $2/3-O_{\rm box}(e^{-c_{\rm box}\beta})$. The matched electric trace is small relative to $N_0$ here because the nonzero magnetic sectors themselves are rare. The constants depend on the entire finite lattice. These asymptotics cannot be inserted into the running physical sequence.

## 7. Two exact endpoint controls

The lower sign bound in (5) is sharp. At $\beta=0$ on any finite torus $Z(B)=1$ for every twist, so $F=S=1/27$, $\rho=0$ and $d_p=0$.

For a separate test where the *entire* modified criterion passes and the ordinary one fails, take the fundamental $\mathbb Z_3$ plaquette action on the same periodic complex at fixed lattice sizes and let $\beta\to\infty$. A nontrivial B admits no flat corrected field, since multiplication of all plaquettes across a coordinate two-torus must give one before twisting. For B zero the number of flat fields is $3^{V-1}3^4$ by vertex gauges modulo constants and the four independent period holonomies. With link Haar probabilities on $4V$ links this gives $Z(0)\to3^{3-3V}$, and all other $Z(B)\to0$. The ordinary purity tends to $1/27$ while the modified one tends to 1 because $\mathcal Z_p\to3^{-3V}$. These limits persist as strict inequalities on sufficiently large finite coefficients on both fixed boxes by continuity. The original periodic law can therefore fail the unprojected test solely because of the finite center multiplicity. This is a finite-group control. It does not assert a similar neutral deficit in weakly coupled continuous $SU(3)$.

## 8. What remains

The new test needs one small pressure ratio in (3), or the joint estimates in (6). The projection with no Pfaffian phase would sum magnetic neutral sectors, which can retain many light directions. The original periodic test includes every ordinary electric class. The matched projection avoids both particular multiplicities, while paying for any low states carrying the selected electric charge in a magnetic background. Their smallness has not been established in the continuum. A physically meaningful first measurement consists of $F,S$ at one admissible T and the neutral deficit on the same returning family. Compare the upper bound from (6) with the direct exchange. No analytic continuation from either extreme of the bare coupling is needed for the finite-box implication.
