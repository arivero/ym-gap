# A rank step by varying a pure gauge interval

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical calculation on the isotropic Wilson history. We ask
whether an ordinary four-dimensional $SU(2)$ mass gap gives a gap
after releasing the other five generators of $SU(3)$. The comparison
below separates the matching of the $SU(2)$ input from a dynamical
estimate on the release. Its finite-box version uses two deformation
insertions at a positive physical separation. It never differentiates
an eigenvector or divides by the gap one is trying to prove.

## 1. Keeping or removing the extra circle

Write $G=SU(3)$, $H=SU(2)$ fixing the unit vector $e_3$, and
$K=S(U(2)\times U(1))$ fixing its line. For the metric sphere,
the independent Hopf phase and the isotropy generator are distinguished
in [the subgroup calculation §5](interval-and-lifts.md). The latter is
$i\,{\rm diag}(1,1,-2)$. The electric energy of a nonconstant
angular harmonic concerns a different operator from the energy of
a gauge-invariant four-dimensional state.

On the interval with full $G$ at one end and $K$ at the other,
the four off-block vectors have lowest tree momentum $\pi/(2L_5)$.
The central vector is still a zero mode. A pure Maxwell product at
that stage costs a definite amount in the precise finite box used
below. In spatial side $2T$ the six smallest nonzero momenta have
modulus $\pi/T$ and two polarizations apiece. At inverse temperature
$T$ the vacuum probability of the full product satisfies

$$
                p_0\le (1+12 e^{-\pi})^{-1}.
$$

The estimate needs only the transverse one-photon states, without
any electric winding sectors. The ordinary $SU(2)$ vacuum times
one photon is allowed. At this stage the gap in the $SU(2)$ sector
alone is fully compatible with failure of the full-spectrum test.
This statement assumes a genuinely free Maxwell factor. The
restricted Wilson action on $K$ is mixed at finite mesh,
as shown after [equation (K7)](interval-and-lifts.md).

Overlapping line stabilizers require care. For two distinct
nonorthogonal lines the unitary eigenvalues on the two lines must
coincide. Their common stabilizer acts as a scalar on the two-plane
and by the compensating determinant on its complement. Hence a
circle survives. For orthogonal lines a two-torus survives.
Three lines spanning $\mathbb C^3$ with connected graph of
nonorthogonal pairs leave only the centre. Two distinct **vector**
stabilizers for independent vectors have trivial intersection.
These are intersection statements, while two suitable root
$SU(2)$'s generate the full Lie algebra by commutation. Simultaneous
hard restrictions select the intersection. They do not reconstruct
the spectrum of the generated algebra. On a genuine interval with
restrictions at both ends, the relative transport has double-coset
data, since a gauge transformation at a restricted end need not
be able to set the transporter to one. For example
$|e_3^\dagger V e_3|$ survives the two line stabilizers. Fixing
this datum discards an integration in the original theory.

We therefore start directly at $H$, so that the central generator
is released along with the off-block directions. In a classical
interval interpretation the broken vector components are Dirichlet
at the restricted end and Neumann at the full end. The broken
normal fields have the opposite boundary conditions, with no
scalar zero mode. A vector stabilizer need not be the fixed group
of an involution. We use a boundary subgroup condition, as in the
variational construction of
[Hebecker and March-Russell §4.1](https://arxiv.org/pdf/hep-ph/0107039#page=12).
Only the following finite pure gauge action is needed in the proof.

## 2. A positive interpolation with the two required endpoints

Use one extra interval bond at each four-dimensional vertex, with
full $G$ on one layer and $H$ on the other. The $G$ layer
has Wilson coefficient $b=\beta_3/3$ multiplying the real
fundamental trace. The $H$ layer has zero horizontal plaquette
coefficient. The mixed plaquettes have coefficient $\kappa\ge0$.
There are no site matter fields. Fix the vertical links to identity
using the full end and integrate each lower-layer $H$ link.
With probability Haar and an immaterial normalization per link,
the exact remaining weight is

$$
 e^{b\sum_p\operatorname{ReTr}U_p}\prod_e l_\kappa(U_e),\qquad
 l_\kappa(U)=\int_H k_\kappa(Uh^\dagger)\,dh,\qquad
 k_\kappa(U)={e^{\kappa\operatorname{ReTr}U}\over
                       \int_G e^{\kappa\operatorname{ReTr}V}\,dV}.
                                                               \tag{I1}
$$

The same kernel is used for temporal and spatial links. At
$\kappa=0$ this is exactly the target $G$ theory. At
$\kappa\to\infty$ with finite lattice fixed, $l_\kappa\,dU$
tends to Haar on $H$. On that subgroup
$\operatorname{ReTr}_3 U_p=1+\operatorname{ReTr}_2 U_p$.
Thus the other endpoint is pure $SU(2)$ at coefficient
$b_2=\beta_2/2$ if $b=b_2$ there. The extra plaquette constant
cancels from normalized spectra. This choice avoids any inference
about an interacting five-dimensional continuum limit.

Here is positivity on a common Hilbert space of the upper spatial
links. The convolution with $k_\kappa$ is positive, since the
exponential expands with nonnegative coefficients into tensor powers
of the defining representation and its dual. Its Fourier blocks
are nonnegative scalars. Convolving with Haar on $H$ multiplies
them by the orthogonal projections onto the $H$-invariants, giving
positivity for $l_\kappa$ as well. If $\Gamma$ denotes the
unitary action of the site gauges on the upper spatial links, then
$\int\Gamma(g)\prod_x l_\kappa(g_x)\,dg_x$ is positive by the
same argument. It commutes with the product of the usual central
Wilson kinetic convolutions on the spatial links. Sandwich this
product with the square root of the spatial weight in (I1). This
gives the positive self-adjoint transfer $L$ whose powers have
the required torus traces. At every finite $b>0,\kappa\ge0$ it
has a strictly positive continuous kernel and a simple Perron
eigenvalue. Null directions, including extra gauge directions on
release, make no contribution to positive-time traces.

Take the short length $m=T/a$ even and at least four, with three
spatial lengths $2m$. The coefficients $b_2(a)$ and
$b_3(a,R)$ at the two ends are matched separately in physical
units. At one loop $b_r=2/g_r^2\sim 11r\log(1/a)/(12\pi^2)$.
Setting $b_2=b_3$ would give $a_2=a_3^{3/2+o(1)}$ in
fixed reference units at fixed transmutation scales. The resulting
smaller $SU(2)$ physical box would not be the
same physical seed. See [the running calculation (K8)](interval-and-lifts.md).
We allow both $b$ and $\kappa$ to vary along a comparison
path. Only the released endpoint is used to extrapolate $SU(3)$.

## 3. Separating eigenvalue motion from rotation

On any piecewise smooth path $s\mapsto (b,\kappa)$ with finite
coefficients define

$$
 Z=\operatorname{Tr} L^m,\quad D={L^{m/2}\over\sqrt Z},\quad
 p_i={\lambda_i^m\over Z},\quad
 \alpha=\arccos\sqrt{p_0},\quad
 c={\operatorname{Tr}(\dot L L^{m-1})\over Z},\qquad W=\dot L-cL .
$$

The eigenvalues are ordered with the Perron root first. The angle
measures the ground-state probability. It can remain small while
the Perron eigenvector rotates through a large angle in the space of
raw links. For an integer $r\ge0$, set

$$
 W_r=(I-\operatorname{ad}_D^2)^r W,\qquad
 \operatorname{ad}_D B=DB-BD,\qquad
 C_r={\operatorname{Tr}(W_r L^{m/2-1}W_r L^{m/2-1})\over Z}.
                                                               \tag{I2}
$$

Here $I$ acts on operators. No representation of the eigenvectors
is required to form the traces. For $r=0$, $C_0$ is the connected
covariance on the periodic Wilson system of the two single-step
log-weight derivatives halfway around the short circle. Assign half
the spatial variation to each neighboring step. Differentiating one
step inserts $\dot L$, including the derivative of the temporal
link factors. Centering via $c$ subtracts the disconnected product.
For every finite $r$, expansion gives a finite linear combination
of traces with the same two insertions, extra powers of $L^{m/2}$
and explicit partition normalizations. In particular no pair of
insertions has to be brought to coincident physical time.

**Spectral variation bound.** For any $s_0<s_1$ on this path,

$$
 |\alpha(s_1)-\alpha(s_0)|
       \le {m\over2}\int_{s_0}^{s_1}\sqrt{C_r(s)}\,ds,\qquad
   0\le C_{r+1}\le C_r.                                      \tag{I3}
$$

To see this, choose a basis diagonalizing $L$ and within each
equal-eigenvalue space diagonalize the compression of $\dot L$.
In (I2) every matrix element is multiplied by
$[1-(\sqrt{p_i}-\sqrt{p_j})^2]^r$, a number in $[0,1]$.
The trace defining $C_r$ is a sum of squares with weights
$\lambda_i^{m/2-1}\lambda_j^{m/2-1}/Z$. In particular

$$
 C_r\ \ge\ \sum_{i:\lambda_i>0} p_i x_i^2,\qquad
 x_i={\dot L_{ii}\over\lambda_i}-c,\qquad \sum_i p_i x_i=0.
                                                               \tag{I4}
$$

Only the derivative of the simple top eigenvalue is needed.
It gives $\dot p_0=m p_0 x_0$. Cauchy on the other eigenvalues
gives $p_0 x_0^2/(1-p_0)\le C_r$, proving (I3). At a rank-one
limit use continuity. At fixed cutoff $C_r$ decreases to the
diagonal sum in (I4) by dominated convergence. Thus one can
suppress a large change of eigenvectors with finite polynomials
and no assumed lower bound on level spacings. One must still
control the remaining spectral variation.

One can also work with the pressure sign if known. Write
$O_s$ for the single-step insertion before centering, and
$\langle\cdot\rangle_l$ for the trace at length $l$ with
the same transverse sizes. Then

$$
 {d\over ds}\log {Z(2m)\over Z(m)^2}
     = 2m\,(\langle O_s\rangle_{2m}-\langle O_s\rangle_m).
                                                               \tag{I5}
$$

This follows by cyclicity. It is the interval counterpart of
[the pressure difference in the box error budget §4](../box-error-budget.md).
Unlike an estimate that uses a sign of ordinary plaquette averages,
(I3) only uses positivity of the transfer and a separated response.
Its price is that it counts spectral motion in both directions.
At $\kappa=0$ the first derivative for a variation of $\kappa$
alone vanishes on the gauge-invariant sector. Indeed
$\partial_\kappa l_0(U)=\operatorname{Re}U_{33}$, whose Haar
gauge average vanishes on a single link. The following comparison
continues that cancellation to the first nonzero invariant term.

## 4. Controlling the ends of the interpolation

Let $V=m(2m)^3$ denote the number of sites in the short box and
$\mathcal P=Z(2m)/Z(m)^2=\sum_i p_i^2$ its purity. At the hard
end the estimate underlying [the finite-stack bound (K7)](interval-and-lifts.md)
with one interval bond gives

$$
 |\log\mathcal P(b_2,\kappa_H)-\log\mathcal P_{SU(2)}(b_2)|
          \le C V(b_2^2+b_2)/\kappa_H                            \tag{I6}
$$

when $\kappa_H\ge C(1+b_2^2+b_2)$. Specifically, write each
upper link as $e^{X_e}h_e$ with independent symmetric increments
of variance $O(1/\kappa_H)$. The horizontal log-weight change
has linear coefficients bounded by $C b_2$ and remainder at most
$C b_2\sum |X_e|^2$. The moment argument in (K7) bounds the
conditional partition ratio uniformly in $h$ before normalizing
the boundary law. Use both boxes. The plaquette constant from
the singlet entry cancels. No upper estimate on a spectral
projector of the limiting singular kernel is needed.

At the released end, let $\alpha_\rho(\kappa)I$ be the Fourier
coefficient of $k_\kappa$ in irrep $\rho$, and $F$ the
fundamental. For all sufficiently small $\kappa_G>0$,

$$
 \begin{split}
 b_G&=b_3(a,R)-2\alpha_F(\kappa_G)^4,\qquad
               \alpha_F(\kappa)=\kappa/6+O(\kappa^2),\\
 |\log\mathcal P(b_G,\kappa_G)-\log\mathcal P_{SU(3)}(b_3)|
       &\le C V\kappa_G^6 .                                    \tag{I7}
 \end{split}
$$

The bound is uniform in the coupling $b_3$ of the actual
isotropic box once $b_G>0$.

**Proof.** Average the product of link densities over independent
upper site gauges. This leaves the partition integral unchanged,
including on the doubled box. For $u=l_\kappa-1$ set

$$
 A(U)=\int\prod_{e=(x,y)}[1+u(g_x U_e g_y^\dagger)]\prod_x dg_x,
 \qquad t=\|u\|_\infty\le e^{6\kappa}-1.
$$

Expand into edge sets. A component with a degree-one vertex has
zero integral, and disjoint components factor. The activity $z(C)$
of a connected surviving component with $q$ edges satisfies
$|z(C)|\le t^q$. At most $8^{2q}$ connected edge sets of size
$q$ contain any chosen site, by walking along a doubled copy of
each edge. On these bipartite lattices of even periods larger than
four the only possibilities below six edges are single plaquettes.
Indeed a five-edge graph of minimum degree two has at most five
vertices. Five would force a five-cycle, and a simple bipartite
graph on four vertices has at most four edges.

To keep the logarithm uniform in volume, let $A_S$ use the
induced subgraph on sites $S$. Deleting $x\in S$ gives

$$
 {A_S\over A_{S\setminus x}}
 =1+\sum_{C\ni x}z(C)
          {A_{S\setminus V(C)}\over A_{S\setminus x}} .
$$

If all earlier ratios differ from one by at most $1/2$, the
last ratio is bounded by $2^q$ by successive deletions. The
geometric sum from $q=4$ is $O(t^4)<1/2$ for sufficiently
small $t$, closing the induction. Thus each plaquette enters
with factor $1+O(t^4)$, and larger terms cost $O(t^6)$ per
site. Take logs and telescope the deletions to obtain
$\log A(U)=\sum_p z(p)+O(V t^6)$.

For a plaquette, orient the four edges around the loop using
$u(U^{-1})=u(U)$. Schur orthogonality at its four sites gives

$$
 z(p)=\sum_{\rho\ne{\bf1}}\dim(V_\rho^H)\,
                  \alpha_\rho(\kappa)^4\,\chi_\rho(U_p).
$$

Each Fourier block has the projector onto $V_\rho^H$, and
the four projectors multiply to the same projector. The fundamental
and its dual each have one invariant line. Their total is
$2\alpha_F^4\operatorname{ReTr}U_p$. Expanding the normalized
exponential to first order gives the coefficient in (I7).
For all remaining nontrivial irreps the sum of
$(\dim\rho)^2|\alpha_\rho|^2$ is $O(\kappa^4)$ by Parseval on
the Taylor remainder. Their contribution is bounded by the square
of this sum. Thus the stated shift cancels the leading invariant
term pointwise and the log partition comparison on both volumes
proves (I7).

For instance one may take $\kappa_H=m^6(1+b_2^2+b_2)$ and
$\kappa_G=m^{-1}$. The two errors then vanish at fixed physical
$T$. The estimates use the regulated four-dimensional volumes.
They do not justify a small fixed coupling at one end or a large
fixed coupling at the other before sending the mesh to zero.

## 5. Exact endpoints on a fixed space of bond coordinates

We can eliminate even the endpoint errors by changing only the
mixed plaquette law of the auxiliary interval. Use two independent
Haar $G$ elements, with least-length traceless skew logarithms
$X,X'$. The ambiguity of the cut locus is Haar null. Their law
is conjugation invariant, their norms are bounded at fixed rank,
and each exponential has Haar law. Define

$$
 R_z=e^{zX}e^{-zX'},\qquad U_z=R_z h,\qquad
             h\sim{\rm Haar}(H),\qquad 0\le z\le1 .              \tag{I8}
$$

All three variables are independent on each bond, and the triples
are independent in the reference measure. The law of $R_z$ is a
central convolution square $\mu_z*\check\mu_z$. Its Fourier
blocks are nonnegative scalars. It is the mixed plaquette law on
the interval in vertical gauge. Equivalently before gauge fixing,
each mixed plaquette has this central weight with respect to the
relative group element. At $z=0$ use the delta constraint as a
measure. The variables in (I8) are integration coordinates, with
no added kinetic terms or site matter.

Work on the product $L^2$ of the **fixed** spatial triple laws.
Insert $U_z$ in the upper-layer Wilson plaquettes and integrate
the temporal triples at each step. The symmetric transfer is the
kernel

$$
 L_z(\xi,\xi')=
 e^{b(z)[W(U_z(\xi))+W(U_z(\xi'))]/2}
 \int \exp\!\left[b(z)\sum_{e=(x,y)}
  \operatorname{ReTr}\big(U_{z,e}(\xi)^\dagger V_{z,x}
                         U_{z,e}(\xi')V_{z,y}^\dagger\big)\right]d\nu ,
                                                               \tag{I9}
$$

where $W$ sums real spatial plaquette traces, $V_{z,x}$ uses
the same triple law on a temporal link, and $\nu$ is their
product reference measure. Choose any smooth positive $b(z)$
with endpoints $b_2(a)$ and $b_3(a,R)$. The kernel is smooth
in $z$ in Hilbert–Schmidt norm at each finite cutoff, including
the two ends, since each bond has bounded speed and $b(z)$ is
smooth. The positivity proof of §2 works for the temporal law
$\mu_z*\check\mu_z*{\rm Haar}(H)$. More explicitly the kinetic
kernel on the $G$ spatial configurations is a continuous
positive-definite kernel by convolution and gauge averaging.
Pulling a positive-definite kernel back to any bond coordinates
and multiplying by the positive spatial half weights preserves
positivity. This also covers the singular end.

At zero $U_0=h$, so the nonzero transfer spectrum is exactly
that of pure $SU(2)$ up to the common singlet plaquette constant.
At one $R_1$ is Haar on $G$, so $U_1$ is Haar as well and the
nonzero spectrum is exactly that of the target $SU(3)$ Wilson
transfer. In both cases pullback by the map to physical links is
an isometry, and functions of zero conditional mean at fixed
physical links lie in the kernel. These endpoint identifications
hold for marked integrals of the physical links as well as for the
unmarked partition function. For $b'(0)=b'(1)=0$ the first
variation of each unmarked partition trace vanishes at both ends.
At zero use $E(X-X')=0$. At one, varying either factor leaves an
independent Haar factor unchanged, so the first derivative of the
convolution against any smooth bond function vanishes. These facts
place no bounds on the middle of the path.

## 6. A finite thermal criterion if the seed box is controlled

For (I9), use (I2)–(I4) directly with $s=z$. Write
$\mathcal P_2=\operatorname{Tr} L_0^{2m}/(\operatorname{Tr}L_0^m)^2$.
On a common subsequence of the ordered limits for one fixed $T$
it suffices to prove

$$
   \arccos\sqrt{\mathcal P_2}
       +{m\over2}\int_0^1\sqrt{C_r(z)}\,dz
       \ \le\ \arccos (19/20)^{1/4}+o(1).                     \tag{I10}
$$

Indeed $\sum p_i^2\le p_0$ at the seed, and at release
$\sum p_i^2\ge p_0^2$. Thus (I3) gives target purity at least
$19/20-o(1)$. On the unchanged final Wilson action the
[one-box theorem (1)–(5)](../box-purity.md) yields
$\Delta_\alpha\ge1/(5T)$ in each matched phase. The same test
works on the Wilson mixed-plaquette path with (I6)–(I7) and the
endpoint choices in §4. The integral is a sufficient upper bound,
and in particular gives no credit for a later recovery of purity.
Visiting the free Maxwell product of §1 exceeds this length budget
already at the intermediate stage.

One can optimize the path before attempting a uniform bound. In
(I2) use separately the derivatives with respect to $z,b$, center
each one, and polarize $C_r$ into the positive two-by-two matrix
$M$ on coupling variations. At unit $z$ speed, when $M_{bb}>0$,

$$
 C_r=M_{zz}-{M_{zb}^2\over M_{bb}}
                +M_{bb}\left(b'(z)+{M_{zb}\over M_{bb}}\right)^2 .
                                                               \tag{I11}
$$

When $M_{bb}=0$, also $M_{zb}=0$. The first term after
subtraction is the portion of the release response inaccessible
to a simple change of scale. A proposed path must still hit both
matched couplings. Neither cancellation of the first derivative
at the endpoints nor a formal choice of the locally optimal slope
controls (I10).

The ordinary infinite-volume $SU(2)$ gap alone supplies no
estimate here on the total weight of all finite-volume sectors on
the seed box. To use precisely that ordinary gap as the input we
give a different criterion next.

## 7. A conditional induction from an ordinary physical gap

Here is a version that uses no seed purity or finite-volume
$SU(2)$ gap. Its extra hypothesis is an estimate on **marked**
intervals at the returning volume. Use the physical matching and
density assumptions of [the return argument §3](../box-purity.md)
at the two endpoints. Assume the ordinary $SU(2)$ Hamiltonian
has no spectrum in $(0,\Delta_2)$. The comparison interpolation
(I8)–(I9) is made separately on every returning torus of even time
length $M=R/a$ and the original spatial side $R$.

Take a bounded positive-time word with transfer insertion $A_z$
of fixed physical duration. The terminal word at $z=1$ is the
desired $G$ word. The seed can be a different $H$ word. Use
the same number of steps by padding their supports. At finite
cutoff a source interpolation is possible, for example by taking
a smooth linear combination of endpoint insertions in (I8).
One may take the seed insertion as a function of the $h$ links
and the final one as a function of the upper links. The actual
marked kernels include the $z$-dependent Wilson weights on
their entire slabs. Use smooth bounded preparations first, with
the endpoint word limits taken in reflected norm. No uniformity
of derivatives of arbitrary bare words is assumed here.

Use the increment and its reversed word,

$$
 B=A_z L^u-L^u A_z,\qquad B^\dagger=L^u A_z^\dagger-A_z^\dagger L^u ,
$$

where $u$ is a positive fixed physical delay in lattice steps.
The total duration of $B$ is $l$ steps. Write $Z_M=\operatorname{Tr}L^M$.
For a waiting time $r$ and an additional physical delay $t_0>0$
of $t=t_0/a$ steps set $q=M/2-l-2r-t$. Assume $q\ge1$,
automatic for fixed physical insertions and waits on the returning
tails. Define a pair of Hilbert–Schmidt kernels and its squared norm

$$
 Y_r={1\over\sqrt{2Z_M}}\big(
       L^r B L^{M/2-l-r},\quad L^r B^\dagger L^{M/2-l-r}\big),
 \qquad G_r=\|Y_r\|^2 .                                       \tag{I12}
$$

The sum of the two reflected norms is useful at a finite period.
It removes the sign ambiguity from weights running around the
opposite side of the circle. The finite loss has an explicit
positive factorization. Set

$$
 C_{ij}={L^{r+i+j}[L^2,B] L^{r+t+q-2-i-j}\over\sqrt{2Z_M}},
 \quad 0\le i<t,\quad 0\le j<q,\qquad
 E_r=G_r-G_{r+t}=\sum_{i,j}\|C_{ij}\|_{\rm HS}^2 .              \tag{I13}
$$

Indeed for each entry of $B$ in an eigenbasis of $L$ with
eigenvalues $x,y$, the difference of its two symmetrized
weights before normalization is

$$
    (xy)^{2r}(x^{2t}-y^{2t})(x^{2q}-y^{2q}) .
$$

Expand both differences against $x^2-y^2$. This proves (I13)
even for zero eigenvalues. In particular $\|C\|\le\|Y_r\|$,
where the column $C$ has all the displayed components.

### A positive sufficient bound with no inverse loss

Put $\delta_2=1-e^{-2t_0\Delta_2}$ and choose $0\le c<\sqrt{\delta_2}$
independently of the word and the wait. For each mesh let $Q_z$
be a prescribed bounded skew-adjoint operator on the **one spatial
layer** reference space of (I9). It acts by the same commutator
on each kernel of both columns. The choice $Q_z=0$ is admissible.
Use $\mathcal D F=\dot F+[Q_z,F]$, and set

$$
 \mathcal B_\varepsilon=
  \int_0^1{\|\mathcal D C\|+\|\mathcal D Y_r\|
                  \over\sqrt{G_r+\varepsilon}}\,dz,
             \qquad \varepsilon>0 .                           \tag{I14}
$$

The uncompensated test uses just the two ordinary derivatives.
There is **no factor $1/E_r$**. In particular this quantity
can be computed whether or not a small value of $E_r$ occurs.
The only denominator is the regularized preparation norm.

**Conditional rank step.** Suppose for every fixed target word and
every $r=kt$, $k\ge0$, there are interpolations and specified
fields as above for which

$$
       \limsup_{\varepsilon\downarrow0}\,
       \limsup_{R\to\infty}\limsup_{a\downarrow0}
                 \mathcal B_\varepsilon \le c .               \tag{I15}
$$

The endpoint limits are on the matched histories, with each fixed
preparation approximation taken in the prescribed order. It suffices
that these bounds hold on common limit tails for every finite list.
Then the ordinary physical $SU(3)$ gap satisfies

$$
  \boxed{\quad \Delta_3\ \ge\
       {-1\over 2t_0}\log\big[1-(\sqrt{\delta_2}-c)^2\big] .
       \quad}                                                  \tag{I16}
$$

**Proof.** Append a fixed scalar component $\sqrt\varepsilon$
to both columns, with zero derivative and zero action of the
commutator. Put $v_\varepsilon= \sqrt{(E_r+\varepsilon)/(G_r+\varepsilon)}$. A commutator
with a skew operator contributes zero to the real derivative
of a squared Hilbert–Schmidt norm. Differentiate the ratio of
norms and use $v_\varepsilon\le1$ to obtain

$$
       |v_\varepsilon(1)-v_\varepsilon(0)|
                         \le\mathcal B_\varepsilon .
$$

At the matched seed, both increments have zero projection onto
energy zero by the factor $1-e^{-auH}$. Ordinary spectral
calculus thus gives $G_{r+t}\le e^{-2t_0\Delta_2}G_r$ in
the seed limit. Consequently the regularized initial ratio is
at least $\sqrt{\delta_2}$, including for a vanished seed
increment. Take the limits in (I15). At release this gives
$E_r\ge(\sqrt{\delta_2}-c)^2G_r$, also valid for zero
target norm. The use of a different interpolation at a different
wait leaves the **same terminal word and its reverse**.
Iterating at $r=kt$ gives the exponential upper bound on the
sum of their two physical norms. Each nonnegative summand therefore
has no energy support in $(0,\Delta_3)$ with the right side of
(I16) as threshold. The increment filter is nonzero at every
positive energy. Remove it and use density of the matched words.
The same continuity and support hypotheses as in the return
argument pass this exclusion to each selected phase.

There is a second sufficient condition when a finite relative
bound is more natural than the small absolute one in (I15).
Replace the integrand in (I14) by

$$
      {\|\mathcal D C\|\over\sqrt{E_r+\varepsilon}}
         +{\|\mathcal D Y_r\|\over\sqrt{G_r+\varepsilon}}.
                                                               \tag{I17}
$$

A uniform upper bound $L_*$ on that integral in the same limits
gives $E_r/G_r\ge e^{-2L_*}\delta_2$ at release by differentiating
$\log v_\varepsilon$. The corresponding threshold replaces
$(\sqrt{\delta_2}-c)^2$ in (I16) by $e^{-2L_*}\delta_2$.
This second test is sensitive to small losses. The positive test
(I14) avoids that denominator altogether.

## 8. Which positive response has to be controlled

Allowing unrestricted skew operators on an entire column would
make a logarithmic test circular. In fact for a differentiable
nonzero real vector $f$, decompose
$\dot f=\alpha f+w$, $w\perp f$.
The skew operator
$(f\otimes w-w\otimes f)/\|f\|^2$ sends $f$ to $-w$.
Consequently
$\inf_S\|\dot f+Sf\|/\|f\|=|\partial_z\log\|f\||$.
The same holds on the realification of a complex space. Applying
this to a column normalized by the preparation norm would simply
measure variation of the scalar one wishes to bound.

The action allowed in (I14) is much smaller. A common commutator
preserves every relative Hilbert–Schmidt inner product between the
components. For example, a pair
$(\cos z\,B,\sin z\,B)$ has constant norm, but every common
commutator leaves the squared speed at least $\|B\|^2$. We give
three concrete choices that use no estimate on the final loss.

* **Direct insertion.** Use $Q=0$. In (I12)–(I14) replace
  each differentiated power by
  $\sum_{i=0}^{k-1}L^i\dot L L^{k-i-1}$, differentiate the
  marked slab by the same product rule, and use
  $\dot Z_M=M\operatorname{Tr}(\dot L L^{M-1})$.
  Squared norms are positive Grams of these sums of actual marked
  insertions. The derivative of (I9) differentiates explicit bond
  rotations, the two weights and any varied source, including the
  temporal integrals. No pointwise bound on a sum of uncentered
  bare plaquettes is implied.
* **Spatially local changes.** Fix any finite list of skew
  operators $S_d$ supported on prescribed sets of spatial
  triples. For example use the antisymmetric differences of
  rank-one operators on two bounded local functions, tensored with
  identity elsewhere. Choose the coefficients by the **unmarked**
  kernel $D=L^{M/2}/\sqrt{Z_M}$. Set
  $H_{de}=\operatorname{Re}\langle[S_d,D],[S_e,D]\rangle_{\rm HS}$
  and $c_d=\operatorname{Re}\langle[S_d,D],\dot D\rangle_{\rm HS}$.
  The choice $Q=-\sum_d[(H+\delta I)^{-1}c]_d S_d$ for any
  $\delta>0$ uses only this Gram. Substitution in (I14) gives
  an upper bound even when the list is incomplete.
* **Positive-time changes.** With the same unmarked $D$ put
  $Q_0=0$, $U_i=\dot D+[Q_i,D]$, $Q_{i+1}=Q_i+[D,U_i]$.
  Then $U_{i+1}=(I-\operatorname{ad}_D^2)U_i$.
  This implements the rotation filter of (I2) by an explicit skew
  operator for any finite $i$. One may replace $M$ throughout
  this construction by a fixed even slab thickness in mesh units
  with its own normalization. No inverse level spacing occurs.

An alternative bound cancels an arbitrary common normalization
of each preparation. Set
$\gamma=\dot G_r/[2(G_r+\varepsilon)]$, determined solely by
the norm of the **unshifted** preparation. The derivative norm
of $(C,\sqrt\varepsilon)/\sqrt{G_r+\varepsilon}$ with the same
commutator is

$$
  \left({\|\mathcal D C-\gamma C\|^2+\varepsilon\gamma^2
                    \over G_r+\varepsilon}\right)^{1/2}.       \tag{I18}
$$

The integral of (I18) may replace (I14) in (I15), because the
change of norm is bounded by the norm of the covariant derivative.
There is no use of $\dot E_r$ in specifying $\gamma$ or any of
these choices of $Q$. An equivalent direct measurement of
the square of (I18) uses the norm of the difference of the
normalized columns at $z+\xi,z$, conjugating the first by
$e^{\xi Q_z}$, dividing the **squared** norm by $\xi^2$
and taking the limit at fixed cutoff. This is a mixed overlap of
two specified slab systems. It uses no unknown spectral projector.

These are sufficient positive tests. Uncompensated changes of
ultraviolet wave functions can dominate them even when the two
endpoints separately have a gap. A seed word with nonzero physical
increment avoids the extra difficulty of growing a nonzero norm
out of the scalar regularizer. There is currently no uniform estimate
of (I14) or (I18) from the ordinary $SU(2)$ gap.

## 9. An irreducible embedding without a continuous centralizer

Let $\rho:SU(2)\to SU(3)$ be the spin-one representation.
Its image is $SO(3)$ and its kernel is $\{\pm I\}$.
Irreducibility gives centralizer $Z_3$ in $SU(3)$. The
adjoint restricts to spins one and two, since
$1\otimes1=0\oplus1\oplus2$ in spin notation and removing the
scalar gives the traceless endomorphisms. Thus the complement
has five directions and no invariant vector. The fundamental
trace on this image satisfies

$$
  \operatorname{ReTr}_3\rho(h)=|\operatorname{Tr}_2 h|^2-1 .
$$

This action is blind to the sign of each lower link. The embedding
index is four in the fundamental trace metric, as seen from the
weights $1,0,-1$ compared with $1/2,-1/2$. Retuning the
coefficient to match quadratic terms would still leave an
adjoint Wilson action at the frozen end of (I1).

**Two active layers remove this mismatch exactly.** Keep the
lower links $h$ as actual $SU(2)$ links, with their ordinary
fundamental plaquette weight. Use (I8) with $U_z=R_z\rho(h)$
and horizontal log weight

$$
 b_H(z)\sum_p\operatorname{ReTr}_2 h_p+
 b_G(z)\sum_p\operatorname{ReTr}_3 (U_z)_p,\qquad
 (b_H(0),b_G(0))=(b_2,0),\quad (b_H(1),b_G(1))=(0,b_3) .       \tag{I19}
$$

The two coefficients can be any nonnegative smooth functions
with those endpoints. In the mixed plaquette the lower group acts
through $\rho$. The joint temporal law on $SU(2)\times SU(3)$
is Haar on the graph of $\rho$ convolved with the independent
central square on the second factor. It therefore acts by a
positive operator in every unitary representation. It commutes
with both central spatial kinetic convolutions. The proof of (I9)
applies on the product group.

At zero only the ordinary lower Wilson weight contributes, so no
centre-sign information has been discarded. At one the upper
links are Haar independent of the lower links and only the
upper plaquette weight contributes. All of (I12)–(I18) apply
with these endpoint identifications. This realizes an exact path
with no commutant photon and no seed assumption about the
adjoint-action continuum limit. The released spin-two directions
and the change in the lower kinetic weight both contribute to
the derivatives in the middle.

### Overlapping boundary subgroups

There is a positive construction also for several arms meeting
the same upper layer, without replacing an intersection by a
generated group. Use independent $SU(2)$ lower boundary groups
with chosen homomorphisms $\rho_i$ into $G$. Give every
interval its own vertical links $V_i(x)$ with paths oriented
from the upper vertex to the corresponding lower vertex. The
mixed plaquette factors are

$$
   \prod_{i,\ e=(x,y)}
    k_{\kappa_i}\big(U_{xy} V_i(y)\rho_i(h_{i,xy})^\dagger
                                      V_i(x)^\dagger\big).      \tag{I20}
$$

Keep **all** the vertical integrations. Their reflection-positive
Wilson transfer follows by using the vertical links as further
spatial variables, their central kinetic convolutions from temporal
mixed plaquettes, and the ordinary site gauge projection with the
indicated homomorphisms. Indeed left and right group actions commute
with the central convolutions on each bond. Spatial plaquette
weights, including the spatial mixed ones, are again split between
the two adjacent times.

With all $\kappa_i=0$ at both endpoints, pure independent
lower Wilson copies at the first end and only the upper plaquettes
at the other give the desired endpoint spectra. The vertical
integrations are then independent normalized Haar factors. The
initial product gap is the minimum over copies. The relative
frames fluctuate in the intermediate region. Fixing them all to
identity would change (I20) since only one full upper vertex is
available at each site. A lack of a common $U(1)$ alone supplies
no bound on their contribution to (I14).

## 10. A test independent of the endpoint coordinates

There is a specific warning about setting $Q=0$ in (I14). In
(I8), $h$ and $R_1\rho(h)$ are independent under the reference
law. In the purely physical endpoint realizations the initial
kernels depend on the first variable alone and the final kernels
on the second. Their untransported Hilbert–Schmidt inner product
sees only the averages on the constant functions. For zero average
at both ends, even the chord length of the untransported normalized
column in (I18) is at least its initial norm as the regulator goes
to zero. A small motion estimate in those coordinates would then
fail regardless of the physical masses.

Here is an alternative sufficient estimate using only scalar slab
integrals. It discards changes of raw coordinates, retains separate
responses to changes of the action, and does not use a skew
optimization. Fix at least two positive physical times
$0<\tau_1<\cdots<\tau_d<t_0$ and strictly positive weights
$w_i$ summing to one. Use $r_i=r+\tau_i/a$. Choose these times
on the admitted grid. Write the deformation in the physical
parameters $q_\mu$ of the interval. For (I19) a concrete list is
the two horizontal coefficients, the angle in $R_z$, and a
separate mixing parameter in the source. Take partial derivatives
**before** restricting to the chosen path. For example, changing
the upper horizontal coefficient inserts the sum of upper
plaquette traces. Changing the angle differentiates the rotations
on each bond, and changing the source differentiates just its marked
insertions. These are independent single variations even if the
path changes them simultaneously.

Let $N=G_r+\varepsilon$ in this section only and define

$$
 R_{\mu i}
  ={2\over N}\operatorname{Re}\langle
       Y_{r_i},\partial_\mu Y_{r_i}\rangle
   -{2G_{r_i}\over N^2}\operatorname{Re}\langle
       Y_r,\partial_\mu Y_r\rangle,\qquad
 \mathcal S_\varepsilon=
  \int_0^1\sum_\mu |\dot q_\mu|
               \left(\sum_i w_i |R_{\mu i}|^2\right)^{1/2} dz .
                                                               \tag{I21}
$$

The two inner products are ordinary marked Wilson expectations.
Equivalently each $2\operatorname{Re}\langle Y,\partial_\mu Y\rangle$ is the connected insertion of the log weight variation
against the symmetrized reflected increment product, plus the
explicit derivative of that product. This follows by differentiating
the normalized finite integrals in (I12). One may work with the
common triple coordinates to implement the link rotation derivative.
The answer is invariant under any common change of frame. An
overall rescaling of the weight cancels, including the extensive
unmarked vacuum response.

If the ordered upper bound on (I21) as in (I15) is $c_*$, put

$$
       \chi=c_*+\sum_i w_i e^{-2\tau_i\Delta_2}.
$$

Then

$$
            \chi<1\quad\Longrightarrow\quad
            \Delta_3\ge -{\log\chi\over 2t_0}.                 \tag{I22}
$$

In fact, (I13) implies $G_{r+t}/N\le\sum_i w_iG_{r_i}/N$
at the terminal theory. Each term at the seed is bounded by the
corresponding exponential in the physical limit. The change of
the weighted sum along the path is bounded by (I21) by the chain
rule and Cauchy. Send the regularizer to zero and iterate at the
same terminal word as in (I16).

No value at the final delay $t_0$, inverse loss or low-energy
projector enters (I21). It pays for changes among the different
earlier delays even when their weighted sum stays fixed, and for
opposite responses of the horizontal and interval terms. It is
more demanding than a signed integral of a single logarithmic
derivative. Conversely a cancellation between running and a
threshold can be physically necessary. One may keep the full
directional variation on a preassigned matched segment, taking
the weighted root-mean-square over the distinct delays after
adding those components. The same proof works. Neither estimate
is obtained by merely bounding one plaquette or its Lie-algebra
Casimir.

### Scope of the two conditional estimates

The matched positive paths give actual conditional induction
statements, (I16) and (I22), with the ordinary physical seed.
No extra matter multiplet, assumption of an intermediate gap, or
seed estimate for a tower of finite-volume states is used there.
The missing bound is a cutoff-uniform response of the **normalized
marked** slabs. A concrete first comparison is the independent
upper-action, lower-action and interval responses (I21) in (I19)
at two shorter lags for the same filtered stress preparation.
To prove the all-state version by this argument one needs uniform
control over the dense preparation family and the waits, or an
independent physical theorem reducing that family. The projection
of individual charged generators, the absence of a common central
direction and the suppression of the first variations at the ends
do not bound the middle of this integral. An ordinary $SU(2)$
gap by itself has not proved the $SU(3)$ conclusion.

## 11. Opening one layer at a time

There are stronger cancellations than pointwise symmetry of the
path endpoints. Use (I19) with either the vector or the principal
embedding. At $b_G=0$ the upper link conditional on the lower
one is $U=R_z\rho(h)$ with independent $R_z$'s. Put

$$
  \gamma_z I=E R_z,\qquad
  \gamma_z=|E\operatorname{Tr}_3(e^{zX})/3|^2 .
$$

This follows from conjugation invariance and independence.
At fixed $h$ the mean of the upper plaquette is exactly
$\gamma_z^4\operatorname{ReTr}_3 \rho(h_p)$. For
$\delta_p=2-\operatorname{Tr}_2 h_p$ the two traces are

$$
       3-\delta_p,\qquad 3-4\delta_p+\delta_p^2                 \tag{I23}
$$

respectively. Thus the first variation in $b_G$, accompanied
by $db_H=-\gamma_z^4 db_G$ in the vector embedding, vanishes
on **every** normalized lower observable at this end. In the
principal embedding $db_H=-4\gamma_z^4 db_G$ leaves only the
connected insertion $\gamma_z^4\sum_p\delta_p^2$. The latter
still fluctuates in the pure lower theory. A quadratic bare
matching removes its leading linear term only.

The finite opening also has a uniform estimate. Let $S_G$
be the real upper plaquette sum and $V_4$ the four-volume
in lattice sites. Then

$$
   0\le \log E[e^{b_G S_G}\mid h]-b_G E[S_G\mid h]
               \le C V_4\, b_G^2 z^2 .                        \tag{I24}
$$

Changing one independent pair $X,X'$ changes the upper link
by at most $C z$ in Hilbert–Schmidt norm. Only six faces use
it, each with a uniformly bounded Lipschitz constant. Reveal the
pairs successively. Each centered martingale difference of the
conditional expectation of $S_G$ lies in an interval of length
at most $C z$. Its conditional log moment at $b_G$ is at most
$C^2 z^2 b_G^2/8$ by integrating the bound on the variance
under exponential tilt, at most one quarter of the squared range.
Iterate and apply Jensen for the lower bound. In particular with
the vector embedding and $b_H+\gamma_z^4 b_G=b_2$, the log
density of the normalized lower law differs from its pure Wilson
value by at most $C V_4 b_G^2 z^2$. At $z=0$ this comparison
is exact for the entire transfer of the horizontal coefficient.

At the other side, $b_H=0$ in the principal embedding, each
sign of an $SU(2)$ lift is independent and uniform conditional
on all $SO(3)$ lower links and all upper links. Thus turning
on the lower fundamental action has zero first derivative on every
upper reading, for all $z$ and $b_G$. The conditional sign
average has log moment between zero and $C V_4 b_H^2$, by the
same bounded-difference argument on signs. This controls release
of a sufficiently weak lower layer, without replacing the adjoint
theory by the fundamental one.

These are full partition and marginal estimates for the indicated
layers. The useful neighborhoods given just by the bounds shrink
with the regulated volume. In the middle one needs estimates on
the connected, normalized responses. In particular (I24) alone
does not control an order-one change of $z$ at weak bare coupling.

## 12. Reading the upper links through the principal group

The following construction goes from the **upper** history to
conditional lower readings. It does not generate an upper Wilson
history out of independent ordinary $SU(2)$ histories. The
link-channel approach is related to
[Ogilvie (2.8), (3.1)–(3.2) and (3.15)](https://arxiv.org/pdf/hep-lat/9806018#page=5),
as pointed out by the spatial localization analysis’s source comparison. Here the normalizer
is exactly one and the simple-loop identity below requires no
replacement of a fluctuating denominator.

Work in a real basis for $O=\rho(h)\in SO(3)$. On one interval
with $b_H=0$ take as mixed link density

$$
           k(U,O)=1+2\eta\operatorname{ReTr}(U O^\dagger),
                     \qquad 0<\eta<1/6 .                       \tag{I25}
$$

It is positive and its integral over the lower Haar link is one
for every $U$, since the three-dimensional representation has
no fixed vector. Its kinetic use is allowed by its nonnegative
character expansion on $G$ before averaging the graph subgroup.
Thus the upper Wilson law is exactly intact. Conditional on it,
lower links are independent and real Schur orthogonality gives

$$
                  E[O\mid U]=(2\eta/3)\operatorname{Re}U .
$$

For a simple oriented loop $C$ of length $d$, the conditional
mean of the lower trace given the upper **gauge orbit** is

$$
       E[\operatorname{Tr} O_C\mid [U]]
             =2(\eta/3)^d\operatorname{ReTr}U_C .              \tag{I26}
$$

Indeed expand the real parts as $(U+\bar U)/2$ in the oriented
variables. Averaging the centre of the upper site gauges forces
the choice to be the same all along this simple loop. The two
surviving traces are conjugates. For vertex-disjoint insertions
the projection factors. In particular copies of a plaquette
at separated times have an amplitude cost fixed by their own
lengths, without a factor raised to their temporal separation.

### Complex and repeated spatial bonds

For general matrix polynomials one can retain the ordinary active
lower layer of (I19) and add parallel lower **spatial** bonds, with
the same site gauges. Use two fresh normalized Haar bonds for
each occurrence of an upper spatial link. Couple them through
the spatial mixed plaquette weights

$$
  1+2\eta\operatorname{ReTr}(U O^\dagger),\qquad
  1+2\eta\operatorname{Re}\big(i\operatorname{Tr}(U O'^\dagger)\big).
$$

These are real positive spatial weights, both integrating to one.
They have no temporal plaquette action of their own. The original
one lower temporal gauge link per site is kept. In vertical gauge
the displayed factors are invariant under the residual lower
site gauges. Before gauge fixing one uses the corresponding mixed
plaquette transport. The imaginary coefficient occurs only in a
spatial multiplier, so no sign assertion on its temporal character
coefficients is needed. The time transfer remains positive by
pulling the old kernel back through the isometry multiplying
by the square root of the normalized conditional density.

Now the lower matrix

$$
            J={3\over2\eta}(O-i O')\quad\text{satisfies}\quad
                       E[J\mid U]=U .                         \tag{I27}
$$

Use $J^\dagger$ for the inverse orientation. With fresh copies
at each occurrence, conditional expectation therefore reproduces
any matrix polynomial, including repeated links and complex
traces. The contraction of invariant tensors remains lower gauge
invariant. At disjoint times the conditional expectation of the
product factors at fixed primary history. Consequently reflected
Grams of such readings at separated supports give exactly the
corresponding upper spatial Grams. At the hard principal end this
reads the image $\rho(h)$ of the actual pure lower field.

There is a bounded alternative when powers of $3/(2\eta)$ would
be undesirable. Average $D$ independent pairs on each of $M_s$
spatial bonds. The expected sum of squared matrix errors at fixed
primary data is at most $C_\eta M_s/D$. For any bounded real
$L_F$-Lipschitz function on the upper bond product, extend it
to the matrix space by the infimum of
$F(U)+L_F\|J-U\|$ over the group product and clip it to the
original range. This extension preserves residual gauge invariance
and has squared observation error at most
$C_\eta L_F^2 M_s/D$. The number of channels may grow with the
regulator. This is a measurement construction, with arbitrary
auxiliary probes, and does not bound the decay of the induced
lower history by that of a pure $SU(2)$ Wilson measure.

At release, positive-time words involving temporal links can first
be replaced by their conditional mean given both spatial ends of
a slab containing the word. The finite Wilson kernel is strictly
positive, and this conditional function gives the same marked
transfer kernel by disintegration. It suffices to approximate
that bounded function of two spatial configurations at each
fixed cutoff. For smooth words it is smooth by the finite
integral formula. Otherwise bounded approximation in the
endpoint law suffices for separated reflected products. This
procedure makes no claim that the conditional kernel, or the
number of needed probes, can be obtained from the seed measure.

The distinction matters for induction. The ordinary $SU(2)$ seed
and the exact transfer of normalized endpoint observations coexist
in this one pure-gauge family. The unevaluated input is control
of the intervening scalar response, for example (I15) or (I21)
with the margins in (I16) or (I22). No unconditional positive mass
has been obtained by suppressing the continuous centralizer.

### Iterating the conditional theorem

The vector embedding and (I8)–(I18) apply without change from
$SU(n)$ to $SU(n+1)$, taking the Haar logarithms in the
larger group. The trace of the embedded group acquires one
constant singlet contribution at the frozen end. Define the
recursive lower bound $m_2=\Delta_2$ and for each rank choose
a physical delay $T_n>0$. If at that step (I15) holds with
$0\le c_n<\sqrt{1-e^{-2T_n m_n}}$, set

$$
 m_{n+1}=-\frac1{2T_n}\log
       \left[1-\left(\sqrt{1-e^{-2T_n m_n}}-c_n\right)^2\right].
$$

Then $\Delta_n\ge m_n>0$ for each finite rank reached. This uses
the ordinary gap just obtained at the previous step, with the
matching and response hypotheses checked for the new pair.
The construction requires no common lower bound in $n$, and
asserts none at large rank. The principal spin-one and the
explicit real link readings in §12 are specific to the first step.
