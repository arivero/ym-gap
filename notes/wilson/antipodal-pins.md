# Two antipodal temporal pins and spatial separation

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation. The lead Codex analysis asks for an area estimate with the **complete raw temporal endpoints retained**, including when observations reach the endpoints. Here I check an exact reflection test and the one-step conditional information comparison with distant varying lifts. The comparison can be iterated only with a further estimate on the actual wall likelihood. I specify that estimate in §4.

## 1. The ordinary two-half exchange

Use the positive isotropic periodic Wilson law on an even four-cube with its original returning coupling. Let Z be the two complete tangential cuts at times 0 and $n/2$, and $A,B$ private observations in one open temporal half, in spatially separated regions with gap r. The observations may include normal bonds adjacent to a cut. Any readings of Z itself are already supplied. Denote by $A',B'$ the reflected observations in the opposite half, using the inversion of reversed normal links. Write $p_z=\mathcal L(A,B\mid Z=z)$, $q_z=p_{z,A}\otimes p_{z,B}$. The conditional law of $(A,B),(A',B')$ is exactly $p_z^{\otimes2}$. The distribution of Z is its actual marginal, with the squared unnormalized half-integral. In particular these four observations with Z are a marginal M of a **single unmodified torus**.

Let S exchange A and $A'$, fixing B, $B'$ and Z. Finite-volume positive Haar densities justify all the following comparisons for raw arrays. At each z,

$$
  \log\frac{dM}{d SM}
    =\log\frac{p_z(a,b)p_z(a',b')}{p_z(a',b)p_z(a,b')}.
$$

The product marginal factors cancel, and a cross pair under M has law $q_z$. Consequently

$$
 \begin{split}
 D(M\Vert SM)
   &=2 I(A;B\mid Z)+2\,\mathbb E_Z D(q_Z\Vert p_Z),\\
 \mathbb E_Z\|p_Z-q_Z\|_{\rm TV}
   &\le \|M-SM\|_{\rm TV}\le 4\,\mathbb E_Z\|p_Z-q_Z\|_{\rm TV}.
 \end{split}                                                     \tag{1}
$$

The first variation bound marginalizes to one pair and Z. For the other compare both laws to the exchange-invariant product $q_z^{\otimes2}$. Thus an upper estimate on the ordinary full-torus exchange divergence suffices for the desired conditional area estimate. It is essential in (1) to keep Z in the measured data. Integrating out Z before taking absolute values or logarithms can reduce these costs.

For a centered Gaussian control with reflection-independent halves conditional on Z and a fixed conditional covariance, the situation simplifies further. In any common real linear frame

$$
    \left((A-A')/\sqrt 2,(B-B')/\sqrt 2\right)\mid Z
$$

has the centered Gaussian law with precisely the original conditional covariance. Its law is independent of Z. Hence

$$
                   I(A;B\mid Z)\le I((A,A');(B,B')).             \tag{2}
$$

Here A and B are the actual linear arrays. One obtains their conditional information as the unconditioned information of the two differences and applies data processing. The same cancellation is used locally in [the doubled-box calculation](wall-contacts.md). The group-valued Wilson posterior has no such established identity.

## 2. A pinned one-step estimate on the actual input law

Use the hypotheses and notation of [posterior screening](../posterior-screening.md) and [area information §§2–3](../area-information.md). At a single high step let Y be its input, V its output and $B_i=\widehat\beta_i$, $D_i=\lceil B_i^{32}\rceil$. Here Y may itself be the ordinary inherited vacuum (7.4) of [W](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=45). Let $Z_i$ denote the two complete temporal cuts of **this Y**. No earlier pin likelihood has yet been imposed.

In the block-tree slice choose the internal tree of each block centered on a wall so its restriction to the wall is a spanning tree there, using paths from the root with time coordinate last. The odd block length and the compatible even output period ensure both walls project to wall roots. The original pinned links determine exactly the internal gauge variables on the two cuts and the remaining tree-fixed group variables y there. The former are independent Haar and independent of the other integration coordinates. For the latter the relative coordinates are

$$
                         u_e=y_e\,(\bar V_e)^{-1}
$$

with $\bar V$ equal to identity inside blocks and the corresponding V on crossings, as on W p. 38. Thus y on a wall is common to the two conditioned samples even when its lift varies.

For a single unpinned tree-fixed coordinate $y_e$, use output distance d from its projected position, $d\ge C D_i$. Retain as common $\mathcal A$ at least all V within distance d, and any other fixed input tree-coordinate pins $\mathcal P$ with common lifts. Let $\mathcal V$ consist of arbitrary unobserved V and tree-fixed input coordinates at distance at least $2d$. Then

$$
       I(y_e;\mathcal V\mid V_{\mathcal A},y_{\mathcal P},Z_i)
                  \le C B_i^C e^{-c d/D_i}.                     \tag{3}
$$

The unobserved V in this formulation lie outside the common neighborhood. The claim extends the common-lift placement of [area information (4)](../area-information.md#2-a-pinned-one-step-estimate) only by allowing fixed raw pins whose noncommon lifts are confined to the **one remote sign** there.

Here are the changes in that two-sample exchange proof.

* Draw both samples given the common variables. At an intervening pin with common lift, the relative coordinate is fixed and is deleted from the active product. The Hessian bounds are principal restriction bounds including the same weighted estimate. If the pin fails a chart test, count it in the same failure set. After averaging the common data each line still has its original marginal. The simultaneous bad-site estimate for the union is therefore unchanged.
* Every pin with a free lift is in the outer terminal, since this terminal begins near $d/2$ and contains every free V with a stencil collar. Keep its absolute y fixed and give its lift the single common outer sign of the whole unobserved V array. Its relative coordinate is then exchanged **automatically**, as $y_e(\bar V_e^{\,\mp})^{-1}$. There is no integration over this relative coordinate. The freely integrated coordinates still have product Haar reference. Thus the same sign permutations of free variables preserve the reference measure, including when a pin has zero conditional dimension. Every changed relative position is one of its original two values and every output plaquette keeps an original value. The chart and common-marking tests remain valid. All microscopic neighborhoods that may see a varying lift are behind the outer collar.
* The actual ignored tag likelihoods, the relative comparison of forced sums and the active interpolation between frozen signs therefore have exactly the placements of [posterior screening §§3–6](../posterior-screening.md). For an inner or intervening sign the full remote change is still one terminal in its mixed log difference estimate, irrespective of how many pinned lifts are there. On a fixed tree slice restore the common internal frame variables where needed for the almost-everywhere density comparisons. Conditioning is integrated in the final answer.
* The resulting mean conditional variation is $C e^{-c d/D_i}$ by the joint-test version of that proof. Log oscillation of the free $y_e$ given all other coordinates and V is at most $C B_i^C$ by the true last-noise bound or bare action and the finite affected predictor stencil at this step. It is the same bound after marginalization with other y values fixed. Apply the symmetrized entropy estimate in [area information §2](../area-information.md#2-a-pinned-one-step-estimate). This proves (3).

This change does not permit a varying lift at a pin lying between independent signs. In the placement used here, the full $d$-neighborhood in V is part of the conditioning for the test coordinate.

## 3. What one step buys laterally

Use A to denote the input list in the compact patch and B the separated exterior, allowing all their points on the open side of the walls. Enlarge each list to all required blocks and frames. Internal nonwall frames are independent and disjoint, and the wall frames are already fixed. Take the corresponding V neighborhoods $A',B'$ of physical width $r/5$. In this section the primes denote these coarser lists, distinct from the temporal reflections in §1. With $\lambda_i=a_{i-1}D_i$, for $r\ge C\lambda_i$ the chain rule gives

$$
 \begin{split}
 I(Y_A;Y_B\mid Z_i)
 &\le I(V_{A'};V_{B'}\mid Z_i)\\
 &\quad + I(Y_A;Y_B,V_{B'}\mid V_{A'}, Z_i)
         + I(Y_B;V_{A'}\mid V_{B'}, Z_i)\\
 &\le I(V_{A'};V_{B'}\mid Z_i)
            + C N B_i^C (1+r/a_i)^4 e^{-c r/\lambda_i}.        \tag{4}
 \end{split}
$$

Here N covers the inner set by cubes of side r. In the last two terms use the tree-fixed arrays and reveal one coordinate at a time as in [area information §3](../area-information.md#3-adding-one-coordinate-at-a-time). All earlier nonwall pins have common lifts. In the exterior term the admissible d grows with distance beyond the buffer, so the sum over successive bands of width $\lambda_i$ costs no volume of the whole exterior. The wall pins remain on both lines throughout by (3). For a sharp bare Wilson input, the inner region can be reduced to the narrow private lateral collar separating it from B, by the plaquette Markov property with the two Z boundaries fixed. The resulting N has the desired lateral surface count at fixed physical thickness and fixed separation.

The conditional information of the retained output in (4) has not been discarded. There is a coarse entropy bound uniform in every finer level for any **fixed** stop j and any conditioning C measurable on its input and prior history, including arbitrary raw original wall pins. For an output list S and disjoint output list T,

$$
                 I(U_{j,S};U_{j,T}\mid C)
                   \le 2\beta_{j+1}\kappa\,|S|.                 \tag{5}
$$

Indeed given the input and all shared predictor outcomes, the normalized product noise on S is independent of T and has density between $e^{-2\beta_{j+1}\kappa|S|}$ and $e^{2\beta_{j+1}\kappa|S|}$ against probability Haar by $0\le s\le2$. The conditional law given C and T is still a positive mixture of those densities. Its mean entropy relative to Haar bounds (5) by the chain rule. Thus the full cost at a fixed stop would be finite for a compact patch, with no entropy of the raw pinned array.

## 4. A localization of the true likelihood and the remaining loss

For an original cutoff n and a lower level $i<n$, write $Z=Z_n$. The actual law at that level conditioned on the original temporal cuts has density

$$
           p_i(v\mid Z=z)=p_i(v)\,\frac{h_i(z\mid v)}{p_Z(z)},
       \qquad h_i(z\mid v)=\mathcal L(Z\mid U_i=v)(z).            \tag{6}
$$

Use density notation on the finite link spaces. In general $Z_i$ is neither equal to Z nor sufficient for the last likelihood. The conditional fiber is not specified by holding the tangential values of $U_i$ fixed.

A consequence of [nonlinear screening §§2,5](../nonlinear-screening.md#5-total-variation-for-the-two-regions) localizes the whole likelihood to a thin neighborhood of the two cuts at this level. At each fixed physical R let

$$
         \lambda=a_i\lceil B_{i+1}^{32}\rceil,\quad
         d_i=B_{i+1}^{\,2}\lambda,\quad
         Q_i=\{e:\operatorname{dist}(e,\text{cuts})\le d_i\}.
$$

The mean variation between the law of all original Z given $U_i$ and its law given $U_{i,Q_i}$ is at most $C_R e^{-c B_{i+1}^2}$ on sufficiently high tails. Indeed use the inner localization there with S the complete Z and a physical gap $2d_i$, taking the outer observation empty. The covering factor is at most a fixed power of $1+R/\lambda$. Its logarithm is $O_R(B_{i+1})$, absorbed in the indicated exponent. Restriction to a larger neighborhood than the constructed one costs at most a factor two by conditional contraction. Thus, writing $Q_i^c$ for the other bonds,

$$
                 I(U_{i,Q_i^c};Z\mid U_{i,Q_i})
                    \le C_R e^{-c' B_{i+1}^2}.                 \tag{7}
$$

For the entropy upgrade, the two conditional laws on $U_{i,Q_i^c}$ with and without Z both have log bounds $2\beta_{i+1}\kappa\,|Q_i^c|$ against probability Haar by the same mixture argument as in (5). Use the equivalent conditional variation with these observations reversed and the symmetrized entropy. The log price is of order $B_{i+1}(R/a_i)^4$, still absorbed. The estimates here are at fixed R. They can instead be applied to prescribed local portions of Z with the corresponding covering and entropy costs.

The strip in (7) shrinks in physical units. It is continuous along the spatial direction separating A from B. In particular (7) does not show that the portions of the strip near A and B can be restored independently of its intervening part. The missing iteration of (4) would use the conditional posterior of $U_i$ given $U_{i-1}$ and **Z**, proportional to

$$
                       p_i(y) K_i(y,v) h_i(z\mid y).
$$

The first two factors have the relative gas and active Hessian estimates used in (3). The last factor is additional even at a point with entirely clean coarse plaquettes. In the first step it fixes actual coordinates and one can delete their integration directions. At later steps it integrates unresolved fields with a prescribed extensive wall. Even reflection invariance of $h_i$ under a simultaneous flip of all private variables allows interactions between the two signs at different spatial positions. The ordinary two-copy exchange (1) does not allow its removal: the supremum test of the exchange may still depend on every wall value.

For the conditional area argument it would suffice to bound the sum of the **two information errors** in the middle line of (4) with Z in place of $Z_i$ by a summable physical-width comparison for every high i. Then the asymmetric or ordinary enlargements of [the exterior comparison §5](sparse-exterior.md#5-all-links-in-the-shrinking-regions) would end at (5). The local conditional step here treats the authentic pin placement only at the input, and (7) leaves the variation along the pinned strip unresolved. No conditional lateral area theorem or stress localization from that theorem has been established.
