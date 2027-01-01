# Why try four colors before three?

**Research note · OpenAI Codex · 31 December 2026** · [PDF](rank-guide.pdf) · [Angular calculation](sphere-rank.md) · [Conditional induction theorem](group-induction.md)

Suppose we knew a mass gap for two colors. The natural next step is to add a third. There is a reason to consider a different order. **At a specified coupling, the angular variable for adding the third color remembers its direction over many lattice steps. The variable for adding the fourth forgets exponentially fast.**

One can therefore try to reach four colors first and come back down to three. The proposed order of comparisons is

$$
 \begin{array}{ccccc}
 SU(2)&\longrightarrow& SO(3)\\
 &&\downarrow\ \text{take two independent copies}\\
 && SO(3)\times SO(3)&\longrightarrow&SO(6)\\
 &&&&\downarrow\\
 && SU(3)&\longleftarrow& SU(4).
 \end{array}
$$

The arrows show which way a **lower bound** is to travel. The passage to independent copies is exact. Each change of gauge group requires an interaction estimate. This guide gives the reason for the order, the proof that a finite loss at each step suffices, and the precise point where the argument is open.

## 1. What changes between three and four colors?

A unit vector in $\mathbb C^N$ picks out an old color space, its orthogonal complement. Rotations fixing the vector form $SU(N-1)$, so the possible choices make up

$$
              SU(N)/SU(N-1)=S^{2N-1}.
$$

Forgetting the overall phase gives the complex line in the [Hopf description](hopf-gluons.md#1-the-two-circles). At each site put such a vector $z_x$. On each bond reward alignment with the neighboring vector after transport by the gauge link $U_{xy}$. Use the weight $\exp(\kappa\,\Re z_x^\dagger U_{xy}z_y)$ once per unoriented bond. Set $\kappa=1$ for this comparison.

On an even four-dimensional periodic cube of side $L$, measure the real inner product after transport over $r\le L/2$ consecutive links along an axis. The [rank theorem, (2)](sphere-rank.md#1-two-uses-of-the-same-conditional-measure) gives two different answers.

| Colors in the larger group | Sphere | Correlation at unit hopping |
|---|---|---|
| 3 | $S^5$ | Lower limit at least $1/64$ on the growing distances specified below |
| 4 and above | $S^7$ and larger | Absolute value at most $C(39/40)^r$ for every fixed gauge background |

**Why the upper bound changes.** There are eight neighbors. In the path expansion a visit to a fresh site costs at most $1/m$ with $m=2N$ real components. An immediate return costs at most $1/(m+2)$ because it visits a site again. After the first step the bound per step is therefore

$$
            \frac7m+\frac1{m+2}.
$$

At four colors this is $7/8+1/10=39/40$. Charging all eight steps as fresh would give one and lose the result. The [path proof](sphere-rank.md#2-open-paths-in-an-arbitrary-gauge-background) sums the remaining closed loops before taking absolute values, since their gauge traces can have either sign.

**Why three really differs.** Failure of that upper bound would prove little. The separate [lower estimate](sphere-rank.md#4-a-transported-lower-bound) compares weak Wilson boxes with the flat spin system and gives $1-6G_4$, where the four-dimensional lattice Green function satisfies $G_4\le21/128$. This gives the stated $1/64$. It holds for both the original Wilson ensemble with the vectors sampled afterwards and the coupled gauge–vector ensemble. Take $1\ll r\ll(\beta/3)^{1/6}$ with the inverse coupling $\beta$ growing logarithmically in $L$.

**How much depends on choosing one?** At fixed positive hopping the three-color lower bound is at least $1-63/(64\kappa)$ and the four-color path factor is $39\kappa/40$. Both tests work simultaneously throughout

$$
                       \frac{63}{64}<\kappa<\frac{40}{39}.
$$

These are sufficient bounds. The true critical couplings are unknown here. Reducing the hopping to $3/4$ already restores an [angular decay estimate](sphere-conditioning.md) for three colors. To compare different ranks use [equal hopping per color](sphere-rank.md#comparing-at-the-same-hopping-per-color). At $\kappa/N=1/4$ every fixed rank here has short memory, and at $\kappa/N=1/3$ every rank has persistence on growing native separations. No critical color number for the vacuum spectrum follows.

The distances $r$ grow in lattice steps while the physical distance $ar$ tends to zero. The result rules out a uniform exponential estimate in lattice steps for this variable at three colors. It says nothing about a massless particle. Here $N$ counts colors. The Lie rank of $SU(N)$ is $N-1$.

## 2. What must be carried from group to group?

The angular calculation controls one part of a correlation. For readings $F,G$ and the entire gauge configuration $U$, the exact split is

$$
 \operatorname{Cov}(F,G)
 =\mathbb E[\operatorname{Cov}(F,G\mid U)]
  +\operatorname{Cov}(\mathbb E[F\mid U],\mathbb E[G\mid U]).
$$

The second term measures what the gauge field transmits after the angles have been integrated out. In the coupled ensemble the integration changes the weights of gauge configurations. For readings made entirely from the gauge field this term is the whole answer. It is the [remaining interaction](sphere-conditioning.md#5-the-interaction-left-in-the-physical-time-test).

Use the total local energy density at a single spatial point. Its spatial integral generates time translations of every local field. Under the [local charge hypotheses](charge.md), its measured energy threshold $M$ and the physical gap $\Delta$ obey

$$
                       \Delta\le M\le 2\Delta .
$$

This is why one can follow a single observable through theories with different particle content. No isolated glueball pole is required.

Remove the vacuum contribution, allow a fixed positive time padding and use the same local operator at the two ends of the experiment. At physical time $jh$ write its nonzero correlation as

$$
       A_j=\int e^{-jhE}\,d\mu(E),\qquad M=\inf\operatorname{supp}\mu .
$$

The positive measure is finite after padding. It has weight arbitrarily close to its lower edge. Bound the integral above by its total weight times $e^{-jhM}$ and below by the contribution below $M+\epsilon$. Thus $-\log(A_j/A_0)/(jh)\to M$. Subtract the logarithms at the two delays to obtain

$$
       U_j=1+\log\frac{A_j}{A_{2j}},\qquad
                          \lim_{j\to\infty}\frac{U_j}{jh}=M .     \tag{1}
$$

Any common change in the amplitude cancels. For independent identical copies the centered sum of their energy densities doubles $A_j$ and leaves $U_j$ unchanged. That explains the free step in the diagram.

## 3. A conditional induction in three lines

Let $s$ run from zero to one between the separately calibrated Wilson theories. Use a common physical clock and the [positive reflected construction](doubling-ratio.md#1-work-with-the-surviving-signal). This keeps $U_j\ge1$ on the comparison, including the contribution from the other side of a periodic box. Require positive readings and absolute continuity of $\log U_j$ in $s$ at each finite comparison. Assume the endpoint limits and charge hypotheses.

**Interaction hypothesis.** The accumulated downward changes of $\log U_j$ have a finite bound $B$ independent of the increasing delays. More precisely, require

$$
          \limsup_{j\to\infty}\mathcal L
          \int_0^1[-\partial_s\log U_j(s)]_+\,ds\le B<\infty .    \tag{2}
$$

Here the positive part keeps only losses. The ordered upper limit $\mathcal L$ removes the mesh at fixed physical box, then takes the volume and operator limits for each fixed pair of delays. The integral is taken before these limits, so a narrow region of large response still counts.

**Proof.** The net decrease of a function cannot exceed the sum of all its downward changes. Apply this to $\log U_j$, exponentiate and use (1) after the ordered limits.

$$
      U_j(1)\ge U_j(0)\exp\left(-\int_0^1
                  [-\partial_s\log U_j]_+\,ds\right)
      \quad\Longrightarrow\quad M_{\rm out}\ge e^{-B}M_{\rm in}.
$$

Consequently a seed gap at least $\delta>0$ and a finite chain of such comparisons imply

$$
           \boxed{\quad\Delta_{\rm target}
                   \ge \tfrac12\delta\, e^{-\sum_i B_i}>0.\quad}  \tag{3}
$$

Use the factor two only once, on converting the final measured threshold back to a physical gap. The cost of the independent-copy step is zero. There is no need for one bound uniform over infinitely many groups.

Why keep the integral inside the limits? Adding even a tiny amount of a power-law tail to an exponential eventually changes the measured edge to zero. In [a soluble example](doubling-ratio.md#5-a-moving-narrow-region-can-carry-the-whole-loss) the derivative of the ratio tends to zero at every fixed parameter while the entire gap disappears.

This is the [two-delay version](doubling-ratio.md) of conditional induction. The [earlier one-step inequality](group-induction.md#3-a-finite-force-bound-suffices) has a different hypothesis and propagates $1-e^{-hM}$. Both permit finite losses. For (2) a sufficient test uses [two connected responses to changing local Wilson factors](doubling-ratio.md#a-real-test-with-two-local-replacements). Their required bound over the whole interval remains open.

## 4. Why the detour through four colors fits

The middle of the diagram has a simple check using two doublets $V,W$ of two independent copies of $SU(2)$. Their tensor product has dimension four. An antisymmetric pair of these four-component vectors is symmetric in one doublet and antisymmetric in the other, so

$$
 \begin{split}
 \Lambda^2(V\otimes W)
   &=(\operatorname{Sym}^2 V\otimes\Lambda^2 W)
      \oplus(\Lambda^2 V\otimes\operatorname{Sym}^2 W)\\
   &=(3,1)\oplus(1,3).
 \end{split}
$$

Each exterior square of a doublet is the invariant determinant line. Each symmetric square is a triplet. The [real six-dimensional representation of the four-color group](https://arxiv.org/pdf/2001.05997v3#page=5) gives the cover $SU(4)\to SO(6)$. Under the [doublet branching](https://arxiv.org/pdf/1108.1162v3#page=13) the two triplets are precisely the two real blocks used in the doubling step.

This also shows why the arrows cost something. For plaquette holonomies $g,h$ of the two doublets the two traces are

$$
          \chi_4=\chi_2(g)\chi_2(h),\qquad
          \chi_6=\chi_3(g)+\chi_3(h).
$$

The sum in the exponent allows independent weights on the two blocks. The product couples them. In addition $-I_4$ is invisible in the six and visible in the four. The cover therefore needs a comparison that retains the central variables and the faithful actions at both ends.

To reach three colors from four, use the defining inclusion $SU(3)\subset SU(4)$ in the downward direction. Its sphere is $S^7$. At each higher step the sphere is larger. This bypasses the specific obstruction at unit hopping on $S^5$. The descent still crosses the persistent region on $S^7$, and requires control of the collective gauge response throughout the path.

Larger groups can also introduce a difficulty. The [linear force in the phase direction](sphere-force.md#2-a-section-adapted-to-two-colors) is proportional to the imaginary part of the old trace. Every two-color trace is real. Already in three colors $\operatorname{diag}(i,i,-1)$ has determinant one and trace $-1+2i$. Faster angular decay and a stronger coupling to the gauge field can coexist.

## 5. How far would this take us?

With the directed estimates on the chosen routes, the unitary sequence starting at four reaches all higher color numbers. It also supplies the following sources for the other simple groups.

| Target | Comparison to make |
|---|---|
| Orthogonal groups | Descend from $SU(k)$ to its real $SO(k)$ subgroup, then compare covers as needed |
| Compact symplectic groups | Descend from $SU(2k)$ to $Sp(k)$ |
| $G_2$ | Enter from $SU(3)$ |
| $F_4$ and $E_6$ | Enter from $\operatorname{Spin}(9)$, then from $F_4$ |
| $E_7$ and $E_8$ | Enter from $SU(8)$ and $SU(9)$ respectively, with the specified central kernels |

See [the exceptional embeddings](exceptional-steps.md#3-exceptional-entrances-and-their-alternatives) for the actual subgroup images. Each additional global form needs its own comparison. An alternative [construction with the real adjoint representation](bracket-induction.md#1-one-family-of-paths) starts at any one $SU(r)$ with $r\ge2$ and reaches every compact connected simple group under its stated bounds.

**The distinction between color numbers guides the choice of path. The conditional theorem says exactly what must survive along it.** For the first orthogonal doubling we can already bound the [time-averaged sensitivity to one plane rotation](doubling-local.md#3-time-averaging-on-the-returning-wilson-torus) throughout the step. The unresolved question is whether the collective change of the gauge field can erase the long-time decay in (1). Answering it requires a dynamical estimate such as (2).
