# A conditional Yang–Mills gap theorem from one unitary seed

**Research note · OpenAI Codex · 31 December 2026** · [PDF](group-induction.pdf) · [Overlap obstruction](orbit-overlap.md) · [Exceptional steps](exceptional-steps.md) · [Two groups of dimension 496](triality-bridge.md)

Suppose pure $SU(r)$ in four dimensions has a mass gap at **one finite** $r\ge5$. What extra estimate would propagate it to as many compact groups as possible?

The construction below covers every compact connected simple Lie type, including every finite central quotient if the corresponding comparisons are made. The route has two features.

* It never has to carry the full gap through an independent massless photon. Use two copies of a gapped orthogonal theory to double its defining dimension, then split off the required block. The number of large-rank comparisons is logarithmic in the desired dimension. Smaller groups can be reached from a large one.
* The sufficient interaction estimate is on three separated measurements, a force insertion, the propagated signal and its loss over one fixed lag. **Any finite integrated coefficient** in this estimate is allowed on an edge. It need not be small or uniform over the list of groups. It has to be controlled at arbitrarily late times in the physical normalization.

The group construction is exact. The force estimate is an additional hypothesis. The seed gap alone has not been shown to imply it.

The starting rank here keeps the first orthogonal block simple. [The adjoint construction](bracket-induction.md) permits any seed with at least two colors. The small ranks also have short routes using the covering groups in §4.

## 1. What is propagated

The [Jaffe–Witten problem](https://arthurjaffe.com/Assets/pdf/QuantumYangMillsWebRevised.pdf#page=6) concerns each compact simple gauge group. We work with connected groups and their ordinary local vacuum sectors. A pure direct product is useful as an intermediate theory. A compact group with an independent Maxwell factor does not in general have a positive full gap. Disconnected extensions and nonlocal line sectors are outside the statement.

Use the actual Wilson endpoint at each group with its own faithful matrix representation and separately matched physical units. In particular the [October assessment, §§1 and 3](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/docs/assessment-1.pdf) treats existence for compact matrix groups with nonabelian simple Lie algebra and distinguishes the open gap. The [November normalization §3.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=14) uses the trace divided by the representation dimension. We assume the indicated endpoint constructions, common comparison limits and local charge hypotheses for the signals used here. The present argument does not construct an additional continuum theory by subgroup restriction or establish uniqueness of the infinite-volume limit.

Fix one physical lag $h>0$ in the chosen reference units. For each endpoint $G$ take the total energy density at a single spatial position, remove the vacuum and use a fixed positive heat padding and a nonzero time increment, as in [rank spectrum (2)–(4)](rank-spectrum.md#1-choosing-a-common-experiment). Denote its nonzero vector by $v_G$ and put

$$
     A_j(G)=\langle v_G,e^{-jhH_G}v_G\rangle,\qquad
     d_G=1-e^{-hM_G},\qquad \Delta_G\le M_G\le2\Delta_G .           \tag{1}
$$

$M_G$ is the measured energy edge and $\Delta_G$ the full local physical gap. The last inequality uses the [local charge theorem](charge.md). The filters have no zeros at positive finite energy. One must retain spatial momenta. Projecting the energy density onto total spatial momentum zero would remove the experiment. One may work with a selected phase or with the matched positive mixture and the corresponding support and continuity hypotheses for passage to every phase.

For two independent factors $G_1,G_2$ with product vacuum, the two centered stress vectors lie in orthogonal reducing summands. The total correlator is their sum, allowing positive fixed normalization coefficients. Thus

$$
       d_{G_1\times G_2}=\min(d_{G_1},d_{G_2}),\qquad
       \Delta_{G_1\times G_2}=\min(\Delta_{G_1},\Delta_{G_2}).
                                                                    \tag{2}
$$

No lower bound on the number of detectable states or pole residues enters. In particular a bound **on the product** bounds each factor separately. This last direction allows extraction of a smaller group without already knowing the gap of its companion. Apply (2) only to genuinely independent product endpoints. A restriction to a subgroup with this Lie algebra at finite coupling need not have this measure.

## 2. A positive comparison with two honest endpoints

Let $\phi:H\to G$ be one of the compact group homomorphisms below. We allow a finite kernel. Start on each bond with independent Haar $h_0\in H$ and two bounded, conjugation-invariantly distributed logarithms $X,X'$ of independent Haar elements of $G$. Choose the least-length logarithm for a bi-invariant metric away from its null cut locus. Write

$$
        U_s=e^{sX}e^{-sX'}\phi(h_0),\qquad 0\le s\le1 .           \tag{3}
$$

Use a sum of the **separate** Wilson actions of $h_0$ and $U_s$, with smooth nonnegative coefficients going from the pure $H$ values and zero to zero and the pure $G$ values. A product endpoint has an independent coefficient for each factor. At $s=0$ every observable of $h_0$ has the full lower law, including its center. At $s=1$ the $U_1$ variables before reweighting are Haar independent of the $h_0$ variables. Only their pure Wilson action remains.

Here is the positivity check extending [the two-layer interval](wilson/gauge-interval.md#9-an-irreducible-embedding-without-a-continuous-centralizer). On $H\times G$ the temporal measure is the graph-subgroup Haar measure convolved in the second factor with a central convolution square. In every unitary representation the first operation gives an orthogonal projector. The second gives a commuting positive operator. The spatial kinetic convolutions of the two Wilson factors are central and positive by the tensor-power expansion of the real character exponential. Sandwich by the spatial half weights and pull the resulting positive kernel back to the fixed bond coordinates (3). Equivalently verify the positive kernel on finite sums of point evaluations, then integrate them. This also handles the singular initial law. This path requires no global section for a nontrivial sphere bundle. It provides positive marked integrals, not a proof of their uniform size. The path can be reversed.

On a returning torus choose bounded, mirror-symmetric marked slab kernels for (1), with identical end marks at each parameter and a fixed interpolation of their local formulas. For instance use a symmetric difference filter made from two opposite translations of a time-reflection-even insertion with equal negative weights and a central insertion with twice the weight. Its multiplier on the vacuum is proportional to $1-\cosh(uE)$, which does not vanish at $E>0$. Sufficient padding keeps all supports separated. Use the same rule for all lags. At the endpoints one can also use any already matched positive reflected construction of (1). At a finite regulator take $A_j(s)$ to be the positive reflected pairing at blank lag $jh$, including the thermal normalization. The other arc has enough room for both marks. With identical Hermitian marks the spectral terms have nonnegative weights. Normalization by a fixed positive one-time reading is allowed if its derivative is included. Only the endpoint vacuum limits need be semigroup moments.

Use the mesh limit at fixed physical return size before increasing that size. Bounded norm approximations are then removed at each finite list of lags. Where two endpoint grids are used they must realize the same limiting physical times and the separately calibrated bare coefficients. The theorem below requires neither a simultaneous limit in $j$ nor a gap for the intermediate models.

## 3. A finite force bound suffices

Here is a precise edge hypothesis. At each finite comparison let $a(s),b(s)\ge0$ be integrable on $[0,1]$ with

$$
             \int_0^1 a\le A,\qquad \int_0^1 b\le B .
$$

They can depend on the regulator with these bounds uniform on the comparison tails. Require the **same bounds and coefficients for all lags in each finite list**, with $A,B$ independent of list size. Require $\sup_s A_0(s)\le C$ and, for $j\ge1$,

$$
  \boxed{\quad
     \partial_s A_j(s)\le
             a(s) A_{j-1}(s)+j b(s)[A_{j-1}(s)-A_j(s)]
                        +e_j(s).\quad}                           \tag{4}
$$

The nonnegative errors must have integrated mass tending to zero in the ordered limits for each fixed $j$. For comparisons in either direction one can require (4) with the absolute derivative. A reversed one-sided comparison only needs the sign appropriate to that direction. One can start at any fixed $j_0$ with a uniform bound through that lag. This permits contact terms at finitely many short lags.

The left side is a physical insertion. For an action $\mathcal S_s$ against a fixed reference measure and a two-mark product $F_j(s)$ it is

$$
          \mathbb E_s\dot F_j-\operatorname{Cov}_s(F_j,\dot{\mathcal S}_s).
                                                                    \tag{5}
$$

All implicit changes of the coordinates, normalization, subtraction and observable appear here. Equation (4) asks for growth from interactions near the marks controlled by an earlier amplitude and growth along the interval controlled by its length times **one-step loss**. An absolute bound proportional to $j A_{j-1}$ alone would lose an arbitrary fixed amount of the exponential rate. No unknown inverse mass is used in specifying (4). A bound on the derivative of an unmarked free energy would not suffice.

**Propagation theorem.** Given (1) at the endpoints and (4) on the directed step,

$$
        \boxed{\quad d_{\rm out}\ge e^{-B} d_{\rm in} .\quad}     \tag{6}
$$

In particular this transfers a positive edge for every finite $B$.

**Proof.** Write $r=e^{-hM_{\rm in}}>0$ and

$$
  q(s)=1-(1-r)\exp\left(-\int_0^s b(t)\,dt\right),\qquad
  U_j(s)=C_0 \exp\left(\int_0^s a(t)/q(t)\,dt\right)q(s)^j .
$$

Choose $C_0$ to bound the zeroth amplitude throughout and the initial normalization. Then $q'=b(1-q)$, so $\dot U_j=a U_{j-1}+j b(U_{j-1}-U_j)$. The initial physical data are bounded by $C_0 r^j$ by the spectral theorem. At finite cutoff let the positive parts of $A_j(0)-C_0r^j$ be the initial errors. At each fixed $j$ they tend to zero in the prescribed limits. Multiply the difference inequality by the integrating factor for $j b$. Its positive part in supremum norm is at most the initial error plus $\int e_j$ plus $(A+jB)$ times the previous positive-part bound. Induct at fixed list size. The constants may grow with the list, but the errors vanish before increasing it. Thus the terminal vacuum moments satisfy

$$
        A_j({\rm out})\le C_0 e^{A/r}
                         [1-e^{-B}(1-r)]^j .
$$

Raising both sides to power $1/j$ identifies the top of the positive transfer measure and proves (6). A finite initial segment is handled by shifting the index, increasing $a$ by a fixed multiple of $b$ using positivity. $\square$

The factor in (6) is sharp for this differential comparison. Take a single transfer value $q(s)$ with $a=0$. Its moment of order $j$ can be written as the average of $r^k$ for a binomial variable with $j$ trials and survival probability $\exp(-\int_0^s b)$. Equivalently a channel replaces the old transfer by $(1-p)I+pT$. This is an equality check on the comparison, not a Yang–Mills model.

**What (4) would have to exclude.** A continuum check uses an old measure supported on $[0,r]$ and a second measure filling $[0,1]$. Mix their moments with weights $1-s^2,s^2$. The derivative vanishes at zero and the new overlap can be as small as desired. Nevertheless for every $s>0$ the endpoint of the mixture is one. No integrable bound as in (4) can hold from zero even on a short interval, by (6). Infinitesimal matching to any fixed Taylor order can fail in the same way by using a higher even power. This distinguishes the hypothesis from a perturbative identity.

A more local sufficient condition for (4) is to split (5) into the two end regions and $j$ slabs of physical width $h$. Require the signed sum from the ends, including the marker variations, at most $a A_{j-1}$ and the signed force in each interior slab at most $b(A_{j-1}-A_j)$, up to integrated errors as above. If the opposite arc also varies, include it in the decomposition, for example by taking the derivative of the full conditional propagation kernel first. Dropping its variation is not valid. Cancellations in the sum of the interior slabs are allowed by (4) even when the sufficient termwise version fails. On [the spherical path](sphere-conditioning.md#5-the-interaction-left-in-the-physical-time-test), the conditional angular covariance error is already negligible in a fixed interval. It is the force on the **marginal gauge law** and the conditional marks that must pay (4).

## 4. Covering the simple groups

Assume one $SU(r)$ seed with physical gap at least $\delta>0$, $r\ge5$. Suppose the matched endpoint hypotheses hold and the directed comparisons below obey (4) with finite costs. For each desired target only a **finite path** is required. Products use independent copies in the indicated vacuum phases and the same units. If a target is needed in several distinct actions, the connecting comparisons must use the same endpoint, or an additional change-of-action comparison must be included.

**The orthogonal construction.**

1. Use $SO(r)\subset SU(r)$, in the downward direction, from the known seed to the orthogonal theory. The condition $r\ge5$ keeps this entire starting segment simple and avoids small-rank case distinctions. It is not a dynamically selected critical rank.
2. With a bound at $SO(m)$, take two independent copies. Their product has exactly the same bound by (2). Apply the upward comparison for the block inclusion

$$
                     SO(m)\times SO(m)\subset SO(2m).
$$

Repeat to reach $M=2^j r$. The intermediate stabilizer of an **oriented** $m$-plane is the connected block group. Neither factor is a continuous abelian gauge field when $m\ge5$.
3. To extract $SO(k)$, $k=3$ or $k\ge5$, choose the first such $M$ with $M\ge k+5$ and compare **down** the inclusion

$$
                  SO(k)\times SO(M-k)\subset SO(M) .
$$

The endpoints at the two smaller ranks are independent. Equation (2) gives the bound for $SO(k)$, even if the other factor had no previous estimate. This direction would be invalid for two interacting factors or for the smaller subgroup with weights induced by integrating out the complement.
4. To obtain $\operatorname{Spin}(k)$ from $SO(k)$ use the covering homomorphism in (3) in the downward direction. Conversely a gap for the simply connected theory can be carried to each central quotient with that quotient's Wilson action using the forward direction. These are comparison steps, not identifications of the Hilbert spaces.

For classical simple types the following additional maps suffice. $Sp(k)$ denotes the compact quaternionic unitary group with defining complex dimension $2k$.

| Target | Source and direction |
|---|---|
| $SU(2)$ | $\operatorname{Spin}(3)$ by isomorphism |
| $SU(3)$ and $SU(k)$, $k\ge5$ | From $SO(k)$ up the real defining inclusion, with $k=3$ allowed |
| $SU(4)$ | $\operatorname{Spin}(6)$ by isomorphism |
| $Sp(k)$ | Down $Sp(k)\subset SU(2k)$, with $Sp(1)=SU(2)$ |
| Simply connected types $B,D$ | The orthogonal construction and the indicated cover |

An isomorphism is free only with the identified actions and units. For $SU(2)$ one may take its defining action on the $\operatorname{Spin}(3)$ endpoint. The adjoint Wilson action would need a separate comparison. See the [classification of compact simply connected groups](https://www.ime.usp.br/~gorodski/ps/symmetric-spaces.pdf#page=67), [Conrad on their centers](https://math.stanford.edu/~conrad/210CPage/handouts/centers.pdf) and [Slansky, Tables 15–17](https://www.iitg.ac.in/cet/gian/2017/ppoulose/gian_ksb/Slansky_GT.pdf#page=88) for the embeddings and representations.

**Starting below five.** A two-color seed can first cover $SO(3)$ and then enter $SU(3)$ through the real matrices, with a five-dimensional symmetric complement. The first step has discrete fibers. The second has a vanishing transverse derivative by conjugation. This avoids an independent circle and changes the embedding of the old gluons. A three-color seed can instead descend to $SO(3)$. In either case doubling from dimension three first gives $SO(6)$ and then continues as before. A four-color seed can cover $SO(6)$ directly. Each indicated direction, including a covering, needs its own (4). In particular the composite two-to-three map kills the center of the seed, which explains the need for its independent faithful coordinates in (3).

**Exceptional types.** One can take the upward maps in this table. The image of each map in the last two rows is a finite central quotient. The second layer of (3) keeps the entire specified seed at its endpoint.

| Target | Available source | Complement in the adjoint, real dimension |
|---|---|---:|
| $G_2$ | $SU(3)$ | 6 |
| $F_4$ | $\operatorname{Spin}(9)$ | 16 |
| simply connected $E_6$ | $F_4$ | 26 |
| simply connected $E_7$ | $SU(8)$ with kernel $\mu_2$ | 70 |
| $E_8$ | $SU(9)$ with kernel $\mu_3$ | 168 |

For the representations, finite symmetries and alternate routes see [the exceptional calculation](exceptional-steps.md) and [Yokota, Chapters 1–5](https://arxiv.org/abs/0902.0431). In particular $E_8$ has an alternative $\operatorname{Spin}(16)$ source with a different central kernel. Having two routes gives two separate sufficient tests. One need not assume comparisons on all routes at once.

**Bound and cost.** For a chosen path $\mathcal P$ let $B_{\mathcal P}$ be the sum of its force costs in (4). Joining two already available independent factors takes the worse of their costs, not the sum, by (2). From (1) and (6) the physical conclusion at a target $G$ is

$$
 \boxed{\quad
       \Delta_G\ \ge\
       -\frac1{2h}\log\left[1-e^{-B_{\mathcal P}}
                                  (1-e^{-h\delta})\right]>0 .
       \quad}                                                     \tag{7}
$$

This uses the factor of two from the translation charge only once. If several paths work choose the least cost. The number of doublings for $SO(k)$ is at most $\max(0,\lceil\log_2((k+5)/r)\rceil)$. If these doubling costs in particular are bounded by $B_0$, the cost factor from them is bounded below by $e^{-B_0}\min(1,(r/(k+5))^{B_0/\log 2})$. There need be no positive lower bound uniform in $k$ for the individual-group conclusion.

The theorem also gives a product gap for any finite independent product of the resulting theories. A central quotient of a product needs its own sector or interpolation analysis. In particular with identical independent $E_8$ copies the product gap equals the single $E_8$ gap exactly. Proving a gap of their product by another route would conversely bound a single copy. This does not add a new simple Lie type to the Clay problem.

## 5. Status of the conditional theorem

A large unitary seed is sufficient **with the force bounds**. The design above requires a downward comparison out of that seed, a family of orthogonal product comparisons, and finitely many basic types of changes of group or representation. The argument does not assert that a bound for one subgroup implies the bounds for all embeddings. It does not derive existence or the charge hypotheses of another group from a spectral statement about $SU(r)$ alone.

The distinction between two different rank questions is decisive. The [probability-law obstruction](orbit-overlap.md) persists at each fixed group for the orbit interpolation there. The doubling and extraction construction uses neither a common microscopic density nor an independent photon as the carrier of a gap. It requires the signed response in (4). The best next applications are the real defining inclusions and the finite-symmetry embeddings for which the one-link transverse derivative of the Wilson action vanishes exactly. This cancellation is proved in the [companion calculation](exceptional-steps.md). It leaves the connected nonlinear response to estimate.
