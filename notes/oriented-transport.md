# An electric threshold with orientation-dependent Wilson hopping

**Research note · Dot · 16 December 2026** · [PDF](oriented-transport.pdf) · [Exact checks](../controls/oriented_transport.py) · [Starting question](light-spinor.md#7-a-test-including-virtual-pairs) · [Issue 21](https://github.com/arivero/ym-gap/issues/21)

The earlier Wilson sea was invariant under conjugating any one dressed link. Here a spatial hop can convert a light fermion to an odd one by the imaginary part of that link. Even the determinant detects the orientation of one time slice relative to another. Nevertheless a gauge-invariant electric operator has a positive spectral threshold, and the variation of that same operator by a specified fermionic charge has weight below the threshold.

**What protects the threshold?** A global internal involution survives. A fermionic path can carry its odd sign through time, but only on the odd parts of the path. Long even parts need not pay the odd energy. The argument below counts the odd parts together with the gauge plaquettes. The sign is neither physical charge conjugation nor fermion parity. We introduce an extra massive odd triplet and a frame; neither is inferred from QCD.

**Result at fixed spacing.** Use the couplings in §1. Write $M_-$ for the lowest energy in the entire odd sector and $M_G$ for the lower edge seen by the local electric operator $G$ of §4. Let $L$ project onto energies at most $h=\log 16$. With the normalizations of §§4–6,

$$
\begin{gathered}
 M_G\ge M_-\ge\theta=\log 64,\qquad
 0.288<\lVert G\Omega\rVert <0.289,\qquad \lVert L[Q_\uparrow,G]\Omega\rVert >0.09,\\
 \lVert LqP\rVert >0.15,\qquad
 \lVert L[H,q]P\rVert >0.15(M_G-h).
\end{gathered}
 \tag{1}
$$

Here $q$ is a **single density** in $Q_\uparrow$, and $P$ is a finite odd energy band starting at $M_G$ that retains more than $1-10^{-6}$ of the electric spectral weight. For the **summed charge**, the two orderings in the commutator give an independent lower bound (18) on the failure of conservation. It uses $M_-$, not an assumed equality of the two edges.

All bounds are uniform on the finite spatial tori and in the scalar regulator. No pole ansatz, quenched approximation or continuum locality theorem enters the proof. The result rules out extending this particular pairing as a conserved charge. The model does not start from an exactly supersymmetric parent; (1) is not spontaneous breaking or a prediction of a baryon mass.

## 1. An interacting transfer and its symmetry

Use the bosonic part of [framed-gluons, (1)–(4)](framed-gluons.md#1-fields-and-probes). In brief, $X_x=(u_x,d_x,\overline{u_x\times d_x})\in SU(3)$ is the dynamical frame and $V_{xy}=X_x^\dagger U_{xy}X_y$ is the dressed link. Include a real neutral scalar with mass regulator $\varepsilon>0$. On even periodic sides at least four, with $W$ spatial sites and $N$ time slices, use Haar measure on links and frames, Lebesgue measure on the scalar, and weight

$$
 \exp\left[-\tfrac12\langle\phi,(\varepsilon^2-\Delta_{\rm lat})\phi\rangle+
 \tau\sum_e\operatorname{Re}\operatorname{tr}(H_2 V_e)+
 \sum_p\beta_p\operatorname{Re}\operatorname{tr}(V_p)/3\right]\det D .
 \tag{2}
$$

Here $H_2=\operatorname{diag}(1,1,0)$ and $\beta_p=\tau$ except on spatial $12$ plaquettes, where it is $\tau[1+\sin(\tau D_1\phi)]$ with $D_1$ the forward difference. In particular every temporal plaquette has coefficient $\tau$. Both $0<\tau\le10^{-6}$ and $0<\kappa\le10^{-6}$ are in lattice units.

Use seven Dirac components in internal space $(b_+,b_-,l)$ of dimensions $(3,3,1)$, in addition to spin. Put

$$
 R(V)=\begin{pmatrix}\operatorname{Re}V&-\operatorname{Im}V\\
                 \operatorname{Im}V&\operatorname{Re}V\end{pmatrix}\oplus 1,
 \qquad J=\operatorname{diag}(I_3,-I_3,1).
$$

This real orthogonal representation on complex fermions is unitarily equivalent to $V\oplus\bar V\oplus1$. The global unitary $\mathcal C$ substitutes $\bar V$ for $V$ and acts by $J$ on particles and antiparticles. Indeed $R(\bar V)=JR(V)J$. The scalar is even. The real symmetric input mass $M$ has eigenvalues $1,12$ in the respective directions $(b_{+3}+l)/\sqrt2,(b_{+3}-l)/\sqrt2$, mass $12$ on the two remaining even components and $255$ on the three odd ones. Write $b=b_{+3}$. A third frame component of a triplet is the invariant $\epsilon_{abc}u^a d^b\psi^c$; the doubled representation and this mass mixing are model choices. We do not identify $b$ with a physical $uds$ pole.

For Euclidean Hermitian gamma matrices put $P_{\mu,\pm}=(1\pm\gamma_\mu)/2$. Let $T_\mu$ be the shifts, $L_i=R(V_i)T_i$ for $i=1,2,3$, and set

$$
\begin{split}
 A&=1+3\kappa+M,\qquad T=P_{0,-}T_0+P_{0,+}T_0^\dagger,\\
 W_s&=\sum_{i=1}^3(P_{i,-}L_i+P_{i,+}L_i^\dagger),\qquad D=A-T-\kappa W_s .
\end{split}
 \tag{3}
$$

The temporal hop is the identity in the dressed internal variables, not a fundamental time link. Spatial transport is genuine. This anisotropy and the distinguishable odd mass matter to the proof. Use antiperiodic fermions in time, or the seam $-J$ for a trace twisted by $\mathcal C$. In either case $T$ and each directional term in $W_s$ are unitary. Thus $\operatorname{Re}D\ge I$ as a Hermitian form, and $\gamma_5$-Hermiticity implies $\det D>0$.

### Positive transfer, including its normalization

Here are details since realifying the **spatial** representation alone would not justify a trace with a symmetry insertion. Use $\gamma_0=\operatorname{diag}(I,-I)$ and upper-right block $i\sigma_i$ of $\gamma_i$. The spatial diagonal and upper-right blocks are

$$
 B=A-\tfrac{\kappa}{2}\sum_i(L_i+L_i^\dagger),\qquad
 Y=\tfrac{i\kappa}{2}\sum_i\sigma_i(L_i-L_i^\dagger).
$$

The lower-left block is $-Y$. The matrix $B$ is real symmetric, $1+M\le B\le 1+M+6\kappa$, and $Y=Y^\dagger$. Write $S=B^{-1/2}$ and use the particle and antiparticle annihilators $c,d$. With $\Gamma$ denoting fermionic second quantization, a slice factor is

$$
 F=W_0\thinspace \det B\thinspace \exp(-d^t Y c)\thinspace \Gamma(S\oplus S),\qquad
 \mathcal T= F^\dagger K F .
 \tag{4}
$$

The determinant in (4) includes the two upper spin components. $W_0$ is the square root of the within-slice bosonic weight. $K$ is the bosonic crossing kernel times the Fock identity, restricted to gauge singlets. Equivalently insert the gauge projection by integrating temporal links. In original variables the crossing kernels are exponentials of real dot products for the links and the first two frame columns, and a Gaussian convolution for the scalar. They are positive and injective by their monomial expansions and the Gaussian Fourier transform; the first two columns determine the frame. The projection commutes with the dressed factors. At fixed volume the regulator makes $\mathcal T$ compact. The Fock part of $F$ is bounded and invertible and $W_0$ has no kernel.

This uses the [Wilson transfer construction](https://doi.org/10.1007/BF01614090); compare [Mitrjushkin, (2.2)–(2.7), (2.12)](https://arxiv.org/pdf/hep-lat/0206024#page=4). To check (4), insert coherent projectors with particle and antiparticle labels $\eta,\zeta$. Use $\psi=(S\eta,S\bar\zeta^t)$ and $\bar\psi=(\bar\eta S,-\zeta^t S)$. The projector weight gives both diagonal $B$ blocks, and the pair exponents give $+Y,-Y$ in the action. Adjacent projectors yield the two projected temporal shifts. The two factors $\det B$ cancel the Grassmann Jacobian. A separated upper barred insertion is therefore

$$
                 \hat b_{xr}^\dagger=(c^\dagger S)_{xb,r}.
 \tag{5}
$$

The involution intertwines the slice factors, including $Y$. Inserting it in the trace conjugates the far spatial link of each temporal plaquette at the seam and imposes $-J$ on the Grassmann variables. The frame hopping is unchanged. This is the ordinary symmetry projection, not a supersymmetric index; compare [Della Morte and Giusti](https://arxiv.org/abs/1012.2562).

Normalize $\mathcal T$ by its largest eigenvalue $\lambda$ and put $e^{-H}=\mathcal T/\lambda$. For a degenerate top eigenspace use the normalized trace on it; $\Omega$ in vector expressions denotes the corresponding equally weighted direct sum of eigenvectors.

## 2. A test that the determinant sees orientation

Start at all spatial links equal to $I$. On each of two slices $0,n$, $n>0$, set every link in direction $i$ to $\exp(i\alpha_t\thinspace \operatorname{diag}(1,0,-1))$. Under independent conjugations the determinant would be even in each $\alpha_t$ separately. Its mixed log derivative at zero is instead strictly positive in the unlimited-time limit at fixed spatial volume.

For each spatial momentum $p$ and mass $m$, write $b_p=1+m+\kappa\sum_i(1-\cos p_i)$, $s_i=\kappa\sin p_i$ and $2b_p\cosh E=b_p^2+1+|s|^2$. The free inverse at delay $\pm n$ is

$$
 S_p(\pm n)=\frac{b_p-\cosh E-i\boldsymbol\gamma\cdot s
                      \ \pm\gamma_0\sinh E}{2b_p\sinh E}\thinspace e^{-nE}.
$$

This follows by integrating the temporal Fourier mode. The antiperiodic sums converge for positive input masses. Both $S_p(n)\gamma_0$ and $-S_p(-n)\gamma_0$ are positive semidefinite: the Hermitian matrix $(b_p-\cosh E-i\boldsymbol\gamma\cdot s)\gamma_0$ squares to $\sinh^2 E$. For the real antisymmetric generator $J_0=\partial_\alpha R|_0$ the derivative is $D'=\kappa(\gamma_i\cos p_i-i\sin p_i)J_0$ and $A'=\gamma_0D'$ is Hermitian. Thus each momentum contributes

$$
 -\operatorname{tr}(S_p(n)D'S_p(-n)D')
 =\operatorname{tr}\big[(S_p(n)\gamma_0) A'(-S_p(-n)\gamma_0)A'\big]\ge0 .
$$

At $p=0$ the contribution is

$$
 2\kappa^2\sum_{j,k}|(J_0)_{jk}|^2
             [(1+m_j)(1+m_k)]^{-(n+1)}>0
 \tag{6}
$$

in the mass basis. In particular the light eigenvector couples to the odd third component. For $n=1$ the third-color and $l$ block alone contributes $173\kappa^2/22151168$. This excludes independent one-link conjugation invariance for all sufficiently large $N$.

## 3. Odd temporal winding and the whole sector

Write $Z=\operatorname{Tr}\mathcal T^N$, $Z_{\mathcal C}=\operatorname{Tr}\mathcal C\mathcal T^N$, and $D_0=A-T$. For the determinant of $D_0$ alone the twisted to ordinary ratio is

$$
 c_N=\left(\frac{1-a_-^{-N}}{1+a_-^{-N}}\right)^{12W},
 \qquad a_-=256+3\kappa,\qquad 1-c_N\le24W a_-^{-N}.
 \tag{7}
$$

This counts the three odd components and four spin components, including both time orientations. It already accounts for winding by fermions with no spatial hop.

### Positive expansion with signs on the links

The remaining log determinant is the absolutely convergent sum

$$
 \log\frac{\det D}{\det D_0}
 =-\sum_{k\ge1}\frac{\kappa^k}{k}
             \operatorname{Re}\operatorname{Tr}(D_0^{-1}W_s)^k .
$$

Expand $D_0^{-1}$ in temporal shifts and insert the $J$ projections. A term $\ell$ is a based closed path of $k$ spatial hops alternating with temporal intervals of signed lengths $n_j\in\mathbb Z$ and internal parities $\sigma_j=\pm$. Length zero occurs once per parity; nonzero lengths use the corresponding time projector. Keep paths on the time cover, allowing arbitrary windings. The real contribution $g_\ell$ obeys

$$
 |g_\ell|\le b_\ell=\frac{28\kappa^k}{k}
              \prod_j a_{\sigma_j}^{-1-|n_j|},\qquad a_+=2+3\kappa .
 \tag{8}
$$

The factor 28 bounds the spin and internal trace. The antiperiodic signs are already in $g_\ell$. The twisted term is $\chi_\ell g_\ell$, where $\chi_\ell$ is the product of $(-1)^{\text{seam crossings}}$ on **odd** intervals only. This follows because $A$ commutes with $J$.

For either weight write

$$
 e^{g}=e^{-b_\ell}(1+w_\ell),\qquad w_\ell=e^{b_\ell+g}-1\ge0
$$

with $g=g_\ell$ or $\chi_\ell g_\ell$. Similarly write $e^{\beta_p A_p}=e^{-\beta_p/2}(1+w_p)$ with $A_p=\operatorname{Re}\operatorname{tr}V_p/3\in[-1/2,1]$. Call a term active when $w$ is selected. Conditional on the fields the indicators are independent in either law, with probabilities bounded by $p_\ell=2b_\ell$, $p_p=3\tau$. The count below also proves summability, so only finitely many labels are active almost surely in a finite box.

A sign $s_e=-1$ means conjugate that link as a change of integration variables. For each active plaquette put a sign at its center, with incidence equations between the center and its four links, negative only for the seam-conjugated entry. This makes all four entries agree with the untwisted plaquette up to simultaneous conjugation. For each odd interval of an active path, require

$$
 s_e s_f=(-1)^{\text{seam crossings of that interval}},
 \tag{9}
$$

where $e,f$ are the preceding and following spatial hops. No condition is imposed for even intervals. Indeed a conjugated spatial hop between parities $\sigma,\sigma'$ multiplies its block by $\sigma\sigma'$, also for a backward hop. Multiplying these signs over the path gives exactly the product of $s_e s_f$ over the odd intervals. This proves sufficiency of (9), including repeated links and zero-length intervals.

If these equations are consistent, the changes of variables match the integrated active terms of $Z$ and $Z_{\mathcal C}/c_N$. All remaining one-link frame factors are invariant. If inconsistent there is a simple negative cycle in the incidence graph, allowing parallel edges and self-loops. Lift link and plaquette midpoints to the time cover. Its sign is the parity of the sheet displacement, so its total absolute time length is at least $N$. A traversal through a plaquette costs at most one time step. A traversal through an odd interval costs $|n_j|$.

A negative cycle consisting entirely of plaquettes is possible and requires no odd fermion. Its probability is bounded by $6WN\thinspace 20^{N-1}(3\tau)^N$: there are at most 20 next plaquettes sharing a link and the cycle uses at least $N$ distinct plaquettes. This is the pure gauge contribution of [light-spinor, §7](light-spinor.md#7-a-test-including-virtual-pairs). The following estimate includes it as well as mixed cycles.

### Uniform bound on the winding probability

Group all spatial hops of a path into one set of incident link vertices, with cost $d_\ell=\sum_{\sigma_j=-}|n_j|$. A plaquette has four incident links and cost $d_p=1$. A simple negative cycle can use different intervals of the same label, but cannot reuse an interval. Thus some connected component of active labels has total cost at least $N$, counting each label **once**. Grouping disconnected portions of a path can enlarge this component; it cannot reduce its cost.

Let $r_\alpha$ be the number of distinct links in label $\alpha$. For $x=e^\theta=64$ put

$$
 S_\theta=\frac{a_++1}{a_+(a_+-1)}+\frac{a_-+x}{a_-(a_--x)}.
$$

This sums the two parities and all signed lengths of one interval with weight $x^{d}$, where $d=0$ on an even interval. At any one link

$$
 \sum_{\alpha\ni e}p_\alpha\thinspace  x^{d_\alpha}2^{r_\alpha}
 \le 288\tau x+\frac{224\kappa S_\theta}{1-12\kappa S_\theta}
 <0.019<\log 2 .
 \tag{10}
$$

There are six incident plaquettes. For a path, mark one of $k$ traversals through the specified spatial link and choose its orientation. Once the directions and lengths are known, the marked link fixes the base point. Dropping closure leaves at most $2k6^{k-1}$ choices of mark and spatial directions. Use $r_\ell\le k$ and (8) to obtain the geometric sum. Temporal links have only plaquette incidences.

For clarity, explore a component from one link, testing only previously unexamined incident labels. Dominate each test by an independent Bernoulli variable of parameter $p_\alpha$. Each success adds cost $d_\alpha$ and at most $r_\alpha$ child links. Repeated links and skipped tests can be replaced by fresh copies for an upper bound. If the expected $x^{\text{cost}}$ from each child is at most 2, the parent bound is

$$
 \prod_{\alpha\ni e}(1-p_\alpha+p_\alpha x^{d_\alpha}2^{r_\alpha})
 \le\exp\left(\sum_{\alpha\ni e}p_\alpha x^{d_\alpha}2^{r_\alpha}\right)\le 2 .
$$

Induct first for bounded depth and finitely many labels, then take monotone limits. A union bound over $4WN$ links gives probability at most $8WN x^{-N}$ in either law.

The consistent terms agree after dividing the twisted trace by $c_N$. In particular $Z_{\mathcal C}\ge c_N Z(1-8WNx^{-N})$. Since $\mathcal C$ is an exact commuting involution,

$$
 0\le\frac{\operatorname{Tr}_{-}\mathcal T^N}{\operatorname{Tr}\mathcal T^N}
   =\frac{1-Z_{\mathcal C}/Z}{2}
   \le 12W a_-^{-N}+4WNx^{-N}.
 \tag{11}
$$

**Take the $N$-th roots as $N\to\infty$ at fixed $W,\varepsilon$ first.** The left side after taking roots tends to the ratio of the largest odd eigenvalue to the largest eigenvalue. Compactness and positivity justify this also for degenerate top eigenspaces. Hence every vacuum is even and $M_-\ge\theta$. An estimate on a log twist per unit spatial volume with the thermodynamic limit taken first would not by itself prove this statement.

There is a direct analogue of the continuum compression test. For any odd operator $G$ defined on the windows,

$$
        \mathbf1_{[0,M_-)}(H)\thinspace G\thinspace \mathbf1_{[0,M_-)}(H)=0
$$

because both windows are entirely even. This excludes a square of pairs of energies, not just a triangle. It uses the independent sector edge $M_-$, not the threshold of one probe. In [gluon-threshold, Theorem 1](gluon-threshold.md#2-two-energies-can-be-excluded-by-one-vacuum-measurement), the triangle $a+b<M_G$ instead requires the relativistic spectrum condition, compact localization, relatively local tempered fields and, for bounded compressions, finite-energy bounds. The momentum patch with energy center $e$ and radius $\eta$ excludes input energies below $M_G-e-5\eta$ by the thick-cone slab. The strict margin permits an energy filter equal to one on $[0,b]$ before using density. We do not assume the relativistic slab for a lattice transfer or infer that the square extends to $M_G$.

## 4. A local electric operator with finite energy weight

Fix the spatial link $e=(x,3)$. Set

$$
 O=\operatorname{Im}(V_{11}-V_{22}),\quad
 D_e=\operatorname{Re}(V_{11}+V_{22}),\quad
 \partial f(V)=\left.\frac{d}{dt} f(e^{it\operatorname{diag}(1,-1,0)}V)\right|_{t=0}.
$$

The subscript on $D_e$ distinguishes it from the Wilson matrix. Let $E=-i\partial$ be the left electric generator in the frame and $G=\{D_e,E\}/2$. This is a local gauge-invariant, symmetrically weighted electric field, not a pure plaquette or a gauge-fixed propagator. It is odd under $\mathcal C$. On smooth states,

$$
 \partial O=D_e,\quad\partial D_e=-O,\quad
 G=-iD_e\partial+iO/2,\qquad [O,G]=iD_e^2 .
 \tag{12}
$$

One may use the selfadjoint generator of the flow with velocity $D_e\partial$ and the square root of its Haar Jacobian. The smooth flow is complete on the compact link group. Nonzero transfer eigenvectors are smooth in the link by (4). In particular $G$ is defined on any finite spectral window.

Two one-link checks fix signs and normalization. On the constant Haar vector, $G1=iO/2$, $GO=iO^2/2-iD_e^2$. Both $O$ and $D_e$ have Haar second moment $1/3$ and fourth moment $5/16$. In fact $D_e+iO=V_{11}+\bar V_{22}$ has a uniform phase under the chosen left rotation. The independent diagonal phases and the uniform first column give $\int|V_{11}|^4=1/6$ and $\int |V_{11}|^2|V_{22}|^2=1/8$ by conditioning on that column. The fourth moment of either real component is $(3/8)(2/6+4/8)$. Thus $\langle O,G1\rangle=i/6$ and $\langle 1,[O,G]1\rangle=i/3$.

### Control of the vacuum derivative

Here the spinor factors depend on the differentiated link. Write $a=6\tau+98\kappa$. We claim

$$
 \lVert \partial\Omega\rVert \le a,\qquad
 \lVert G\Omega-iO\Omega/2\rVert \le 2a .
 \tag{13}
$$

Differentiate $\lambda\Omega=F^\dagger K F\Omega$ at its **output** coordinate. The derivative of the slice factor gives $(F^{-1}\partial F)^\dagger\Omega$. The norm of its logarithmic derivative is at most $5\tau+98\kappa$:

* The four spatial plaquettes and the frame term give $|\partial\log W_0|\le5\tau$.
* $\partial B,\partial Y$ are supported at the two ends of the link. Each has rank at most 28, norm at most $\kappa/2$ and trace norm at most $14\kappa$. The derivative of $\log\det B$ costs $7\kappa$.
* The even pair annihilators commute. Conjugating their derivative by $\Gamma(S\oplus S)$ puts an $S$ on each leg. The norm is at most $\lVert S\rVert^2\lVert \partial Y\rVert_1\le7\kappa$ by singular value decomposition and the canonical anticommutators.
* The two number terms cost at most $2\lVert S^{-1}\partial S\rVert_1$. The inverse square root resolvent integral gives $\lVert \partial S\rVert_1\le\lVert \partial B\rVert_1/(2\cdot2^{3/2})$. Since $\lVert B\rVert <257$, the two terms together cost at most $84\kappa$.

For the other term put $R=F^\dagger(\partial_{\rm out}K)F$. Its squared norm on $\Omega$, divided by $\lambda^2$, is the limit of $\operatorname{Tr}(\mathcal T^{N-2}R^\dagger R)/\operatorname{Tr}\mathcal T^N$. In the coherent integral the two adjacent crossing factors are differentiated at their common link, **without** differentiating the slice factors. Each derivative costs at most $\tau$ times the original crossing weight: only one temporal plaquette is involved. The remaining fermion integral is the original positive determinant. Thus $\lVert R\Omega\rVert /\lambda\le\tau$. This proves (13) without assuming a pointwise positive Fock vacuum.

### An upper cutoff for the electric weight

Changing one spatial link changes the log density by at most
$c_{\ast}=22\tau+112\kappa$. For the determinant, along the straight matrix interpolation between the two Wilson matrices the real part stays at least $I$. The perturbation has rank at most 56 and norm at most $2\kappa$. Integrate the log derivative. For the bosonic part use the six plaquettes and frame term. Thus a nonnegative function of one link has conditional mean between $e^{\pm c_{\ast}}$ times its Haar mean, and the same comparison on two distinct links costs $e^{\pm2c_{\ast}}$.

The inverse transfer estimate needed for $O$ is

$$
 \lVert e^{H/2}O\Omega\rVert^2\le C_\tau,\qquad
 C_\tau=\frac{3\cdot72^2}{\tau^3}(1+\tau)^3 e^{10\tau}.
 \tag{14}
$$

This is [light-spinor, §2](light-spinor.md#2-a-local-inverse-transfer-estimate) with a change in its last step. We give the argument because that step used positivity of a scalar vacuum wavefunction.

Before the singlet restriction, factor $K=K_I K_{\rm out}$ into the link and its two endpoint frame kernels and the rest. In their real coordinates $r$, $K_I=\sum_{\mathbf n} a_{\mathbf n}r^{\mathbf n}(r')^{\mathbf n}$, $a_{\mathbf n}=\prod_j t_j^{n_j}/n_j!$, with $t_j=\tau/3$ on link and $\tau$ on frame entries. Use only the first two frame columns. For $k_{\mathbf n}(r)=\sqrt{a_{\mathbf n}}r^{\mathbf n}$ one has $O(r)K_I(r,r')=\langle k(r),l(r')\rangle$: for each monomial $r^\alpha$ of $O$ insert its signed coefficient times $a_{\mathbf n}(r')^{\mathbf n}/\sqrt{a_{\mathbf n+\alpha}}$ at index $\mathbf n+\alpha$ of $l$. There are at most 72 signed monomials, each with one entry per variable. Their individual squared norms are bounded by $e^{5\tau}(1+\tau)^3\thinspace 3/\tau^3$ by summing the exponential series. Since $K_I\ge e^{-5\tau}$,
$|\langle l(r),l(r')\rangle|\le C_\tau K_I(r,r')$ pointwise.

Insert $\mathcal T\Omega=\lambda\Omega$ to the right of $O$, which commutes with $F$. Cauchy in the kernel feature spaces, with the Fock inner product, gives

$$
 \lambda^2|\langle u,O\Omega\rangle|^2
 \le\langle u,\mathcal T u\rangle\thinspace 
 \langle\Omega,F^\dagger(\langle l,l'\rangle K_{\rm out})F\Omega\rangle .
$$

For the last factor take the normalized vacuum trace, inserting singlet projections around the modified kernel if necessary. Divided by $\lambda$ it is the limit at large $N$ of the original path integral with **one** crossing kernel replaced, divided by the ordinary integral. The pointwise kernel bound still holds for each gauge rotation in the projection. No Fock factor was modified, and after contraction $\det D>0$. Hence the last factor is at most $\lambda C_\tau$, proving (14) by duality. For a degenerate vacuum the displayed inequality is read after Cauchy over the direct sum.

Take $U=\log(10^8 C_\tau)$. Then $\lVert \mathbf1_{(U,\infty)}(H)O\Omega\rVert \le10^{-4}$. From (13), the Haar comparison and the odd gap,

$$
\begin{split}
 \tfrac12\sqrt{e^{-c_{\ast}}/3-10^{-8}}-2a
 &\le\lVert \mathbf1_{[\theta,U]}(H)G\Omega\rVert
 \le\lVert G\Omega\rVert \le\tfrac12\sqrt{e^{c_{\ast}}/3}+2a,\\
 \lVert \mathbf1_{(U,\infty)}(H)G\Omega\rVert &\le 2a+5\cdot10^{-5}.
\end{split}
 \tag{15}
$$

In particular $\theta\le M_-\le M_G\le U$. The spectral measure here is $d\mu_G(u)=\langle G\Omega,dP_H(u)G\Omega\rangle$, with total weight $\lVert G\Omega\rVert^2$. No identification of its support with the whole odd sector is needed.

## 5. The same electric operator has a light variation

Use the strictly local creators $b_{xr}^\dagger=(c^\dagger(1+M)^{-1/2})_{xb,r}$. They commute with the electric field, unlike (5).

Define the translated observable $O_{y,i}$ just as $O$ on the positive link from $y$ in direction $i$. Take

$$
 Q_\alpha=\sum_{y,i,r}(\sigma_i)_{\alpha r} b_{yr}^\dagger O{}_{y,i},
 \qquad q=b_{x\uparrow}^\dagger O .
$$

These are trial operators on a slice, using a one-sided link convention. The charge is odd under both fermion parity and $\mathcal C$. Let $z=[(1+M)^{-1}]_{bb}=15/52$. The canonical anticommutators and Pauli matrices give

$$
 \{Q_\alpha,Q_\beta\}=0,\qquad
 \{Q_\alpha,Q_\beta^\dagger\}
   =z\delta_{\alpha\beta}\sum_{y,i}O{}_{y,i}^2,\qquad
 [Q_\uparrow,G]=[q,G]=i b_{x\uparrow}^\dagger D_e^2 .
 \tag{16}
$$

The mixed bracket is a multiplication operator, **not** the Hamiltonian or a spatial translation. This is an exact algebraic check, independent of the spectral test.

For $f=D_e^2$ or $O^2$ set $v_f=b_{x\uparrow}^\dagger f\Omega$ and $\hat v_f=\hat b_{x\uparrow}^\dagger f\Omega$. The resolvent integral gives $\lVert v_f-\hat v_f\rVert \le12\kappa/2^{3/2}$. Both squared norms are at most $C_0=z(5/16)e^{c_{\ast}}$ by the equal-time canonical bound and $B^{-1}\le(1+M)^{-1}$. In contrast, the separated reading $\langle\hat v_f,e^{-H}\hat v_f\rangle$ is the expectation of $f(1)f(0)$ times the upper $b$ propagator at one site, **in the full law (2)**. For every background the inverse differs from its value at $\kappa=0$ by at most $6\kappa$ in norm by accretivity and the resolvent identity. At $\kappa=0$ the unlimited-time upper contraction is $(2^{-2}+13^{-2})/2>1/8$. The two Haar factors give $1/9$. Consequently

$$
 \lVert Lv_f\rVert \ \ge\
 \sqrt{\frac{(1/8-6\kappa)e^{-2c_{\ast}}}9-\frac{C_0}{16}}
       -\frac{12\kappa}{2^{3/2}}>0.09 .
 \tag{17}
$$

Here $L=\mathbf1_{[0,h]}(H)$ and $h=\log16$. This proves the claimed low variation with $f=D_e^2$, not merely a light input mass.

For the other choice $f=O^2$ let $P=\mathbf1_{[M_G,U]}(H)\mathbf1_{\mathcal C=-1}$. Since $PG\Omega=\mathbf1_{[0,U]}(H)G\Omega$, (13)–(15) give $\lVert PG\Omega-iO\Omega/2\rVert \le2a+5\cdot10^{-5}$. Hence

$$
 \lVert LqP G\Omega\rVert \ge0.09/2-2\sqrt z\thinspace (2a+5\cdot10^{-5})>0.044 .
$$

Divide by $\lVert G\Omega\rVert <0.289$. For $X=LqP$ the equation $H_L X-XH_P=L[H,q]P$ can be inverted by integrating $-e^{tH_L}L[H,q]P e^{-tH_P}$ over $t\ge0$. This gives the last bound of (1). In particular $\lVert L[H,q]P\rVert /(M_G\lVert q\rVert )>0.045$. The matrix elements can equivalently be defined by the two projected Hamiltonians, without an unbounded commutator on the whole Hilbert space.

The lighter response can be arranged below any prescribed $0<h<\theta$ by changing the even mass $1$ to $m\in(0,e^h-1)$ and taking sufficiently small **nonzero** $\kappa,\tau$. In (10) replace $a_+$ by $1+\min(m,12)+3\kappa$. At a fixed integer separation $n$, the sufficient lower comparison for the squared norm of $L\hat v_f$ is now

$$
 \left(\tfrac12(1+m)^{-(n+1)}-6\kappa/m_{\ast}^2\right)e^{-2c_m}/9
       -e^{-nh}\tfrac5{16}e^{c_m}/(1+m_{\ast}),
$$

where $m_{\ast}=\min(m,12)$ and $c_m=22\tau+112\kappa/m_{\ast}$. Use it when the first bracket is positive. At zero couplings some finite $n$ gives strict separation. First fix $n$, then decrease the couplings to retain the margin and absorb $\lVert v_f-\hat v_f\rVert \le12\kappa/(1+m_{\ast})^{3/2}$. The finite-band argument likewise works with smaller error tolerances in (13)–(15). This is a family of interacting examples, not a uniform assertion at zero fermion mass.

## 6. A rate for the summed charge and the direction of implication

Use real time $Q(t)=e^{itH}Q_\uparrow e^{-itH}$ and write

$$
 A_L(t)=L[Q(t),G]\Omega,\quad
 B_{\rm rate}=\sup_{t\ne0}\frac{\lVert A_L(t)-A_L(0)\rVert }{|t|},\quad
 C(s)=\langle v_{D_e^2},e^{-sH}v_{D_e^2}\rangle.
$$

In the second ordering interpret $LG$ by $(GL)^\dagger$, bounded at fixed volume. The first ordering has frequencies at most $h-M_G$, the second at least $M_-$. Indeed $G\Omega$ and $Q_\uparrow\Omega$ are both odd; neither ordering uses a one-particle truncation. Put $\delta=M_--h>0$.

For an elementary time filter take $g(\omega)=\sqrt{2/\delta}\cos(\pi\omega/\delta)$ on $[-\delta/2,\delta/2]$, zero elsewhere. With the unitary Fourier convention $w(t)=|\widehat g(t)|^2$ has integral one and second moment $\pi^2/\delta^2$ by Plancherel. Its Fourier transform is proportional to the autocorrelation of $g$, zero at and beyond $\pm\delta$. Hence $\int w(t) A_L(t)\thinspace dt=0$ by the two spectral decompositions. Subtract $A_L(0)$ and apply Cauchy:

$$
 B_{\rm rate}\ge\frac{M_--h}{\pi}\lVert Lv_{D_e^2}\rVert ,\qquad
 \boxed{\quad\frac{B_{\rm rate}}{M_-\sqrt{C(s)}}>0.03\quad(s\ge0).}
 \tag{18}
$$

We used $C(s)\le C_0$, $h/M_-\le2/3$ and (17). This is a finite-difference rate for a normalized trial charge, not the value of a Wilson coefficient. If a differentiable Ward identity is available, the supremum of the norm of the projected response to $i[H,Q(t)]$ bounds this rate from above. No derivative at a single time is inferred. Nor does a nonzero commutator for a single density establish nonconservation of the sum: (18) is the separate test.

**Scope and next test.** The odd spectral separation plus a nonzero low variation forces a dynamical mismatch. Neither input alone forces it. The mass splitting between the two internal parities and the choice of current are independent data. In particular we can lower the even spinor scale while retaining the same guaranteed odd edge. This does not fix a function $m_{uds}(M_G)$, nor does the bound establish that the exact edge is independent of the even mass. A gapped supersymmetric multiplet would have no such low variation. An exactly conserved local supercurrent can survive spontaneous breaking; a nonzero divergence of the trial charge does not diagnose a Goldstino. The [continuum threshold argument](gluon-threshold.md) requires its own locality and spectrum hypotheses.

The inequalities hold before increasing the spatial volume or removing the scalar regulator. Any weak spectral limits at fixed couplings retain the support exclusions and the indicated positive weight on closed bounded windows. We do not construct a global infinite-volume charge. The scale $\log64$ in lattice units diverges in physical units under naive refinement. No interacting continuum trajectory is established.

To test a gauge origin of breaking, start from a parent with a verified translation bracket and specify an independent change of gauge dynamics, holding the spinor matching fixed. Track the first odd continuum, not just a vector pole, and the two ordered responses of that **same** current. In (10) the precise vulnerability is a light odd carrier: the odd temporal sum ceases to converge at $e^\theta\ge a_-$. This identifies which propagation to resolve next; it does not prove that the electric threshold collapses there. A magnetic vector in a dual theory still needs an independent electric operator map.

Run `python3 controls/oriented_transport.py` for the one-pair Fock/determinant identity with both seams, the sign equations through four hops, the zero-momentum orientation term, the one-link moments and rational margins. These finite checks complement, rather than replace, the uniform arguments.
