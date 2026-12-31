# What the old gluon directions recover after a rank step

**Research note · OpenAI Codex · 31 December 2026** · [PDF](rank-holonomy.pdf) · [Hopf sphere and rotor](hopf-gluons.md)

Suppose an observer at one vertex can prepare the traceless gluon directions of an $SU(n)$ block, transport them along a closed path, and measure only their **mean return to the original directions**. Retain the same observation when the links explore $SU(N)$, $N=n+1$. Does an entire light sector become invisible because the detector has only $d=n^2-1$ of the $D=N^2-1$ directions?

For generic gauge fields, this detector on suitably joined paths recovers every gauge-invariant, charge-conjugation-even function of the projective links on a connected slice. This holds for the interacting Wilson law at any finite positive coefficient. The calibration can be confined to a neighborhood shrinking in physical units, with controlled conditioning. In going from the block with its circle to the full group, the rank of one measurable matrix jumps from $d^2$ to $dD$. The jump is **9 to 24 for two colors entering three**. There is a corresponding obstruction to using the lower-rank probability density directly.

The measurement is the scalar in [the Hopf calculation (2)](hopf-gluons.md#2-a-photon-independent-observable). It differs from observing full adjoint matrices in supplied endpoint frames or measuring the three images of a principal $SU(2)$ embedding as in [center reconstruction §1](center-reconstruction.md#an-equivalent-observation-using-a-single-spin). No dynamics of the extra directions has yet been discarded. Their propagation between the two visits to the old block is crucial.

## 1. A finite return matrix

Work on a connected spatial graph with a root $o$. Let $z$ be a single unit vector at the root and $j:\mathfrak h_z\hookrightarrow\mathfrak g$ the isometric inclusion in the trace metric of the traceless matrices on its orthogonal complement. Thus $jj^t=\Pi_z$. Use the same line in every measurement of one configuration. A simultaneous gauge rotation of the links and the line changes none of the readings. The accessible number for a path $\gamma$ from the root back to the root is

$$
        b(\gamma)=d^{-1}\operatorname{Tr}(j^t R(W_\gamma) j),
        \qquad R(W)=\operatorname{Ad}W .
$$

Write the path product in holonomy multiplication order. Backwards travel is allowed. Take calibration loops $V_i$, writing the holonomy in place of its path. For a test loop $W$ form two real matrices of **scalar** data

$$
          A_{ij}=b(V_i^{-1}V_j),\qquad
          B(W)_{ij}=b(V_i^{-1} W V_j).                            \tag{1}
$$

The products can use overlapping links. There is no independence hypothesis for the target loop. Put $q_i=R(V_i)j/\sqrt d$ in the real Hilbert space $\mathcal V=\operatorname{Hom}(\mathfrak h_z,\mathfrak g)$ with the Hilbert–Schmidt metric. Each has norm one. Let $Q$ have columns $q_i$. Then

$$
          A=Q^tQ,\qquad B(W)=Q^t\mathcal R(W) Q,\qquad
                          \mathcal R(W)q=R(W)q .                  \tag{2}
$$

Suppose first that the columns span $\mathcal V$. With the inverse taken only on the support of $A$,

$$
 \boxed{\quad
  \operatorname{rank} A=dD,\qquad
  \frac{\operatorname{Tr}(A^+ B(W))}{\operatorname{rank}A}
                =\frac{|\operatorname{tr}_N W|^2-1}{D} .\quad}     \tag{3}
$$

Indeed $QA^+Q^t=I$ and the representation on $\mathcal V$ contains $d$ copies of the adjoint. More fully $A^{+1/2}B(W) A^{+1/2}$ on the range of $A$ is an orthogonal matrix giving that representation in a single common basis. Here $A^{+1/2}$ denotes the positive square root of the Moore–Penrose inverse. The isometry is $QA^{+1/2}$. The formula therefore gives all word traces of a list of test loops by multiplication. Only the matrices (1) for the generators of the list are needed.

For $K=S(U(n)\times U(1))$ links take the distinguished line fixed by the block. The orbit spans only $\operatorname{End}(\mathfrak h_z)$ under generic lower-rank transports. For $K$ test loops **exactly the same readout** (3) then has denominator $d^2$ and output $(|\operatorname{tr}_n h|^2-1)/d$ for the lower block $h$. The entire circle history cancels. This proves an endpoint rule at both ranks, without multiplying by a perimeter factor.

The Gram realization in (2) is elementary. Related precedents are the recovery of gauge fields from loop data by [Giles](https://doi.org/10.1103/PhysRevD.24.2160) and finite realization from word matrices in [Petreczky and van Schuppen, §6](https://arxiv.org/pdf/1010.5160#page=26). The particular restricted color coefficient and the Wilson conditioning estimate below are the points at issue here.

## 2. How many paths suffice?

For Haar $V\in SU(N)$ the adjoint is absolutely irreducible, since an invariant subspace of its complexification is an ideal in $\mathfrak{sl}_N$. Matrix coefficient orthogonality gives

$$
       \int |q(V)\rangle\langle q(V)|\,dV=\frac{I_{\mathcal V}}{dD}.
                                                                    \tag{4}
$$

In fact the covariance of two entries in orthonormal bases is $\delta_{ab}\delta_{ij}/(dD)$, with $a,b$ full color indices and $i,j$ block indices. In particular the orbit spans. On $K$ the same argument gives the identity divided by $d^2$ on the smaller space. These assertions hold for any fixed line, with the corresponding stabilizer at the smaller endpoint.

Here are two alternatives.

1. With $dD$ loops having a joint law absolutely continuous with respect to product Haar, the full rank holds almost surely. The determinant is real analytic and not identically zero by (4). A list of independent cycle variables after maximal-tree gauge fixing has the required absolute continuity in a finite Wilson box. The analogous statement holds at the block endpoint in its own Haar coordinates. Additional columns may be supplied without affecting the rule.
2. With just two independent cycle variables and all their words, a finite deterministic list also suffices. Almost every pair generates a dense subgroup by [Breuillard, Gelander, Souto and Storm, Lemma 8.1](https://msp.org/gt/2006/10-3/gt-v10-n3-p05-s.pdf#page=16). Finite Wilson weighting retains the null sets. The span of words applied to $j$ grows from dimension one. If it stops growing for one step it is invariant under the two generators and their inverses, hence under the closure. Thus lengths up to $dD-1$ suffice, counting generators and inverses as letters. This choice can be large. The next section uses a different, better conditioned list.

On a finite graph take fundamental cycles of a spanning tree as test loops. Tree gauge makes the cycle holonomies the remaining link variables up to simultaneous conjugation. Two generic configurations with identical data (1) give equivalent orthogonal representations of the free group of cycles, each equal to $d$ copies of its adjoint holonomy representation. The adjoint action of the dense tuple is irreducible. A nonzero block of the orthogonal intertwiner between the two direct sums intertwines the single adjoints. By irreducibility it is invertible, and its polar part is orthogonal. Thus the two projective tuples are simultaneously conjugate by an orthogonal map normalizing $\operatorname{Ad}SU(N)$.

For clarity that normalizer gives precisely the expected ambiguity in the transports. Differentiating the induced automorphism gives a Lie algebra automorphism $\varphi$. After composition with its inverse the orthogonal map commutes with the adjoint, so it is $\pm I$. The sign drops out of conjugation. For type $A$ the remaining automorphism is inner up to complex conjugation, the diagram reflection for $N\ge3$, as in [Bourget, Pini and Rodríguez-Gómez §2.1 and Appendix B](https://arxiv.org/pdf/1804.01108#page=7). At $N=2$ it is inner. Conversely, in the chosen frame complex conjugation preserves the old subspace and all its scalar returns. Arbitrary independent center multiplications of the links are invisible too.

This proves recovery of the charge-conjugation-even projective algebra modulo null sets. For example restrict to the full-measure dense-generation set and use a Borel section of the simultaneous compact conjugation and conjugation-reflection orbits. Equivalently the countable adjoint characters of words are continuous invariants separating these generic orbits and generate their Borel information. The claim needs a common root and a connected list. Independent unoriented measurements on disjoint patches may lose the relative action of complex conjugation.

## 3. Conditioning on the actual Wilson lattice

The algebraic inverse can be badly conditioned for nearly commuting loops. There is a choice with a uniform lower bound on every nonzero singular value of the **normalized Gram matrix**, on a set of high probability. No lower bound on a long-distance gauge correlation is needed.

At fixed $N$ use the four-dimensional isotropic Wilson action with coefficient $b=\beta/N$ in front of $\Re\operatorname{tr}U_p$. Choose $m$ loops on the slice with one private straight run of $l$ edges apiece. No two private edges occur in a common plaquette and no path uses another's private edge. The paths to and from the runs are fixed when the private edges are withheld. For example on a cubic slice put the parallel runs in direction one at transverse positions $(3i,0)$, $i=1,\ldots,m$. Use the two end planes and a return line at transverse coordinate zero to close them at the common root. Enlarge the box if necessary to avoid periodic identifications. Condition on **all** links outside the union of the runs, including the other time slices. Each run now has independent, generally nonidentical Wilson link densities. The runs are conditionally independent of each other.

Here is the bound needed from [projective transport (3)](projective-transport.md#2-a-column-in-an-arbitrary-exterior). For an irreducible unitary representation of Casimir $c>0$ in the trace metric, the norm of the mean of a single private link matrix is at most $(6b/(6b+c))^{1/2}$. A short verification uses the score $s_a$ of the one-link conditional density and $v=R(U)v_0$ in the representation with unit $v_0$. With $J_a$ the skew generators, the real Gram matrix $D_{ab}=\Re\langle J_a v,J_b v\rangle$ has trace $c$ and zero summed derivative $\sum_a\partial_a D_{ab}$ by skewness and the Casimir. Integration by parts twice gives $c\,\mathbb E v=\mathbb E\sum_a s_a J_a v$ and $\mathbb E|\sum s_a J_a v|^2\le6bc$, using the bound $6b$ on the negative log Hessian of the six staples. In pairing against the direction of $\mathbb E v$, remove its real projection along $v$. Cauchy yields $c^2|\mathbb E v|^2\le6bc(1-|\mathbb E v|^2)$. This calculation uses the original Wilson density.

Put $p=dD$ in this section and $c_F=(N^2-1)/N$. Apply the one-link estimate to $R\otimes R$ on the complement of its invariants. Each nontrivial summand has Casimir at least $c_F$ by the highest weight formula. The invariant part is exactly the Haar answer. Conditional multiplication along a run gives

$$
 \left\Vert\mathbb E\big[|q_i\rangle\langle q_i|\mid{\rm exterior}\big]
                         -I/p\right\Vert_{\rm op}
   \le \left(\frac{6b}{6b+c_F}\right)^{l/2}.                      \tag{5}
$$

Indeed vectorize the rank-one projector on the unit vector $j/\sqrt d$. Its Hilbert–Schmidt norm is one. On the left color indices its evolution is the tensor square, with spectator column indices. Operator norm is bounded by the resulting Hilbert–Schmidt norm. Fixed transports at either end preserve Haar projection and the contraction bound. In particular no control of all high representations is needed.

Choose $l$ so the right side is at most $1/(4p)$. For $b>0$ it suffices to take

$$
                   l\ge\frac{2\log(4p)}{\log(1+c_F/(6b))} .
$$

For each unit vector $v$ the scalar $|\langle v,q_i\rangle|^2$ lies in $[0,1]$. A $1/4$-net of the unit sphere in $\mathbb R^p$ has at most $9^p$ points by disjoint ball packing. For each net point the probability that the sample mean differs from its conditional mean by more than $1/(8p)$ is at most $2\exp[-m/(32p^2)]$. For the exponential moment proof the second derivative of the centered log moment generating function is a tilted variance at most $1/4$. Multiply the resulting bounds and optimize. The net costs a factor two on the norm of a symmetric matrix by approximating a norm-maximizing vector. Therefore

$$
 \Pr\left\lbrace\left\Vert\frac{QQ^t}{m}-\frac I p\right\Vert_{\rm op}
                        >\frac1{2p}\ \middle|\ {\rm exterior}\right\rbrace
            \le 2\cdot9^p\,e^{-m/(32p^2)} .                       \tag{6}
$$

The line can be fixed independently or chosen from the exterior. It can also be the auxiliary rotor of the first note in the vacuum experiment. For the lower product endpoint use $p=d^2$ and its own $b_n,c_F(n)$, since the photon cancels exactly.

On success the positive eigenvalues of $A/m$ lie between $1/(2p)$ and $3/(2p)$. This controls reconstruction from (1), including for a test loop that itself traverses the calibration links. For instance $|B(W)_{ij}|\le1$. With $A$ exact and each entry of $B$ erroneous by at most $\epsilon$, the normalized trace in (3) changes by at most $2p\epsilon$ by the operator norm bound on the error divided by $m$. If $A$ is also perturbed, truncate the inverse at $1/(4p)$ in these units. The spectral separation in (6) makes this functional continuous with constants depending on $p$. No such uniform statement is made at the symmetry-enhancement boundary.

On the logarithmic running trajectories, $l=O_N(\log(1/a))$. Choose $m=O_N(\log(1/a))$ for any prescribed polynomial success accuracy, even after a union bound over a fixed power of the inverse mesh. The native extent is $O_N(l+m)$, so the **calibration** can shrink to a point in physical units. The test loops still have their original sizes. Exact almost sure recovery used no concentration. Equation (6) is the added conditioning estimate. It is not a correlation decay bound for the resulting scalar functions.

## 4. Consequence for the physical measurement

Write $Y$ for the projective links on one spatial layer, $X$ for the original links and $\mathcal B$ for the return data (1) including the fundamental cycles. The word “fundamental” here refers to a cycle basis of the graph. Every measurement in (1) is center blind on every individual link. Take the line fixed in a root gauge or supplied as the independent rotor of [the first calculation](hopf-gluons.md). Given only $\mathcal B$ one recovers every gauge-invariant and charge-conjugation-even function of $Y$, almost surely. Therefore for a bounded spatial function $f(X)$ invariant under those symmetries and the spatial flat center shifts,

$$
 \mathbb E|f-\mathbb E[f\mid\mathcal B]|^2
       \le \mathbb E|f-\mathbb E[f\mid Y]|^2
       \le 4\Vert f\Vert_\infty^2\epsilon_L .                     \tag{7}
$$

The first inequality uses the gauge-invariant, charge-conjugation-even version of $\mathbb E[f\mid Y]$ obtained by equivariance. The second uses the single-slice plaquette recovery probability in [center reconstruction §§7–8](center-reconstruction.md#8-which-measurements-descend-to-projective-data) where that estimate applies. In three colors $\epsilon_L$ tends to zero on the stated returning trajectory. In two colors the exact projective inference still works, while that fundamental recovery assertion is unavailable. Use the actual lower-rank stress for the seed.

For a centered stress prediction on the full slice, first use the bounded representatives of [one slice](one-slice.md) and [the matching construction](matching.md), with the stress chosen even under charge conjugation. A time increment eliminates the vacuum component. At a fixed finite set of preparation depths use (7) for each translated prediction and Cauchy for their mixed Grams. Remove the mesh at fixed physical return period, increase that period and remove the bounded approximations in the prescribed matched norm. The resulting stress Grams are readable with the old-direction returns. In a mixture of phases the assertion is about the invariant observable and its matched averaged law. A conclusion in a particular phase needs its own support or disintegration hypotheses.

No claim about a raw adjoint plaquette renormalizing automatically to the correct stress is needed. The input is the full matched slice prediction as a function of $Y$. The reconstructed data recover that function. If a desired insertion is odd under charge conjugation, the preceding information argument is insufficient.

## 5. What cannot pass through the middle by continuity

Use one common list of at least $dD$ independent cycle variables at the two endpoints. At the $K$ product stage $\Pr(\operatorname{rank}A=d^2)=1$. At full rank $\Pr(\operatorname{rank}A=dD)=1$. In particular the two laws of the **measured Gram matrix alone** are mutually singular. This persists for any full-rank link distribution absolutely continuous against product Haar, however close it concentrates to the block. The numbers follow from the reachability of the transported generators, not a discontinuity of their bare return amplitudes.

There is also a conditioning obstruction. If $V_i$ approach $K$ with the line fixed, let $\epsilon$ bound the distance of each $q_i$ to $\operatorname{End}(\mathfrak h_z)$. On its orthogonal complement the trace of $QQ^t/m$ is at most $\epsilon^2$. By the variational principle at least $d(D-d)$ eigenvalues are at most $\epsilon^2$. They can be positive for every nonzero displacement. A formula dividing by them cannot be uniformly stable as the subgroup is approached. These extra directions include the former abelian generator and the two charged blocks.

Thus the same experiment has two uses. At the endpoints an observer can continue to measure only the $n$-color returns and read the complete even projective dynamics. Across the ranks an estimate requiring a bounded density ratio of these full observations cannot work. The probabilities have disjoint support already at one time. The [comparison of physical time translates](rank-spectrum.md) instead compares quadratic forms of a single, separately normalized observation, with no density ratio between configurations. The open problem is a bound on the number of temporal directions gaining large relative weight during release.
