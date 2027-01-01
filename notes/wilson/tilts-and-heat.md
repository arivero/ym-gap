# Coupled axial and diagonal cusp contraction

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Working calculation. The transfer orientation is either axial A or diagonal D in one plane. All comparisons at a given regulator retain the same bare coupling, spectator periods, and mesh. No assertion about a thermodynamic limit on a skew cylinder is used.

The power saving is [diagonal pressure](../diagonal-pressure.md) (1), under its reference bound (2), with $\alpha>10^{-5}$. An earlier iteration with a second angular pass (twist kept on the slit, orientation switched for $y\ge2/5$) raised the tilt loss to $Q/(4p)$ and gave $\alpha=1/10000$. Its proof, with inputs (6), (8), (D1)–(D8) of the entropy note and (N1)–(N3) of the box note, is §§1–7 of the [earlier version](https://github.com/arivero/ym-gap/blob/c449cd97ba747698896aa2d083cde789a889be26/notes/wilson/tilts-and-heat.md?plain=1#L9-L319). Below, “the angular iteration”, “both helical relations” and “§7” refer to §§4–8 of the published note.

## 8. Why the angular bounds alone have a stopping point

The relaxed large-volume angular inequalities retain the usual scale-invariant possibility. This can be seen directly at the level of densities, with no assertion about a second lattice system. Write $t>0$ for physical Euclidean time, x for the physical shift, and $\nu$ for an entropy exponent. The homogeneous profiles

$$
        h_\nu(t,x)= C t (t^2+x^2)^{-(1+\nu)/2},
        \qquad 1\le\nu\le3 ,
$$

obey all the following inequalities used in the angular iteration:

1. The ordinary density $C t^{-\nu}$ decreases. The shift lowers it, and $h_\nu(t,x)/t$ is invariant under both exchanges and finite rotations. Thus both helical relations in the limit of vanishing vacuum correction hold as equalities before dropping any twist.
2. The real part of $C z(z^2+x^2)^{-(1+\nu)/2}$ in $\Re z>0$ is a harmonic extension of the profile bounded above by $C(\Re z)^{-\nu}$. Indeed $|z^2+x^2|\ge |z|\Re z$, seen by minimizing over $x^2\ge0$, and $|z|^{(1-\nu)/2}\le (\Re z)^{(1-\nu)/2}$. The branch is real positive on the positive axis. Thus even the full half-plane bound, with no restriction to a particular slit, holds.
3. The bridge interpolation inequality in the continuous time limit is respected. Since $\partial_t h_\nu\ge-\nu C t^{-1-\nu}$ and $2(2^\nu-1)\ge\nu$ for $\nu\ge1$,

$$
 h_\nu(t+d,x)\ge h_\nu(t,x)
          -\frac{2d}{t}\,[h_\nu(t/2,0)-h_\nu(t,x)].
$$

In particular $\nu=3$ is the four-dimensional scale-invariant pressure law and permits a constant of arbitrary size in the box cost. The inequalities retained for the angular step alone are compatible even with $\nu=1$. This is an obstruction to simply iterating that relaxation until absolute smallness. It does not show that the full finite-volume spectral identities or ground-state normalization permit these profiles, and it makes no statement that the Wilson history realizes one of them.

## 9. An exact neutral displacement cost without a magnetic sum

This comparison works directly with the thermal Wilson trace and the electric centre projection. It distinguishes a static contribution from one which necessarily carries spatial momentum. All quantities are finite at the original coupling. Here M is a new fixed positive integer.

Use the axial transfer and take spatial circumference $L=M j$ in the measured direction, with two other periods suppressed. Write $Z_{\rm all}(s;L)$ for the normalized ordinary trace and $Z_0(s;L)$ for its zero-electric-flux projection in **all three** directions. The positive Perron vector is centre invariant. In particular both traces are at least one, in the same normalization. The electric projectors arise by summing the translations by the three independent centre sheets. For twists $g\in\mathbb Z_3^3$ the trace with just such a temporal join is a strictly positive Wilson integral. Averaging over g includes the untwisted term, so

$$
        Z_0(s;L)\le Z_{\rm all}(s;L)\le27 Z_0(s;L).
$$

Let $U_j$ denote spatial translation, commuting with the electric flux projectors on gauge-invariant states. Moving a centre sheet without changing its homology class is a site gauge change. Write

$$
   \delta(s;j,L)=-\log
     \frac{\operatorname{Tr}_0(P_L^s U_j)}{Z_0(s;L)}\ge0 .
$$

The numerator is strictly positive by the same average of twisted real Wilson integrals on the helical torus. It is at most the ordinary neutral trace by unitarity.

Take **M divisible by three**. The two primitive periods of the helical plane are $a=(s,j), b=(0,Mj)$. On exchanging axes the new time cycle is a and the new spatial cycle is $b'=M a-b=(M s,0)$, with the orientation chosen for the swap. Represent centre insertions by a closed centre two-cochain on the periodic cell complex. Its fluxes on period pairs determine it up to a coboundary, since the six period-pair classes generate second homology. A coboundary is absorbed by multiplying links by the corresponding one-cochain. A temporal electric join has arbitrary $B(a,b), B(a,c), B(a,d)$ and vanishing spatial fluxes, where c,d are the spectator periods. Equivalently one puts a closed spatial centre-sheet cochain on the identification across the last time step, so a period surface has flux the pairing of that cochain with its spatial edge. Under the basis change

$$
    B(a,b')=-B(a,b),\quad B(b',c)=M B(a,c)=0,\quad
       B(b',d)=M B(a,d)=0 \pmod3 .
$$

The temporal components are permuted bijectively and all spatial twists are still absent. Without the multiple-of-three condition the last two components can instead yield magnetic twists. Hence the **raw** neutral shifted trace at $(s,j;Mj)$ equals the raw neutral shifted trace at $(j,s;Ms)$, at identical coupling. This includes the two spectator electric projections.

The ordinary M-fold temporal cover of the first helix has periods $(Ms,0),(0,Mj)$; it is exactly the same untwisted cover after swapping the axes. Divide the M-th power of the raw neutral shifted identity by this common raw untwisted cover. This cancels the two Perron factors separately. In notation $L_0(s;L)=\log Z_0(s;L)$, put

$$
    D'_M(s;L)= M L_0(s;L)-\log Z_{\rm all}(Ms;L).
$$

Then

$$
  D'_M(s;Mj)-D'_M(j;Ms)
               =M\,[\delta(s;j,Mj)-\delta(j;s,Ms)],\qquad
 (M-1)L_0(s;L)-\log27\le D'_M(s;L)\le M L_0(s;L).     \tag{R10}
$$

This does not assert monotonicity of $D'_M$ itself. The ordinary and projected traces separately decrease with time. For the unprojected comparison alone one may take any M≥2 and use $D_M=M\log Z_{\rm all}(s)-\log Z_{\rm all}(Ms)$; the same identity holds, and $D_M$ is nonincreasing by convexity of the ordinary log trace.

For the neutral application take $s\le j$, $L=Mj=2T$, now writing all lengths as integer step counts. Use M even as well for this particular choice of T. In three successive swaps shorten each of the spatial sides from L to Ms. Write $\delta_k$ for the earlier response $\delta(s;j,L)$ with k short and $3-k$ long sides, measuring a long side. Use $\delta'_k$ for its swapped response at time j with that axis short. With $a_M=M/(M-1)$ the result is

$$
 L_0(T;L,L,L)\le a_M^3 L_0(j;Ms,Ms,Ms)
       +\sum_{k=0}^2 a_M^{k+1}
                       \left(\delta_k-\delta'_k+\frac{\log27}{M}\right).
                                                               \tag{R11}
$$

Indeed start by decreasing time T to s, apply (R10), and decrease j to s again only on the first two subsequent boxes. All identities operate on the original shot. The imposed arithmetic may be ensured by choosing T through compatible multiples. An arbitrary rounding should not be applied inside a neutral projector identity without checking the corresponding homology.

A failure $2L_0(T)-L_0(2T)\ge d>0$ implies $L_0(T)\ge d/2$. Choose a fixed multiple of six so large that $3a_M^3\log27/M\le d/8$. Either $a_M^3 L_0(j;Ms,Ms,Ms)\ge d/8$ or one of the neutral displacement **imbalances** is at least $d/(12a_M^3)$. In the second case the same lower bound holds on $\delta_k$ since the opposite response is nonnegative. The positive thermal weight at time s carried by the momentum residue classes $pL/(2\pi)\not\equiv0\pmod M$ in the measured direction is then at least

$$
     \tfrac12\left(1-e^{-d/(12a_M^3)}\right).
$$

This follows from $1-\operatorname{Re}\langle U_j\rangle\le2\Pr(U_j\ne1)$ in simultaneous energy-momentum diagonalization. The momentum defect has the exact positive-kernel reading

$$
   1-e^{-\delta_k}=
     \frac{\|(1-U_j)P^{s/2}\Pi_0\|_{\rm HS}^2}
          {2 Z_0(s)}
$$

in the corresponding box. If finite spatial boxes have the requisite full-trace gap and finite reference trace on the same history, the first possibility vanishes for fixed s as j grows. In their absence (R11) keeps it explicitly. The response in the other possibility is at time s, possibly much hotter than T. Its control at arbitrarily large spatial aspect, or exclusion of a residual zero-momentum sector on a fixed spatial box, is still needed for absolute smallness.

## 10. Electric information of a family in the joint trivial block

The centre and translations have no irreducible clock and shift action in the zero-magnetic physical Hilbert space. Moving a closed centre sheet through a translation changes the implementer only by a site-centre gauge transformation. The remaining centre transforms and translations commute. The simultaneous trivial block is infinite dimensional even at a finite lattice with sufficiently many sites: sums over translated contractible plaquette characters are in that block and provide independent functions by the ordinary Haar character orthogonality on any one plaquette. Thus an additional estimate must see the *relative* links in that block.

Here is a constraint on any such family. Take orthonormal physical transfer eigenvectors $\psi_i$ with probabilities $w_i$, and $\rho=\sum_i w_i|\psi_i\rangle\langle\psi_i|$. The choice may be an entire Gibbs ensemble in the simultaneous trivial block. Put

$$
   r(x)=\sqrt{\sum_i w_i|\psi_i(x)|^2},\qquad
   u(x)=\big(\sqrt{w_i}\psi_i(x)\big)_i/r(x).
$$

Set u arbitrarily on the zero set. Thus $\|u\|=1$ on the probability law $r^2 dx$. All vectors are considered as gauge-invariant functions of the spatial links. Fixing the temporal links between the two slices to identity under the physical paired integral gives the exact Perron-normalized Wilson kernel on gauge-invariant arguments

$$
       P(x,y)=B(x)\gamma_{\tau}(x-y)B(y),\qquad \tau=1/b .
$$

Here $x,y$ are the spatial links embedded as real matrix coordinates in $\mathbb R^{18N}$, $N$ the number of positive spatial bonds. The Euclidean Gaussian has covariance $\tau I$, and all magnetic half actions and scalars are in B. Indeed the kinetic weight is $\exp[-b\sum_\ell\|X_\ell-Y_\ell\|_F^2/2]$. B is positive and gauge invariant. It suffices that the equality hold on the physical subspace, where P is a contraction. Use the same letter for that kernel below.

For $0<s<\tau$ introduce the ambient heat convolutions of Haar densities

$$
    \chi_s=\gamma_s*(B r),\qquad
    h_s=\frac{\gamma_s*(B r u)}{\chi_s},\qquad
    \mathcal E_s=\int \chi_s\chi_{\tau-s}\|\nabla h_s\|^2\,dz.
$$

These are actual conditional electric observables of a split temporal plaquette. The density of the split relative to ambient Lebesgue measure is $\chi_s\chi_{\tau-s}/Z_r$, where $Z_r=\langle r,Pr\rangle$. Given the split variable, $h_s$ is the conditional mean of the endpoint vector. Differentiate using the heat generator $\Delta/2$ and integrate by parts. The backward heat equation for $\chi_{\tau-s}$ gives

$$
    -\frac{d}{ds}\int\chi_s\chi_{\tau-s}\|h_s\|^2\,dz=\mathcal E_s .
$$

At zero noise one obtains $Z_r$ by recovery of the original endpoint; this follows first for continuous u by consistency of vanishing Gaussian error on the compact support and then by L² approximation with respect to the endpoint law. At $s=\tau/2$ the integral is $\sum_i w_i\langle\psi_i,P\psi_i\rangle=\operatorname{Tr}\rho P$. Hence for the actual Hamiltonian $H=-a^{-1}\log P$

$$
 \boxed{\quad
    \int_0^{\tau/2}\mathcal E_s\,ds=Z_r-\operatorname{Tr}\rho P
        \le 1-\operatorname{Tr}\rho P\le a\operatorname{Tr}\rho H .
 \quad}                                                     \tag{R12}
$$

The identities extend to countable ensembles by the same L² bounds. On a fixed physical box the right hand side tends to zero for a Gibbs family including the vacuum, at any fixed positive physical time with the finite ordinary upper bound at half that time. In fact convexity of the restricted log trace gives an energy bound $2\log Z_{\rm all}(t/2)/t$ in physical units, and §7 improves that on the large boxes.

There is a sharp contrast with continuing the noise independently after the midpoint. This continuation is a measurement on the same Wilson pair, not a further physical transfer. Put $p=\chi_{\tau/2}^2/Z_r,\ h=h_{\tau/2}$, then $p_u=\gamma_u*p,\ h_u=\gamma_u*(p h)/p_u$ for additional variance $u>0$, using u here only as the scalar noise parameter. The same calculation with forward heat flow gives

$$
   -\frac{d}{du}\int p_u\|h_u\|^2=\int p_u\|\nabla h_u\|^2 .
$$

At infinite variance the output has forgotten the input and the conditional mean is the constant $\bar h=\int p h$. Moreover $Z_r\bar h_i=\sqrt{w_i}\langle r,P\psi_i\rangle$ up to conjugation. Thus

$$
   Z_r\int_0^\infty du\int p_u\|\nabla h_u\|^2
       =\operatorname{Tr}\rho P-Z_r\|\bar h\|^2
       \ \ge\ \operatorname{Tr}\rho P-\frac{\|\rho\|}{Z_r}.    \tag{R13}
$$

In particular, if a block containing the Perron state has entropy defect $-\log\operatorname{Tr}\rho^2\ge d$, then $\|\rho\|\le e^{-d/2}$. On the ordered mesh limit (R13) costs at least $1-e^{-d/2}$, in precisely the case in which (R12) vanishes. No momentum or centre assumption is needed on the individual vectors beyond physical gauge invariance.

This cost cannot all hide at arbitrarily large additional noise compared with $\sqrt N$. The unconditional midpoint is a mixture of Gaussians of variance $\tau/4$ centred on $M=(x+y)/2$, from completing the two Gaussian squares. The endpoint vector has norm one and is invariant under the simultaneous site gauges. After extra variance u let $q=\gamma_{\tau/4+u}$. For two independent true pairs with centres M and M' the product of their likelihood ratios integrated against q is $\exp(\operatorname{Re}\langle M,M'\rangle/(\tau/4+u))$. Inserting an independent Haar rotation at every site of the first pair leaves its law and the endpoint vectors unchanged. The real scalar product with the rotated M has mean zero. Changing one site rotation alters at most six terms each by at most 6, since every link norm is at most $\sqrt3$. Successive conditional Hoeffding bounds for the independent rotations give

$$
    1\le\mathbb E_g e^{\operatorname{Re}\langle gM,M'\rangle/(\tau/4+u)}
      \le \exp\big(C N/(\tau/4+u)^2\big).
$$

Consequently $\int\|p_u(h_u-\bar h)\|^2/q\le4[\exp(C N/(\tau/4+u)^2)-1]$ by expanding the pair expectation and subtracting the independent constant. Since $\|h_u-\bar h\|\le2$, Cauchy gives

$$
             \int p_u\|h_u-\bar h\|^2
           \le4\sqrt{\exp(C N/(\tau/4+u)^2)-1}.
$$

For each fixed d a sufficiently large $C_d\sqrt N$ therefore captures at least half the integrated cost in (R13) for small mesh. The interval between the genuine half-step and this additional-noise scale is still very large. An estimate transporting the conditional electric derivative through it, with the true endpoint law, would address the collective trivial-block modes. The half-step estimate alone does not supply that transport.

## 11. Spatial path suppression on the actual Wilson prior

Use the Frobenius metric $|X|^2=-\operatorname{tr}X^2$ and normalized Haar on $SU(3)$. The diameter squared is at most $8\pi^2/3$, by the two nonzero vertices of its diagonal logarithm alcove. The letter d in this section denotes a path length. All the estimates are made prior to any extra exceptional masks. Conditioning on a further test of these same moving variables can break them.

### Moving an entire word at cost $1/d$

For a word of d distinct bonds, write its consecutive transports, in the chosen orientations, as $U_i$, and their prefixes $W_i=U_1\cdots U_i$, $W_0=1$. At fixed word value $W_d=h$, product Haar disintegrates into independent Haar on $W_1,\ldots,W_{d-1}$. The fibre change

$$
        W_i\longmapsto e^{(i/d)tX}W_i
$$

sends h to $e^{tX}h$ and preserves these conditional reference measures. Each bond in its original orientation moves by a constant-speed left or right geodesic of speed $|X|/d$: in the word orientation its multiplier is $W_{i-1}^{-1}e^{tX/d}W_{i-1}$. The multiplier axis is unchanged along the flow. Fixed factors between moving links can be absorbed in their left or right translations. Thus one may use any prescribed subset of d moving bonds of a longer word, if all other factors are held fixed.

For several edge-disjoint words use these changes independently. The log Wilson weight along this motion has second derivative at least

$$
                -24 b\sum_\gamma |X_\gamma|^2/d_\gamma .      \tag{R14}
$$

Indeed a plaquette loses at most b times the square of the sum of its incident speeds. This follows by the trace Cauchy inequality and unitarity, also for the second derivative on one factor. There are four factors per face, and each bond belongs to six faces. In a noncoplaquetted set of moving bonds the constant is 6 instead. Integrating out any other variables unchanged by the maps retains the lower bound for the log marginal: the second log derivative of an integral is the conditional mean of that derivative plus a nonnegative variance. This includes fixed arbitrary exterior fields on the full n-circle.

It follows that each conditional path product density f, given the untouched variables or any of their coarsenings and the other disjoint products, satisfies

$$
  \inf f\ge e^{-32\pi^2 b/d}\sup f,\qquad
               e^{-32\pi^2 b/d}\le f\le e^{32\pi^2 b/d}.
                                                            \tag{R15}
$$

Integrate (R14) from a maximum along the shortest geodesic. With d noncoplaquetted moving bonds the exponent is $8\pi^2 b/d$. This estimate is uniform over all values of the specified retained data. It requires no smoothness of an exterior and holds even when the path winds. For $d=b^{1/16}$ the inverse minorization is $e^{O(b^{15/16})}=a^{-o(1)}$. One should not multiply that loss over all the path labels.

### Simultaneous suppression

On a regular skeleton of straight segments with disjoint bonds of length d, choose their interior bonds, omitting the first and last. For $d\ge3$ no two chosen bonds lie in a common Wilson plaquette. Collinear consecutive bonds never lie on the same elementary plaquette, and on different segments the only possible meetings of perpendicular bonds are at the omitted ends. Parallel lines on the skeleton are separated by a full cell. Condition on all other bonds of the genuine thermal system. Each path product is then a translated product of at least $d-2$ independent increments, and these products are independent of one another **in that conditional law**. Each increment has a one-link log density with Hessian bounded below by $-6b I$, independently of the held values.

For general disjoint words one can also choose many noncoplaquetted moving letters simultaneously if every word is sufficiently long. The conflict graph has maximum degree ≤18. Color its square greedily with at most $1+18^2$ colors, and assign independent continuous priorities to its vertices. Keep only the strict local minima, which form an independent set. Each letter is kept with probability at least $1/19$. For each word take a largest square-color class, of size at least $d/325$; its keep events are independent, since their closed one-step neighborhoods are disjoint. The probability of keeping fewer than $d/(2\cdot19\cdot325)$ letters on that word is at most $\exp[-d/(8\cdot19\cdot325)]$ by the binomial tail. The event reads only priorities at that word and its neighbors. For words of comparable length the number of dependent bad events is at most $C d$, independently of the number of words, since the words are disjoint. The elementary symmetric local lemma gives a simultaneous selection for all sufficiently large d. Equivalently, for variable lengths partition longer words into comparable successive pieces and apply the same proof to those pieces. No probability in this auxiliary choice is charged to the Wilson integral.

For any independent sequence with $\nabla^2\log k_i\ge-C b I$, the same prefix change gives lower log-Hessian bound $-C b/d$ and ratio $\inf f/\sup f\ge e^{-C'b/d}$ on a d-fold convolution. Take $d_0=\lceil C'b\rceil$. For lengths at least $d_0$ the normalized density is between $e^{-1}$ and e. Split into $k=\lfloor d/d_0\rfloor$ such chunks, adjoining leftover increments by convolution. Each complete chunk admits a Haar summand of weight $e^{-1}$. Therefore

$$
        \|f-1\|_\infty\le(e-1)(1-e^{-1})^{k-1},\qquad k\ge1 .
$$

Use d equal to the actual number of moving bonds for this formula. If the respective bounds are $\epsilon_i$, the joint density of every disjoint family in the conditional law has total variation distance from product Haar bounded by

$$
            \tfrac12\sqrt{\exp(\sum_i\epsilon_i^2)-1} .        \tag{R16}
$$

This follows by multiplying $1+\|f_i-1\|_2^2$ and comparing with the constant density. Uniform conditional estimates pass to a mixture by convexity, without tensorizing after marginalization. In particular for N products and desired TV error $\eta<1$, lengths $C b(1+\log(N/\eta))$ suffice. For a fine-grid polynomial count in $a^{-1}$ this is $O(b^2)$ even at any fixed power accuracy in a. The result is a statement on the actual observed products, not a reconstruction of smeared gauge fields from them.

The same concentration estimates hold for the polar products of the ambient split in §10. Conditional on the original endpoints the matrices are independent Gaussians of means of norm at most $\sqrt3$ and covariance $s(\tau-s)/\tau$ at split s. On $\tau/4\le s\le\tau/2$ this variance $\sigma^2$ is comparable to $1/b$. Take the polar unitary and divide by a measurable cube root of its determinant; the projection is equivariant under left and right $SU(3)$, and homogeneous on positive rays. For the zero-mean isotropic Gaussian its direction is Haar. Write Z for one Gaussian matrix of mean M. A left translation of the polar output is implemented by left translation of Z. Along $e^{tX}Z$, the second derivative of the Gaussian log density is bounded below by $-|X|^2 |Z||M|/\sigma^2$. Given the polar output, radial integration by parts gives

$$
     \mathbb E[|Z|^2\mid{\rm polar}]
      =18\sigma^2+\mathbb E[\operatorname{Re}\operatorname{tr} Z^\dagger M
                                  \mid{\rm polar}].
$$

The radial density on each ray is $r^{17}$ times its Gaussian exponential. Thus the conditional first moment is uniformly bounded even for singular M. Integrate the translated density on each fibre and retain the positive log-derivative variance to get $\nabla^2\log k\ge-Cb I$. Neither a bound on the derivative of the polar map nor a condition number of M is needed.

## 12. Independent full SU(3) heat increments on every Wilson link

The lead Codex analysis’s two Gaussian splittings give an exact decoupling into bounded-parameter one-link problems off a controlled exceptional event. The following full-group resolvent argument then works on $SU(3)$ itself. The mean noise time is of order $1/b$, not $1/b^2$. The construction is at the actual gauge weight and does not change the original link marginal.

### Decouple the full Wilson density

Use the real Frobenius inner product $\langle A,B\rangle=\operatorname{Re}\operatorname{tr}AB^\dagger$ on the 18 real matrix components, and let $\gamma$ be standard normal there. Write any plaquette as $AB^\dagger$, with A and B products of two oriented links on the two paths between opposite corners. Then

$$
 e^{-b(3-\operatorname{Re}\operatorname{tr}AB^\dagger)}
     =\int e^{-6b+\sqrt b\langle \sigma,A+B\rangle}\,d\gamma(\sigma).
$$

Conditional on the links, the first auxiliaries on different plaquettes are independent Gaussians of means $\sqrt b(A+B)$, of norm at most $2\sqrt{3b}$. For each of its two paths write the path as $UV$, set $\lambda=\sqrt b\,\|\sigma\|_F$, and define the real linear map $J_\sigma(V)=\sigma V^\dagger/\|\sigma\|_F$. Its operator norm in the Frobenius metric is at most one, and its value on any unitary V has Frobenius norm one. The second exact split is

$$
   e^{\sqrt b\langle\sigma,UV\rangle}
      =\int e^{-2\lambda+
                \sqrt\lambda\langle \zeta,U+J_\sigma(V)\rangle}
                                                  \,d\gamma(\zeta).
$$

When $\sigma=0$ the identity is 1 on each side and the map can be assigned arbitrarily. In checking the constant use $\|U\|_F^2=3,\ \|J_\sigma(V)\|_F^2=1$. Given the links and the first auxiliaries the two second draws per plaquette are independent with the stated means $\sqrt\lambda(U+J_\sigma(V))$. Inverses on oriented links are real linear adjoints of their matrices and cause no additional factor.

Given **all** the Gaussian auxiliaries, the entire set of links is independent with Haar densities

$$
      q_{H_e}(U)=Z(H_e)^{-1}\exp\langle H_e,U\rangle .
$$

The remaining factors depending only on auxiliaries are retained in their actual marginal law. For $C_1>2\sqrt3,\ C_2>(1+\sqrt3)\sqrt{C_1}$ call a plaquette good if $\|\sigma\|\le C_1\sqrt b$ and both second draws satisfy $\|\zeta\|\le C_2\sqrt b$. Each link incident only to good plaquettes has

$$
                     \|H_e\|_F\le C b,\qquad C=6\sqrt{C_1}C_2 .
$$

Indeed it receives only one term from each of six faces, possibly with an adjoint of the contraction $J_\sigma$. If there are $N_p$ plaquettes, the probability of any failure is at most

$$
  2^9 N_p\left[
   e^{-(C_1-2\sqrt3)^2b/4}
       +2e^{-(C_2-(1+\sqrt3)\sqrt{C_1})^2 b/4}\right] .        \tag{R17}
$$

Use $\mathbb E e^{\|G\|^2/4}=2^9$ for standard dimension 18 and sample in the above order, requiring the first bound before pricing the second. At fixed physical volume $N_p=O(a^{-4})$ and $b\sim 11\log(1/a)/(4\pi^2)$; any fixed power accuracy $O(a^D)$ is attainable by fixing $C_1,C_2$ sufficiently large once. This is not a uniform small probability for an infinite torus at fixed mesh. For a prescribed family of bad plaquettes one can also multiply their conditional failure bounds given the links, since the auxiliary triples on separate plaquettes are conditionally independent. The all-good event is a function of the Gaussian auxiliaries alone. Conditioning on it therefore does not change the product law of links at fixed auxiliaries.

### A common resolvent clock of order $1/b$

Use an orthonormal basis of skew-Hermitian traceless matrices in $-\operatorname{tr}X^2$, left derivatives $D_j$, and $\Delta=\sum_{j=1}^8 D_j^2$ with nonpositive spectrum. Heat time below uses $e^{t\Delta}$, not $e^{t\Delta/2}$. For a real analytic function V put

$$
  \|V\|_r=\sum_{n\ge0}\frac{r^n}{n!}
                    \sum_{|I|=n}\|D_I V\|_\infty,\qquad
  G_V(r)=\sum_j\|D_j V\|_r=\partial_r\|V\|_r .
$$

These are sums over all ordered words; no commuting of derivatives is necessary. Ordered Leibniz gives a submultiplicative norm, including at the smaller radii used below. Start from $V=b^{-1}\log q_H$. For $\|H\|\le Cb$, each positive-order derivative of the linear trace divided by b has magnitude ≤$\sqrt3 C$, since a unit generator has operator norm ≤1. Thus $G_V(1/8)\le M=1+8\sqrt3 C e$, with e here Euler's number.

Choose $c=1/[8(M+1)^2]$, $s=c/b^2$, $m=\lfloor b/16\rfloor$. For $q=e^{bV}$ make one update $q^+=(1-s\Delta)q$. Formally, and exactly provided the logarithm exists,

$$
  V^+=V+b^{-1}\log(1-cA),\qquad A=\sum_j(D_j V)^2+b^{-1}\Delta V .
$$

Suppose $G=G_V$ satisfies $G(r)\le M$ at the current radius. Write $u=r-1/b$, $J=G(r)-G(u)$. Nonnegative series coefficients give

$$
 J\ge G'(u)/b+G''(u)/(2b^2),\qquad
 \|A\|_u\le G(u)^2+G'(u)/b\le M^2+M.
$$

In particular $q^+>0$ and its real logarithm is given by the absolutely convergent norm series. Differentiating that series with the ordered Leibniz rule gives

$$
  G_{V^+}(u)\le G(u)+
    \frac{c}{1-c(M^2+M)}
           \left(\frac{2M G'(u)}b+\frac{G''(u)}{b^2}\right)
     \le G(u)+J=G(r).
$$

The last step uses $2c(M+1)/(1-c(M^2+M))\le1$. Thus every update preserves positivity and the same gradient budget, paying radius $1/b$ each time. At m updates there remains radius at least $1/16$. Haar integral is preserved by each update. This proves that

$$
       q_{H,m}=(1-s\Delta)^m q_H
$$

is a positive probability density for every good one-link field, with all constants uniform over its allowed H. No infinitesimal assumption on the actual link or a preferred $SU(2)$ direction is needed.

Since $(1-s\Delta)^{-m}$ has multiplier $(1+s\lambda)^{-m}$ on $-\Delta=\lambda$, the exact inversion is

$$
   q_H=\mathbb E_{\tau} e^{\tau\Delta}q_{H,m},\qquad
        \tau\sim\operatorname{Gamma}(m,\text{scale }c/b^2).
                                                               \tag{R18}
$$

Thus draw independent latent matrices with densities $q_{H_e,m}$ given the auxiliary variables, then multiply by independent **whole-group** heat increments with independent identical clocks. Their mean is $mc/b^2\sim c/(16b)$. The clocks are independent of the auxiliaries and all latent values. On exceptional links one may simply keep the original conditional sample, with no error in the actual law. Equivalently, for a bounded test price the global exception with (R17). A single resolvent at time $c/b$ generally fails since $\Delta q_H/q_H$ can be of order $b^2$ along a steep slope. The large shape parameter in (R18) avoids this obstruction.

### The joint latent gradient, priced only once

Let f be a Hilbert-space-valued reading of any number of disjoint path products of the noisy links, with lengths $d_\gamma$ measured in distinct moving letters. Other variables may be used if retained independently of the final increments on those letters. Condition on all Gaussian auxiliaries, all latent matrices and all untouched data. A reversed letter or a conjugation along the path preserves the central heat law. Thus at fixed clocks the conditional averaging operator on the latent products W is

$$
        T_{\boldsymbol\tau}=\prod_\gamma e^{\tau_\gamma\Delta_\gamma},
  \qquad  \tau_\gamma\sim\operatorname{Gamma}(m d_\gamma,c/b^2)
$$

with independent product clocks, provided all selected letters are good. No Haar or product hypothesis is needed on the **unconditioned** W. For an independent measurement g made on the untouched part (for instance the corresponding reading on the neighboring temporal slice), its conditional mean-square prediction cost bounds the conditional variance of f.

On the compact group with this bi-invariant metric the Ricci curvature is nonnegative. More directly, left derivatives commute with the heat operator. Write $T_\lambda=\prod_\gamma e^{\lambda\tau_\gamma\Delta_\gamma}$, for $\lambda\in[0,1]$. Differentiating $T_\lambda\|T_{1-\lambda}f\|^2$ and using Jensen on each derivative gives the pointwise reverse Poincaré inequality

$$
   2\sum_\gamma\tau_\gamma
           \|\nabla_\gamma T_1 f(W)\|^2
       \le T_1\|f\|^2(W)-\|T_1 f(W)\|^2 .
$$

Approximation extends it to bounded measurable readings. For the clock average $\bar f=\mathbb E_{\boldsymbol\tau} T_1 f$, use weighted Cauchy with the *exact* inverse moment $E[1/\tau_\gamma]=b^2/[c(m d_\gamma-1)]$. For $m\ge2$ this gives

$$
 \boxed{\quad
 2\sum_\gamma \frac{c(m d_\gamma-1)}{b^2}
       \mathbb E\left[1_{\rm good}
                         \|\nabla_\gamma\bar f(W)\|^2\right]
         \le\mathbb E\left[1_{\rm good}\|f-g\|^2\right].
 \quad}                                                       \tag{R19}
$$

The indicator and any path selection used here must be measurable before drawing the moving increments. The gradient varies the product coordinate of the fixed reading, with the other inputs fixed. There is no differentiation of a field-dependent selector. For variable functions specified by other retained inputs, freeze those inputs in this calculation. The clock average can be differentiated in weak form by this same finite inverse-moment bound. Also $E[1_{\rm good}\|f-\bar f\|^2]\le E[1_{\rm good}\|f-g\|^2]$ by conditional projection. Neither a claim of smoothness of the original discontinuous reading nor a separate cost for each word is required.

In particular, if f approximates the original amplitude $u(X)$ with mean-square error $\varepsilon$, and g predicts that amplitude with mean-square error $\delta$, the entire right side is at most $2(\delta+\varepsilon)$. The measurement g must be on variables not using the selected increments, including when a temporal collar is in use. For clarity about the true circle, take weights proportional to $\lambda_i^{n-1}$ and cut variables X,Y at distance one. In temporal gauge their joint integral is the split measure of §10 before the Gaussian midpoint, multiplied by $\langle u(X),u(Y)\rangle Z_r/k$, where $k=Z_n/Z_{n-1}=\operatorname{Tr}\rho P$. Use a real eigenbasis for the full Wilson kernel. The scalar product is between zero and one by kernel positivity and Cauchy. Thus the actual mean square error for $g=u(Y)$ is at most $2(Z_r-k)/k\le2(1-k)/k$, of order $a\operatorname{Tr}\rho H$ for k close to one. The Gaussian auxiliary construction can equivalently be made on the original gauge variables since these amplitudes are site-gauge invariant. On an exceptional event a unit vector costs at most four in squared error against another unit vector. For projected approximants use the unit-ball projection when a pointwise bound is needed.

For long words there is an alternative interpretation as erasing a whole family. A fixed good heat-time chunk of length at least one has density bounded below by a positive constant on the compact group. The Gamma clock law gives such a chunk with probability bounded below uniformly once the word length is at least $C b$. Each chunk then contains a Haar summand of fixed weight. At length $d\gg b\log N$, a union over N paths leaves an arbitrarily accurate common product Haar part conditional on every latent sample. If $f$ predicts a background vector g with squared error $\Delta$, and a common conditional product law independent of the background has weight at least $\eta$, dropping the complementary part gives an estimator of g from the retained data alone with squared error ≤$\Delta/\eta$ by averaging f against the common law. This charges one projection error. At short length use (R15) on the original measure, or the heat component with its small-time lower bound; a one-word common part of order $\exp(-Cb/d)$ is affordable. Its product over a large short-word family need not be affordable.

For a skeleton with $d=b^{1/16}$, (R19) controls the total squared gradient on the smoothed latent products by $O(b^{15/16})(\delta+\varepsilon)$. Thus an $a^{1-o(1)}$ loss still has that power after this step. An auxiliary mask depending on the moving increments can destroy the product identity; it must be estimated separately before applying (R19). The latent prior after averaging the Gaussian fields can have long-range correlations. A bound on its unconditional Poincaré constant, or an iterative transfer of (R19) back to it with a total loss below $1/a$, has not been proved here.

## 13. Exact unexceptional polymer deconvolution on the original lattice

The following verifies the lead Codex analysis’s new labelled construction and derives the latent action's quadratic stability. Use positive links with a fixed orthonormal Lie basis under $-\operatorname{tr}X^2$, the nonpositive Laplacian $\Delta_e=\sum_i D_{e,i}^2$, and $V=\sum_p\operatorname{Re}\operatorname{tr}U_p$. Constants independent of the links are immaterial. Set $m=\lceil b\rceil,\ s=c/b^2,\ b\ge1$. There are m distinct labels at each link. For every subset S of these labels put

$$
 q_S=\left(\prod_{\ell\in S}(1-s\Delta_{e(\ell)})\right)e^{bV},\qquad
 F_S=b^{-1}\log q_S.
$$

There is a numerical $c_*>0$ such that these densities are strictly positive for $0<c\le c_*$, uniformly over all volumes and b. Moreover $F_S-V$ has a real, gauge-invariant interaction list with exponentially summable site hits of size $O(c)$, including any prescribed fixed number of derivatives. The exponent in lattice units can be increased in advance by decreasing $c_*$. For the complete set the list may be symmetrized under translations and signed coordinate transformations.

Fix a total order on labels. Expand the product, with two ordered slots of a common color at every selected label. The identity

$$
  e^{-bV}D_1\cdots D_k e^{bV}
        =\sum_{\pi}\ \prod_{B\in\pi} b D_B V
$$

uses the original subsequence order inside B. It follows by adding one derivative at the left, hitting the exponential or one factor. No commuting of Lie derivatives at a common link is used. It is the evaluated coefficients of the different blocks that are scalar and commute. Expand each $D_B V$ in its plaquette choices. Its absolute plaquette sum is bounded by $C^{|B|}$, since a nonzero choice includes the link of the first letter and every differentiated bond must lie on that same plaquette. A fixed number of repeated visits on tiny periods can be charged by a factor at most four per letter.

Join the slots of each block by arrows to its first slot. For n selected labels the factor $s^n b^{|\pi|}$ is $c^n b^{-(2n-|\pi|)}$, with one inverse b per arrow. This includes arrows within one label. Regard a label with its two slots as one vertex and take connected components under these joins. All restrictions of the common order, colors, assignments and signs split exactly, even for interlaced components at the same link. A compatible family of components need only be disjoint **in labels**; a common geometric plaquette does not forbid two components whose derivatives landed on separate factors of the exponential. Conversely the union of such components fixes the original partition. Thus $q_S/e^{bV}$ is the independent-set gas of polymers of labels, with activities obtained by summing connected assignments.

Let D bound the number of links equal to a prescribed link or sharing an elementary plaquette with it. For a prescribed root label, count an embedded rooted plane spanning tree, with at most $(4Dm)^{n-1}$ choices. For each of its edges choose one directed slot arrow from at most eight possibilities and retain its $b^{-1}$. Invalid repeated arrows or choices not realizing a partition can be overcounted but are never required. Remaining slots have at most $2Dm$ available targets or no arrow. Their absolute sum is bounded by $(1+2Dm/b)^{2n}$. Absorb color choices and plaquette estimates into a fixed constant. Since $m/b\le2$, the absolute sum of size-n activities containing the root is ≤$(C_1 c)^n$. This estimate applies to every subset of labels at once.

Take the connected logarithm by expanding the pair exclusions $1-1_{\rm overlap}$. The alternating sum over connected graphs on any fixed list is bounded in absolute value by the number of spanning trees of its overlap graph, by partition into breadth-first tree intervals. If the hit sum of decorated subtrees below one root label is ≤1, the exponential series for the child list at polymer P costs at most $e^{|P|}$, since each child must hit some label of P. Thus after assigning a fixed length weight $e^{A\sum |P|}$, the root induction closes for sufficiently small c, with the hit at one prescribed label $O(c)$. The factorial denominators of repeated occurrences are the ordinary exponential series denominators after rooting. This works also after multiplying each activity by a scalar of modulus ≤2. The finite formal logarithm identity near scalar zero therefore exponentiates to the given gas throughout that disk. At the physical real scalar it is the exponential of a real absolutely convergent sum and strictly positive. Its integral equals the original partition since every term containing a Laplacian integrates to zero.

Each connected log cluster uses a connected union of at most $C\sum|P|$ elementary cells. Derivatives of any fixed total order only cost a polynomial in that length with a fixed-order factor; apply products of further ordered Lie derivatives directly to the plaquette terms. Summing over the $O(m)$ labels at a geometric hit and dividing by b gives the stated $O(c)$ weighted local bound. In addition, the difference $F_{S+\ell}-F_S$ has the bound $O(c/b)$ anchored at the particular newly included label. Only clusters containing that label are added. Gauge invariance holds for the full coefficients by the Casimir identity; individual terms in a localized decomposition can be Haar projected under gauge changes, preserving their supports and the fixed-order estimates.

Finally the complete residual density gives an exact independent heat increment per link, with **no** discarded field configuration:

$$
 e^{bV}=\prod_e(1-s\Delta_e)^{-m}\,q_{\rm full}
       =\mathbb E_{\boldsymbol\tau}
                     e^{\sum_e\tau_e\Delta_e}q_{\rm full},\qquad
      \tau_e\ \hbox{independent }\operatorname{Gamma}(m,s).
$$

In particular (R19) now applies without the indicator when the selection is independent of the selected final increments. It does not impose a product law on the latent links.

## 14. Local stability of the latent action

Let $A_S=-\nabla^2 F_S(1)$ on link Lie coordinates, $A=A_\emptyset=d_1^\dagger d_1$ for the lattice curl with the chosen trace metric, and $P_e$ the orthogonal projector to the colour coordinates of one link. All $F_S$ have vanishing first jet at identity by invariant colour. Let $D_S=\sum_{\ell\in S}P_{e(\ell)}$ count the used labels at each link. In a uniform exponentially weighted row/column norm one has

$$
        A_S=A(I-(2c/b)D_S A)^{-1}+O_{\exp}(1/b).
                                                            \tag{R20}
$$

No extensivity factor is hidden in this estimate. In particular the full quadratic dispersion, to leading order, is $A(I-2cm A/b)^{-1}$, with positive denominator for small fixed c. This is a change to the whole ultraviolet dispersion. Treating the latent density as the ordinary Wilson trajectory at the same lattice spacing would be unwarranted.

Here are details. Adding a label at e gives the exact log update

$$
 F_+=F_S+b^{-1}\log(1-c\{|\nabla_e F_S|^2+b^{-1}\Delta_e F_S\}).
$$

At zero field the scalar denominator is $1+O(c/b)$. Differentiating twice, using vanishing first jets and the uniform fourth-order localized derivatives of §13, gives

$$
        A_+=A_S+(2c/b) A_S P_e A_S+O_e(b^{-2}).
$$

Here $O_e(b^{-2})$ has matrix entries bounded by $C b^{-2}\exp[-\nu(d(i,e)+d(j,e))]$ for some fixed positive rate. Every derivative of the Laplacian term carries the e anchoring, and the leading square differentiated twice is the displayed product. At a stationary point the left and normal coordinate Hessians agree. Replacing the leading updated matrix by $A_S(I-(2c/b)P_e A_S)^{-1}$ changes the answer by another $O_e(b^{-2})$.

For matrices write $T_D(X)=X(I-(2c/b)D X)^{-1}$. The identity $T_D T_{D'}=T_{D+D'}$ needs no inversion of X. Take c small in a fixed exponentially weighted row and column norm so the Neumann inverses exist uniformly, using $m/b\le2$. Put $R_S=T_{-D_S}(A_S)$. Then

$$
                 R_+-R_S=O_e(b^{-2}),
$$

since subtracting two resolvents sandwiches the old difference between two uniformly exponentially localized matrices. One may decrease the rate once here, as the same original bounds are used at each step. Summing these anchored errors over at most m visits per site has row and column norm $O(1/b)$. Apply $T_{D_S}$ back at the end to get (R20).

For the full S, the error is translation and signed-coordinate invariant and annihilates lattice gradients. In midpoint Fourier coordinates the inversion symmetry makes it even, and its second momentum derivatives are $O(1/b)$ by the weighted norm. On the finite torus use a symmetric lift of displacements, averaging all nearest lift choices, with the appropriate half-link offsets. This defines an even interpolant with the stated derivatives and agrees at the periodic momenta up to the link-centre phases. The zero-momentum tensor is diagonal by separate reflections. Gauge invariance kills each diagonal component at the smallest nonzero momentum on its own axis. Thus the zero-momentum residue is at most $C/(b L_{\min}^2)$, where $L_{\min}$ is the shortest native side. For bounded aspect ratio the error on every nonzero mode is $O(\widehat p^2/b)$, a relative $O(1/b)$ cost on the transverse space. This uses the symmetry only at the full set of labels. It does not assert an exact identity of the nonlinear kinetic coefficient after a Wilson step.

## 15. An exact backward conditional transport of arbitrary marks

Let $\mu_S$ be the normalized density from §13. The partition is the same at every S. For one label at i let $R_i=(1-s\Delta_i)^{-1}$, $s=c/b^2$, and define

$$
        B_i f=q_S^{-1}R_i(q_+ f),\qquad +=S\cup\{\ell\}.
$$

This is the actual conditional expectation of a mark on the less noisy field Y given the noisier X: Y has law $\mu_+$, and X is obtained by independent heat motion on link i for one exponential clock. In particular $B_i1=1$, and B is an L² contraction from $\mu_+$ to $\mu_S$. Products telescope through the intermediate q factors and depend only on the subset difference. It is also the exact positive resolvent

$$
       B_i=\left[1-\alpha_i
                \{\Delta_i+2\nabla_i\log q_S\cdot\nabla_i\}\right]^{-1},
           \qquad \alpha_i=s q_S/q_+ .
$$

Indeed apply $1-s\Delta_i$ to $q_S B_i f$ before dividing by $q_+$. The product-valued normalization is essential. The multiplier $\alpha_i$ is $O(s)$, with relative derivatives exponentially localized about i.

### Single-step scores and gradient comparison

Write $U_S=\log q_S$, $G_j(f)=(\mathbb E_{\mu_S}|\nabla_j f|^2)^{1/2}$ with the source or target measure of the function understood. A left derivative at any bond j, including $j=i$, commutes with the forward heat operator. Thus exactly

$$
 \nabla_j B_i f=B_i\nabla_j f+
            \operatorname{Cov}_{B_i}(f,\nabla_j U_+).
$$

For vector marks the covariance is componentwise. The conditional score variance obeys, at every X,

$$
       \operatorname{Var}_{B_i}(\nabla_j U_+)
                \le C c\, e^{-2\nu d(i,j)}.                   \tag{R21}
$$

To see this, the Lipschitz bound in the moving link is $C b e^{-\nu d(i,j)}$ by §13. The one-link posterior has conditional second moment of squared-distance type $\mathbb E_{B_i}d_G(X_i,Y_i)^2\le C s$. Here and below $d_G$ is geodesic distance in the group. Indeed the conditional measure relative to one unweighted resolvent step has density between $e^{-C c-Cb d_G}$ and $e^{C c+Cb d_G}$, by the uniform score and the log increment. The unweighted step obeys $\mathbb E\exp(\eta d_G/\sqrt{s})\le C$ for some fixed $\eta>0$. For an elementary proof apply the heat equation to $\exp[\delta\sqrt{1+\|U-1\|_F^2/s}]$; the Laplacian is at most $C(\delta+\delta^2)/s$ times that function by bounded derivatives of the embedding. First take δ small and integrate the resulting heat bound against the exponential clock of mean s. Geodesic and chord distance are uniformly comparable. Then take c small so $Cb\sqrt s=C\sqrt c$ lies well within this exponential reserve. This proves (R21).

With $\ell_i(f)=\|f\|_{\mu_+}^2-\|B_i f\|_{\mu_S}^2$, conditional Cauchy gives

$$
 \|\nabla_j B_i f-B_i\nabla_j f\|_{L^2(\mu_S)}
       \le C\sqrt c\, e^{-\nu d(i,j)}\sqrt{\ell_i(f)} .        \tag{R22}
$$

Moreover $\ell_i(f)\le C s G_i(f)^2$. For this use the candidate estimator $f(X)$. Compare $f(Y)$ and $f(X)$ along the shortest left geodesic for the independent multiplier taking Y to X. Integrating its squared derivative costs squared distance times the averaged $|\nabla_i f|^2$; the density ratio of $\mu_+$ under any intermediate translation is at most $e^{C b d_G}$. The same exponential reserve gives the bound. Thus

$$
             G_j(B_i f)\le G_j(f)
                      +C(c/b)e^{-\nu d(i,j)}G_i(f).
$$

These estimates require no restriction to a particular representation, jet order or factorization of f.

Group the backward steps in m rounds, visiting each link at most once per round. Let K denote the nonnegative matrix $C e^{-\nu d(i,j)}$ and use a smaller fixed spatial exponential rate in matrix products. One ordered round is dominated entrywise by $I+\sum_{k\ge1} (c K/b)^k$: each ordered sublist has a distinct sequence of sites and the unrestricted sum only adds positive terms. Over m rounds this gives a matrix $I+O_{\exp}(c)$ in weighted row and column norm. The resulting comparison for the full backward map B is

$$
       G_j(B f)\le G_j(f)+C c\sum_i e^{-\nu' d(i,j)}G_i(f).
                                                               \tag{R23}
$$

For the forward clock average T, Jensen and commutation give $G_j(Tf)\le G_j(f)$ from the physical to latent norm. In particular the Dirichlet forms on the two ensembles compare in both directions along the actual conditional maps. Summing (R22) directly gives another bound with the *one total loss*, since $\sum\ell_i=\|f\|^2-\|Bf\|^2$ by telescoping. For any deterministic set D of output gradient positions,

$$
 \sum_{j\in D}\|\nabla_j Bf-B\nabla_j f\|^2
    \le C c b\sum_{\text{steps at }i}
              e^{-\nu' d(i,D)}\ell_i .
$$

This follows by weighted Cauchy at each j, with at most m visits per site, and uses the L² contractions intervening between the commutators.

### Deterministic localization for a bounded, possibly nonsmooth mark

If f is supported on latent links A, first integrate out all non-A labels. Their forward kernels leave f fixed in the Bayes numerator by product structure. Equivalently, in the backward product do all non-A steps first; each of them sends f to the identical f on the partially deconvolved measure. Then only the labels in A must be traversed. For j outside A the initial derivative is zero. Pointwise (R22) before spatial integration reads

$$
 |\nabla_j B_i h|\le B_i|\nabla_j h|
               + C\sqrt c\, e^{-\nu d(i,j)}
                            (\operatorname{Var}_{B_i}h)^{1/2}.
$$

Propagate by the remaining conditional kernels. At each fixed external X the propagated conditional variances telescope to the single variance $B|f|^2-|Bf|^2$, by the law of total variance along the backward chain. Weighted Cauchy, with only i in A and at most m visits, proves

$$
  |\nabla_j B f(X)|^2
      \le C c b\left(\sum_{i\in A} e^{-2\nu d(i,j)}\right)
                    [B|f|^2(X)-|Bf(X)|^2],\qquad j\notin A .  \tag{R24}
$$

For bounded Borel f this differentiation is legitimate directly in the posterior formula because j is external to every moving coordinate. In particular changing all links at distance at least r from A changes the output by at most $C\sqrt{cb}\,|A|e^{-\nu''r}\|f\|_\infty$, uniformly in the torus. One may use the sum of the exponentials after first taking square roots individually. This is a true localization of the projected insertion independent of any event or unproved correlation estimate in the latent law. It does not localize a mark that itself already depends on the entire cut.

## 16. Exact isometry with arbitrary simultaneous derivative marks

The polynomial deconvolution has a stronger dynamical consequence than a first-gradient estimate or a Bochner comparison for one frequency. Fix a set S of labels with any occupations $0\le n_i\le m$. Let $T_S=\prod_{\ell\in S}R_{i(\ell)}$ and $g=T_S f$, where f is a physical (possibly Hilbert-valued) mark. For one forward step $h=R_i f$, integration by parts on its single Haar link gives the exact identity

$$
 \|f\|_{\mu_D}^2
  =\|h\|_{\mu_{D+\ell}}^2
    +2s\|\nabla_i h\|_{\mu_D}^2
    +s^2\|\Delta_i h\|_{\mu_D}^2 \qquad(\ell\notin D).
$$

Indeed expand $|h-s\Delta_i h|^2$, and move the Laplacian of $|h|^2$ onto $q_D$. No nonlinear Hessian bound or discarded sign enters.

Iterate this formula, visiting each label of S once in one fixed order. At a derivative branch leave its label **out** of the density. Because the forward resolvents commute with every ordered left derivative and link Laplacian, all final terms involve the same g. For disjoint subsets $I,J\subseteq S$, write $D_I$ for the array of ordered first derivatives indexed by I (sum the squared norms over all colors). The relative order is inherited from the iteration, with later derivatives acting on earlier ones. Put $\Delta_J=\prod_{\ell\in J}\Delta_{i(\ell)}$. Then

$$
 \boxed{\quad
   \|f\|_{\mu_\emptyset}^2
    =\sum_{I\cap J=\varnothing,\ I,J\subseteq S}
       (2s)^{|I|}s^{2|J|}
       \|D_I\Delta_J T_S f\|_{\mu_{S\setminus(I\cup J)}}^2 .
 \quad}                                                     \tag{R25}
$$

This is an isometry into an explicit orthogonal direct sum. Its bilinear version holds by polarization. All entries use the same physical scalar normalization. The argument first applies to smooth functions, then by closure to L² using the identity and the boundedness of the resolvent maps at each fixed regulator. It also holds with the nonmoving links pinned at **any** values, if only labels on moving links are used. The conditional normalizing integral over those links is common for all the displayed densities.

The nonempty terms together equal the one loss
$\delta_S(f)=\|f\|^2-\|T_S f\|^2=\mathbb E\operatorname{Var}(f(X)\mid Y)$.
The density of each summand relative to $\mu_S$ is between $\exp(\pm Cc(|I|+|J|))$ by the per-label log bound. Keeping only first-derivative markings and summing over choices at each site gives, for every nonzero multi-index $0\le k_i\le n_i$, the simultaneous estimate

$$
 \sum_{\mathbf k\ne0}
      \left[\prod_i \binom{n_i}{k_i}
                 (2s e^{-Cc})^{k_i}\right]
      \left\|\Big(\prod_i D_i^{(k_i)}\Big) g\right\|_{\mu_S}^2
     \le\delta_S(f).
$$

Here $D_i^{(k)}$ denotes the complete ordered array, not the k-th power of a commuting gradient. At each full site and $k_i\le m/2$ the weight is at least $(c e^{-Cc}/b)^{k_i}/k_i!$. In particular all these mixed gradients of the localized mark are paid **jointly** even when their supports vary throughout spacetime. This is not a summation of separate upper bounds on individual marks.

There are two further useful consequences.

1. A spatial or temporal translate of a physical cylinder maps under (R25) to components whose derivative marks lie in the translated support. For f,g the common components with nonempty marks must lie in the intersection of their supports. For disjoint supports exactly the zero-mark pairing remains. More generally, if $f_1,\ldots,f_k$ have arbitrary overlapping supports and are separately close in ordinary Wilson L² to a common u, the sum of the squared norms of **all** components of u whose marks are not contained in the common intersection is bounded by $\sum_j\|u-f_j\|^2$. This follows by assigning each component to one witness of noncontainment and applying the isometry once per witness. No spatial multiplicity appears beyond the given approximation errors.
2. The optimal posterior lift back to the physical law is $v=B_S T_S f$, where $B_S=T_S^*$ with the two actual densities. It satisfies $\|f-v\|^2\le\delta_S(f)$ because $0\le B_S T_S\le I$. For all m labels at every site of a specified region A, (R23) and (R25) imply

$$
   \sum_{j\in A}\|\nabla_j v\|_{\mu_\emptyset}^2
                   \le C(b/c)\,\delta_S(f).
$$

Indeed only sites in A move during the transport, so the comparison restricted to A uses no input derivative outside A. All inequalities hold fibrewise at fixed outside values. Conversely for smooth f,

$$
        \delta_S(f)\le C(c/b)\sum_{j\in A}
                                       \|\nabla_j f\|_{\mu_\emptyset}^2 .
$$

For a single forward step bound its lost variance by the squared increment along the independent one-link resolvent step with latent input $\mu_+$. The same geodesic argument as after (R22) bounds this by $Cs G_i(f)^2$ with the original input norm, using the ratio $\mu_+/\mu_S\le e^{Cc}$. Subsequent forward smoothing contracts each remaining gradient norm. Sum the losses once over labels. Optimizing over $f=f_0+(f-f_0)$, using $\delta_S\le\|\cdot\|^2$ on the second term, gives two-sided comparability with the bounded form

$$
    \left\langle f,\frac{(c/b)L_A}{1+(c/b)L_A} f\right\rangle,\qquad
    L_A=\sum_{i\in A}\nabla_i^*\nabla_i
$$

of the **actual conditional** Wilson diffusion. The lower comparison follows by testing the quadratic infimum with the specified lift v. Unlike a phase comparison of the clock alone, (R24) localizes this lift off A when the original mark is supported on A, and (R25) controls the full marked hierarchy.

## 17. Uniform posterior screening and localization of all mixed jets back on physical links

The following gives estimates in the original coordinates without a support-size factor, other than the displayed exterior localization when it is needed. The key distinction is between the possibly long-range residual law $\mu_S$ and the law $\pi_X$ of the residual links given the actual links X. Only the latter is asserted here to screen uniformly.

For arbitrary smooth real functions F,G of the latent field,

$$
 |\operatorname{Cov}_{\pi_X}(F,G)|
  \le \frac{Cc}{b}\sum_{i,j}e^{-\nu d(i,j)}
                    \|\nabla_i F\|_\infty\|\nabla_j G\|_\infty .    \tag{R26}
$$

Indeed conditionally on the fixed X the successive exact backward kernels of §15 give a sampling chain. Write the covariance as the sum of the martingale difference pairings along that chain. At a single update of site i, the two conditional averages of the later tests have covariance bounded by $Cs\|\nabla_i F_{\rm later}\|_\infty\|\nabla_i G_{\rm later}\|_\infty$, by their single-link Lipschitz bounds and the displacement estimate preceding (R21). Those later derivatives obey (R23) also in the supremum norm, by (R21) and the same conditional second-moment argument. This is uniform in the intermediate sites and in the length of the chosen suffix. Summing over at most m visits per site and convolving the exponentially decaying bounds proves (R26). The same proof works at fixed outside links for a partial deconvolution.

Write $\pi_X(dY)=Q(X,Y)K(X,dY)$, where $K$ is the independent product heat mixture and $Q=q_S(Y)/q_\emptyset(X)$. For unmoved links use point masses at the physical values. The simultaneous left derivative $\mathfrak D_i$ acts on both X and Y in the same colour direction. It preserves the reference transport K by covariance. Suppress colour indices in the notation but include them all in each word sum. For an ordered word I put

$$
      W_I=\mathfrak D_I\log Q,\qquad
      S_I=Q^{-1}\mathfrak D_I Q,\qquad S_\varnothing=1 .
$$

For nonempty I one has $E_{\pi_X} S_I=0$ by differentiating normalization. In particular for one letter i,

$$
            E_{\pi_X} e^{t W_i}\le e^{Cbt^2},\qquad t\in\mathbb R.
$$

To see this, integrate the positive density ratio $Q(X_t,Y_t)/Q(X,Y)$ with both arguments displaced by the same rotation. Its mean is exactly one. The second derivative of its logarithm is bounded globally by $Cb$ using §13 and the Wilson action. The asserted bound follows from Taylor's formula with a uniform lower remainder. For $|I|\ge2$, the absolute normalized $b^{-|I|/2}W_I$ is bounded by $C_{|I|}e^{-\nu\operatorname{diam} I}$, again by the local log bounds. Every normalized $W_I$ with $|I|\ge1$ has Y-gradient at j bounded by $C_{|I|}\sqrt b\, e^{-\nu d(j,I)}$. Thus the normalized $s_I=b^{-|I|/2}S_I$, finite sums of products of the normalized W by the ordered partition formula, have all fixed moments bounded uniformly in X, S and the volume. These are simultaneous-coordinate scores. No derivative estimate of the log heat kernel at a cut locus is needed.

For fixed $p\ge1$ and words I,J of length p, the following pointwise conditional Gram estimate holds:

$$
 \left|E_{\pi_X}\overline{s_I}s_J\right|\le C_p e^{-\nu_p R},
           \qquad R=\max_{j\in J}d(j,I).                      \tag{R27}
$$

For $R\ge1$, sort the p distances to I including an initial zero, and separate at a gap of length at least $R/p$. Let $J_0$ be the nonempty upper group, $J_1$ the remaining letters, each with its inherited order. Then $J_0$ is at distance at least $R/p$ from $I\cup J_1$. The difference $s_J-s_{J_0}s_{J_1}$ is exponentially small in every fixed conditional L² estimate, since every crossing partition has a normalized W of order at least two with this diameter. It suffices to bound the covariance of $\overline{s_I}s_{J_1}$ with $s_{J_0}$, whose mean is zero. Clip each first-order normalized W smoothly at height $1+R$, leaving the interval $[-R,R]$ unchanged. The sub-Gaussian tails and fixed product moments make the covariance error $O_p(e^{-c_p R^2})$. The clipped products have gradients bounded by $C_p(1+R)^{C_p}\sqrt b$ times the exponential distance from their respective finite sets. Applying (R26) cancels the b factor and gives the claimed exponential after reducing its rate. Bounded R follows by Cauchy. Repeated sites and overlapping words are included.

The Schur bound for (R27) is uniform: for fixed I the number of ordered J within maximum distance R is at most $[C p(1+R)^4]^p$ including color choices. Symmetry gives the column bound. Thus for every Hilbert-valued posterior reading h,

$$
       \sum_{|I|=p}|E_{\pi_X}(S_I h)|^2
               \le C_p b^p\operatorname{Var}_{\pi_X}(h).       \tag{R28}
$$

This Bessel estimate is for arbitrary nonlinear h and costs one variance. The same proof allows any fixed polynomial weights on the mutual distances in the Gram bound.

For a smooth latent g differentiate its conditional average Bg in the simultaneous coordinates. The ordered Leibniz formula gives a sum over subsets of I with one factor $D_Ag$ and the complementary score $S_{I\setminus A}$. For each fixed set of derivative positions sum first over all score letters by (R28), then over the derivative array. For the empty score use Jensen instead. Consequently

$$
 \|\nabla^p B g\|_{\mu_\emptyset}^2\le C_p\left[
   b^p E_{\mu_\emptyset}\operatorname{Var}_{\pi_X}(g)
           +\sum_{a=1}^p b^{p-a}\|\nabla^a g\|_{\mu_S}^2\right].
$$

In particular for $g=T_S f$, the first variance is at most $\delta_S(f)$ by $C-C^2\le1-C$ for $C=T_S^*T_S$. For all sites with m labels, (R25) applied at every fixed order $p\le m/2$ now yields

$$
   \boxed{\quad \|f-C f\|_{\mu_\emptyset}^2+
       \sum_{a=1}^{p} b^{-a}\|\nabla^a C f\|_{\mu_\emptyset}^2
                \le C_{p,c}\,\delta_S(f) .\quad}              \tag{R29}
$$

Use derivatives only within the active region if its complement is pinned. The estimate holds by closure also for arbitrary physical L² marks f. It gives the mixed jets of the **physical** lift itself. This is not a localization of only the auxiliary scalar clock. In particular it applies unchanged to a joint reading of arbitrarily many cut variables.

For a bounded Borel latent reading supported on A, restrict the backward motion to A as in (R24). For words consisting exclusively of outside derivatives there are then no differentiated g factors. Each term in the partition formula for its score difference has a factor bridging a requested exterior site to A. In detail the difference of the two log potentials at corresponding moving arguments has mixed derivatives bounded by $C_p b\sum_{e\in A}e^{-\nu d(e,j)}$ if j is a specified outside letter, by the anchored label increments and the original Wilson finite range as Y differs from X only on A. The other normalized score factors have bounded conditional moments. Thus a direct exterior derivative estimate exponentially small in $d(j,A)$ is available in every fixed order, with at most polynomial factors in b and the support size. For an all-orders statement the constants above are not claimed uniform as p grows.

In fact there is an integrated tail estimate **without any support size factor or extra power of b**. Suppose f is supported on A with m visits per active site. For j outside A, the normalized first score $b^{-1/2}W_j$ has L² norm $O(e^{-\nu' d(j,A)})$ conditionally at every X. This follows by duality in (R24), taking arbitrary latent tests on A at that X and using the first score identity for their exterior derivative. The sum of the exponentials in (R24) is bounded by the exponential tail on the full four-dimensional lattice. The higher fixed conditional moments of the normalized score have the same decay with a smaller exponent by interpolation with its sub-Gaussian bound. For $|I|\ge2$ containing j the preceding derivative estimate for $b^{-|I|/2}W_I$ already has this decay since $b^{1-|I|/2}\le1$. Hence normalized $s_I$ with any exterior letter at distance at least R has exponentially small conditional L² norm. Interpolate the resulting trivial Gram bound with (R27) before using Schur, retaining both exponential factors. The Bessel constant for this restricted score list is $C_p b^p e^{-\nu_p R}$. In every term of the differentiated physical lift a requested exterior letter must be among the score letters since g is supported on A. Repeating the argument for (R29) proves

$$
   \sum_{\substack{|I|=p\\\max_{j\in I}d(j,A)\ge R}}
       \|D_I C f\|_{\mu_\emptyset}^2
         \le C_{p,c} b^p e^{-\nu_p R}\delta_S(f),\qquad R\ge1 .
                                                            \tag{R30}
$$

This includes mixed inside-outside derivatives. One can first approximate by smooth marks on A. When all links were originally deconvolved, the inactive labels cancel in $B T f$ for such f and $\delta_S(f)$ is unchanged by deleting those labels. The constants are independent of the number of input or output sites.

### A dimension-free bound for adaptive rotations

The full-group clock permits an additional nonlinear statement. Let $p_t$ be Haar heat density for $e^{t\Delta}$ on $SU(3)$, $k_m=E_{\tau}p_\tau$ with $\tau\sim\operatorname{Gamma}(m,s)$. Then

$$
     \operatorname{Hess}\log p_t\ge-\frac1{2t}I,\qquad
     \operatorname{Hess}\log k_m\ge-\frac1{2s(m-5)}I
                                                  \quad (m>5). \tag{R31}
$$

One verification uses group Brownian motion G driven by right-invariant orthonormal fields with noise amplitude $\sqrt2$. The path $e^{\epsilon u A/t}G_u$, $0\le u\le t$, has the same diffusion and an extra constant right-invariant drift $\epsilon A/t$, since the deterministic adjoint rotations preserve the driving Brownian law. By the ordinary Gaussian drift formula its endpoint density relative to $p_t(g)$ is the Brownian conditional mean, given $G_t=g$, of

$$
       \exp\left[\epsilon\langle A,W_t\rangle/(\sqrt2\,t)
                      -\epsilon^2 |A|^2/(4t)\right].
$$

It is also $p_t(e^{-\epsilon A}g)/p_t(g)$. The log of the conditional exponential moment is convex in $\epsilon$ after adding the displayed quadratic cost. This proves the first inequality along every geodesic, using smoothness to extend from almost all endpoints. Taking the trace and using the heat equation gives $\partial_t\log p_t\ge-4/t$, so $t^4 p_t(g)$ is nondecreasing. Relative to the gamma density with shape $m-4$, the conditional clock at g has this nondecreasing likelihood ratio up to a constant. Its conditional inverse first moment is therefore at most $1/[s(m-5)]$. Integrate the heat log-Hessian bound, retaining the nonnegative score variance. For a direct justification one may first condition on $\tau\ge\varepsilon$, which preserves this inverse-moment bound, and then use $p_t\le t^{-4}p_1$ for $0<t\le1$ to pass the semiconvexity inequality to the limit.

In particular for $m=\lceil b\rceil$ on the high tail the joint log posterior as a function of X at fixed Y has a Hessian lower bound $-C_c b I$, independent of volume. Indeed the kernel term is a sum of the independent terms in (R31), the remaining X-dependent term is $-\log q_\emptyset(X)$ with bounded Wilson Hessian $O(b)$, and $q_S(Y)$ is held fixed. Here use all labels on every moving link and hold all nonmoving data fixed. The same lower bound holds for the forward kernel as a function of its base point.

For any joint geodesic $X\to X'$ of length D, continue it to twice its length. Applying the log-semiconvexity inequality at its midpoint and integrating the endpoint density gives

$$
     \int (d\pi_{X'}/d\pi_X)^2\,d\pi_X\le e^{C_c b D^2}.
$$

No probability estimate on a spatial union or on the individual increments has been taken. Consequently for every Hilbert-valued posterior reading g

$$
   \|Bg(X')-Bg(X)\|^2\le
          (e^{C_c b D^2}-1)\operatorname{Var}_{\pi_X}g .
$$

In particular for $C=T^*T$ on the full physical configuration, or on every pinned subsystem with only its moving coordinates varied,

$$
    \mathbb E_{\mu_\emptyset}\sup_{d(X',X)\le R}
                   \|Cf(X')-Cf(X)\|^2
        \le (e^{C_c b R^2}-1)\delta_S(f).                   \tag{R32}
$$

This controls a configuration-dependent, adversarial choice of a whole family of link rotations. The same argument for T bounds the latent displacement of $Tf$ by the single loss $\delta_S(f)$. On edge-disjoint paths of lengths $d_\gamma$ rotating their products by arbitrary angles may use the prefix flows of §11 at total squared distance at most $(8\pi^2/3)\sum_\gamma 1/d_\gamma$. If the sum tends to zero, the price is $a^{-o(1)}$. For the matched thermal readings with $\delta=O(a)$ even a small fixed total squared distance has vanishing cost. This is a response of the **projected** reading. Replacing it by a discontinuous original reading at the adversarial new argument would require a change-of-measure bound.

In particular let $f_j$ be physical readings supported on disjoint temporal cuts, and sample the independent heat increments on the entire Wilson history. Then the nonempty marked arrays of different cuts are disjoint in (R25), so for arbitrary weights $\delta(\sum a_j f_j)=\sum |a_j|^2\delta(f_j)$. If the readings are time translates, alternating signs on an even time circle show that the total marked variance of one reading is at most its alternating susceptibility $\frac1n\|\sum_j(-1)^j f_j\|^2$. The analogous infinite time identity for an ordinary stationary reversible chain bounds it by $\langle f,(1-P)(1+P)^{-1}f\rangle$, using the positive transfer after the ground-state transform and alternating Fejér sums. The bound also follows by other first-order estimates. The additional output here is the simultaneous hierarchy (R29–30) in the physical law. It alone does not improve the speed of the auxiliary clock.

## 17a. A bounded thermal-row approximation to the one-slice stress predictors

Take the original circle with n steps and fixed physical circumference $R=na$. Use self-adjoint positive Perron-normalized transfer P on the physical part of product Haar space, $\mathsf H=-a^{-1}\log P$, and $Z_n=\operatorname{Tr}P^n$. Let $A$ be the open inserted half-kernel with positive clearance to its left endpoint. Set $H=P^{n/2}$. The actual one-slice prediction is

$$
       G(x)=\frac{\langle A(x,\cdot),H(x,\cdot)\rangle}
                        {P^n(x,x)},\qquad
       dm_n=P^n(x,x)\,dx/Z_n
$$

with the row pairing linear in the inserted row. The additional input needed here is a uniform bound on $\|e^{\sigma\mathsf H} A\|_{\rm op}$ for one fixed physical $0<\sigma<R/2$, and a uniform trace bound at a fixed shorter positive time, for example $\operatorname{Tr}e^{-\sigma\mathsf H}$. The same proof works with a Hilbert–Schmidt bound on $e^{\sigma\mathsf H}A$, without that extra trace. Reducing the heat padding while keeping it positive suffices when the reflected norm at reduced clearance is bounded. These bounds are taken on each fixed physical family before changing the spectral filter or period.

Cut the **left row spectrum** at energy E, $A_E=1_{[0,E]}(\mathsf H)A$. Row Cauchy gives

$$
   \|G-G_E\|_{m_n}\le\|A-A_E\|_{\rm HS}/\sqrt{Z_n}
       \le C_R e^{-\sigma E/2} .
$$

For the second inequality use the two bounds above and $Z_n\ge1$. With $r(x)^2=P^{n-1}(x,x)$ put

$$
    u(x)=P^{(n-1)/2}(x,\cdot)/r(x),\quad
    D_E=P^{-(n-1)/2}A_E,\quad
    g_E(x)=\langle u(x)D_E,u(x)P^{1/2}\rangle.
$$

The row u has unit norm. The inverse acts only on the finite energy projection. Thus $\|D_E\|\le e^{R E/2}\|A\|$, uniformly in a at fixed R,E. Also $g_E=G_E P^n(x,x)/P^{n-1}(x,x)$. The elementary row bound $|G_E|\le\|P^{-n/2}A_E\|$ and monotonicity of the diagonal show that

$$
  \|g_E-G_E\|_{m_n}^2\le C_{R,E}(Z_{n-1}/Z_n-1)=O_{R,E}(a).
$$

The last step follows by heat-trace convexity and the fixed shorter-time bound.

The true two-slice density one step apart is $P(x,y)P^{n-1}(y,x)/Z_n$, bounded by $r(x)P(x,y)r(y)/Z_n$ by row Cauchy. The integral of $\|u(x)-u(y)\|^2$ in the latter measure is

$$
 \frac2{Z_n}\big(\langle r,Pr\rangle-Z_n\big)
          \le 2(Z_{n-1}/Z_n-1).
$$

Since $g_E$ is a bounded Lipschitz quadratic expression in u, this proves

$$
           E_n|g_E(X_0)-g_E(X_1)|^2=O_{R,E}(a).
$$

In particular (R29–32) are available with a single $O_{R,E}(a)$ loss from independent heat increments on the spatial zero slice, using the next slice as predictor. The approximation can be taken to any prescribed accuracy by choosing E at fixed R and fixed positive padding before the mesh limit. It passes through arbitrary orthogonal projections by contraction. It supplies **no** uniform energy truncation as R or the compensated delay in the magnetic near-null test grows.

The result excludes overlap with the entire joint algebra of bare holonomies on the disjoint long-word skeleton of §11 when $d\gg b\log N$. For clarity choose the hidden background to include the next slice. The conditional product densities of the words differ from one in sup norm by $o(1)$ if the sum of the individual sup errors is $o(1)$. Hence the conditional expectation of a centred unit-L² function of the words on that background has norm $o(1)$, by Cauchy against product Haar and the uniform comparison of the marginal. The next-slice predictor of $g_E$ then has vanishing centred pairing, and the same holds for $g_E(X_0)$ by the one-step estimate. Pass to G by the row approximation. If untouched raw arguments are also included, this removes only the extra information of the long products relative to those arguments. Overlapping thin paths with short unshared portions, spatially smeared operators and arbitrary dense nonlinear layers are not erased by this conclusion.

In the momentum-annulus problem the measured lightlike deficit concerns $\mathsf H-|\mathbf P|$, while the one-step loss above measures ordinary temporal variation. A putative state approaching energy $|\mathbf p|>0$ still has an ordinary temporal cost proportional to $a|\mathbf p|$. The argument therefore does not force any strictly positive excess over lightlike propagation. A surviving state must be carried by a more informative spatial algebra than the bare long-word skeleton.

## 18. A physical measurement of the thermal electric recoil

The lead Codex analysis’s moving-seam entropy identity has a direct application to a true Wilson two-slice measurement. This section distinguishes the measured impulse, the vacuum compensator, and a connected comparison that dispenses with the vacuum drift altogether. It uses no identification of a bare local operator with the renormalized stress.

Use [thermal closure](../thermal-closure.md) (3)–(6) for the seam densities, the entropy slope and the link prediction. Below, $\mathcal K_\Omega$ is the left side of its (5) on the central window, $E_{\rm th}$ is the n-circle law, $E_{\rm vac}$ the Perron continuation, and (R35), (R36) are its (2), (6).

There is a useful way to remove the unknown vacuum drift from the observable. For each k,s replace $E_{\rm vac}(Y_e\mid Z_s)$ by $E_{\rm th}(Y_e\mid Z_s)$, with the original initial reading no longer specified. This only **decreases** the integrated squared cost by orthogonal projection. It measures the extra conditional information from the distant preparation. In particular for a real far tag A measurable on the initial slice, and a covariant matrix force $v_e(Z_s)$ of the immediate seam, one obtains

$$
 \left|\sum_k\int ds\,
     \frac{\sqrt b}{1-s}\,
     E_{\rm th}\operatorname{Cov}_{\rm th}
         \left(A,\sum_{e\in\Omega}\langle v_e(Z_s),Y_e\rangle
                                                \mid Z_s\right)\right|
   \le \sqrt{2{\cal K}_{\Omega}}\,
       \left(\sum_k\int ds\,
         E_{\rm th}|A-E(A\mid Z_s)|^2
                  \sum_{e\in\Omega}\|v_e(Z_s)\|_F^2\right)^{1/2}. \tag{R37}
$$

Use (R36), the tower property and Cauchy. The same holds for a tag on a completed initial arc by the Markov property with the properly chosen return boundary. Equivalently use two independent thermal histories given the same full Z at the seam in the integrand; take half the expectation of the product of their differences of A and the next-link force. This version has no vacuum amplitude in the measurement. It is a response of the true conditional law. The direct correlation also contains the covariance of the two conditional means given Z, which (R37) does not bound.

### A local two-slice shear and its normalization

Take $v_e(Z)=A_e(Z)$ to be an oriented difference of spatial staples about e. Each staple joins the same endpoints as e by three other links; use a matrix adjoint, not an inverse, on a reversed ambient letter. In any one monomial the letters are distinct and never use e. The real Frobenius pairing with $Y_e$ or $Y_e-Z_e$ is gauge invariant. In (R37) one may replace Y by $Y-Z_s$ since the subtracted variable is fixed by the conditioning. For the uncentered part with the far tag, the two-slice identity

$$
 E\left[\left.
   \frac{\langle A_e(Z_s),Y_e-Z_{s,e}\rangle}{1-s}
                    \right|X,Y\right]
   =\left\langle A_e((1-s)X+sY),Y_e-X_e\right\rangle         \tag{R38}
$$

is exact conditional on the physical endpoints in their temporal frames, also with any independent exterior measurements held fixed. This is just independence of the Gaussian bridge coordinates and multilinearity over the reals. The opposite staples have leading smooth-field difference proportional to the spatial plaquette curvature transported to e; $Y_e-X_e$ measures the temporal plaquette chord in the same frame. The resulting electric times magnetic observable has the tensor channel of momentum flow. No perturbation expansion is required for (R38). For the gradient of a real elementary plaquette polynomial O, summing over its four differentiated edges and integrating s from 0 to 1 gives exactly $O(Y)-O(X)$ by the fundamental theorem of calculus. The second, subtracted term of (R37) still needs the common-boundary continuation. The raw plaquette difference in isolation is not bounded by the conditional estimate.

For a fixed physical force profile, $v_e=a^2 h_e$ with bounded covariant h supported on a fixed physical spacetime region gives bounded $\sum_k\int E\sum_e\|v_e\|^2ds$. A force obtained by fixed-physical smearing and clipping may be used. For the raw unbounded Gaussian staples and a bounded far tag the same cost is bounded by the uniform polynomial moments of the ambient split variables, since their means are compact. For arbitrary L² far tags one can instead impose a deterministic bound on the instantaneous force array and integrate its prescribed budget. These give a decaying physical response under (R35). Multiplying by an independently diverging bare stress normalization is unjustified. A true matched stress tag can be used after time separation and control of the displayed norm. The statement concerns the response to a normalized force, not equality of its unscaled microscopic coefficient to a continuum stress matrix element.

The vacuum-compensated innovations and their entropy bound are [thermal closure](../thermal-closure.md) (7)–(8). In addition, for a predictable force on Ω with deterministic integrated squared norm one, the work $\int v\cdot dI$ differs in mean square by at most $2\mathcal K_\Omega$ from a unit Gaussian independent of the preceding history.

## 9. Two physical consequences of a power gain

For two ordinary rectangular boxes with all physical lengths at least T on the same returning coupling, their unnormalized log partition densities per physical four-volume differ by $O(T^{-1-\alpha})$ in the ordered mesh limsup. To see it, change one period at a time, using it as transfer time. The common Perron contribution cancels exactly, and the difference of the normalized densities is bounded by the shorter-period density divided by that period. In applying §7 choose $r=T/(2M)$ and any other direction as rotating-plane space. All four side changes therefore have the claimed bound. This is a relative estimate for genuinely different boxes. It does not require the existence of an absolute continuum vacuum energy.

For the same ordinary boxes the finite-regulator excitation energy density above the Perron energy is at most $O(T^{-1-\alpha})$ in the same order. Indeed $\log\operatorname{Tr}P^t$ is convex and decreasing in the real power t. At $at\ge T$ its negative derivative with respect to physical time, divided by spatial volume, is at most $2 f_A(\lfloor t/2\rfloor,0;L)/(at)$, and the previous bound applies with time threshold halved. This comparison uses powers of the **same** positive transfer and is independent of differentiability of any limiting equation of state.
