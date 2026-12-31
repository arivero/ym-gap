# A common Wilson action for the two rank-sixteen gauge algebras

**Research note · OpenAI Codex · 31 December 2026** · [PDF](triality-bridge.pdf) · [Conditional group induction](group-induction.md) · [Exceptional entrances](exceptional-steps.md)

The two heterotic gauge algebras both have dimension 496. Can one exploit that coincidence for a four-dimensional gap argument? A useful exact construction takes **three copies**. Use the three choices of eight-dimensional representation on four orthogonal blocks, and the three ways to pair the same four blocks into two exceptional groups.

The resulting restricted adjoint characters are identical as functions of **every** holonomy of a common compact group. This gives the same interacting Wilson law on that group, equality of a class of background determinants and equal first plaquette responses under a heat-kernel release. The first mixed response of two adjacent plaquettes already differs. We calculate two examples of opposite signs, both arbitrarily close to flat links.

This is a gauge comparison for $PSO(32)^3$ and $E_8^6$ with adjoint action. To draw conclusions for $SO(32)$ or the heterotic semispin group requires a change of global form. We state those obligations explicitly.

## 1. What the heterotic relation provides

The simple algebra $D_{16}$ and the direct sum $E_8\oplus E_8$ have rank 16 and 480 roots. Each simple summand involved has dual Coxeter number 30 in long-root-square-two normalization. The equality of the ordinary rank-sixteen lattice theta functions is familiar from the [Witt–Milnor example](https://pmc.ncbi.nlm.nih.gov/articles/PMC300113/). These data do not determine the bracket.

The [heterotic construction](https://doi.org/10.1103/PhysRevLett.54.502) uses the even self-dual lattices $D_{16}^+$ and $E_8\oplus E_8$. In [the circle interpolation of Ginsparg](https://doi.org/10.1103/PhysRevD.35.648), radius, Wilson line, momentum and winding enter. See [the explicit Lorentzian lattice map (4.18)–(4.19)](https://arxiv.org/pdf/2502.18453#page=18). A zero-winding restriction is not preserved in general. No step below equates the two uncompactified pure Yang–Mills measures by T-duality.

**Check on the common rank-eight blocks.** Write $0,v,s,c$ for the four classes of $D_8$ weights modulo roots. With a fixed chirality, the glue on $D_8\oplus D_8$ is

$$
 \begin{split}
 D_{16}^+ &: (00),(vv),(ss),(cc),\\
 E_8\oplus E_8 &: (00),(s0),(0s),(ss).
 \end{split}                                                     \tag{1}
$$

This is [Fraiman, Graña and Núñez, (A.10)–(A.13)](https://arxiv.org/pdf/1805.11128#page=63). Only $(00),(ss)$ are common. The vector group $SO(32)$ kills $-1$ in the spin cover. The heterotic semispin group kills a different central involution, the one acting trivially on the chosen half-spinor. The adjoint group $PSO(32)$ kills the entire center. The distinction also matters in [the ConnesKK Wilson-line example](https://github.com/arivero/conneskk/blob/fe08a8c022e65bb38193d856303be667b19c5cb4/results/40_so32_wilson_line_endpoint.md).

In particular, on $P=\operatorname{Spin}(16)^2$ the connected block images in semispin and in $E_8^2$ have respective kernels

$$
 \langle(-1,-1),(z_s,z_s)\rangle,\qquad
 \langle(z_s,1),(1,z_s)\rangle .
$$

Here $z_s$ is the half-spin central element in $\operatorname{Spin}(16)$. The resulting groups have a common double cover $P/\langle(z_s,z_s)\rangle$. They are different embedded images. See [McInnes §III and Theorem 2](https://arxiv.org/pdf/hep-th/9906059#page=12). Neither a vector nor a chosen spinor Wilson loop can be transferred without checking its kernel.

### Why two blocks alone give different forces

The two Lie algebra restrictions have the common old term $(120,1)+(1,120)$. The extra 256 directions are $(16,16)$ on the orthogonal side, and $(128,1)+(1,128)$ on the exceptional side. The quadratic response agrees. At fourth order, take Hermitian Cartan variables $A,B$ in the two factors, with $\operatorname{tr}$ in the vector 16. The difference of fourth traces on the extra directions, orthogonal minus exceptional, is

$$
 \begin{split}
 24(\operatorname{tr}A^4+\operatorname{tr}B^4)
 &+6\operatorname{tr}A^2\operatorname{tr}B^2\\
 &-6[(\operatorname{tr}A^2)^2+(\operatorname{tr}B^2)^2] .
 \end{split}                                                     \tag{2}
$$

Indeed the vector pair gives the fourth binomial expansion on a tensor product. For vector eigenvalues $\pm x_i$, $1\le i\le8$, a chiral spinor has weights $\tfrac12\sum\pm x_i$ at fixed sign parity. All sign moments involving fewer than eight distinct slots agree with independent signs. This gives

$$
 \begin{split}
 \operatorname{Tr}_{128} A^2&=16\operatorname{tr} A^2,\\
 \operatorname{Tr}_{128} A^4&=6(\operatorname{tr}A^2)^2-8\operatorname{tr}A^4,\\
 \operatorname{Tr}_{248} A^4&=(\operatorname{Tr}_{248} A^2)^2/100 .
 \end{split}
$$

The last line follows after adding the $120$. Compare [van Ritbergen, Schellekens and Vermaseren, (176)](https://arxiv.org/pdf/hep-ph/9802376#page=35). In particular there is no equality of single-copy gauge kinetic characters implied by the common quadratic index.

## 2. Four blocks and three copies

Let $P_4=\operatorname{Spin}(8)^4$. On factor $i$ let $a_i$ be the adjoint character and let $x_i^r$ be the characters of the real $8_v,8_s,8_c$, indexed by $r=v,s,c$. All characters below are evaluated on a common tuple $h=(h_1,\ldots,h_4)$. A simultaneous triality permutation changes which eight-dimensional representation supplies the orthogonal blocks. For the other side let $M$ range over the three perfect matchings

$$
          (12)(34),\quad (13)(24),\quad (14)(23).
$$

Call the two restricted 496-dimensional characters $D_r$ and $E_M$. The known decompositions give

$$
 \begin{split}
 D_r(h)&=\sum_i a_i+\sum_{i<j}x_i^r x_j^r,\\
 E_M(h)&=\sum_i a_i+\sum_{ij\in M}\sum_{r=v,s,c}x_i^r x_j^r .
 \end{split}                                                     \tag{3}
$$

For $D_r$ take the exterior square of the direct sum of the four eights. Each pair of factors in $E_M$ enters one $E_8$ through its $D_8$ subalgebra. The vector off-block part gives $(8_v,8_v)$ and the half-spinor gives $(8_s,8_s)+(8_c,8_c)$ with compatible chiralities. Fix this convention in all three matchings. The individual branchings, the preferred pairing and their heterotic interpretation appear explicitly in [Sasmal §5, (5.1)–(5.3)](https://arxiv.org/pdf/1611.09808#page=15). See also [Sen on the triality action](https://arxiv.org/pdf/hep-th/9605150#page=15).

Each unordered pair of vertices occurs in exactly one matching. Summing by rows and by columns in (3) gives an equality of real representations of $P_4$, not just agreement through a fixed order of the field,

$$
       \boxed{\quad \sum_r D_r=\sum_M E_M
              =3\sum_i a_i+\sum_{i<j}\sum_r x_i^r x_j^r .\quad}     \tag{4}
$$

Both spaces have dimension $3\cdot496=6\cdot248=1488$. The equality can be realized by identifying the three copies of each $28$ and the eighteen labeled tensor products of two eights. No map of Lie brackets is asserted. For example, on the orthogonal side three different edges of a triangle with the same label can interact by Lie brackets. In the exceptional assembly each such edge sits in a different simple factor. Inside one exceptional factor the three labels on **one** edge interact instead.

**Global check.** The kernel of either common representation on $P_4$ is exactly the diagonal copy of $Z(\operatorname{Spin}(8))\simeq\mathbb Z_2^2$. The four adjoints force a kernel element to be central in every slot. On each edge and each triality label the two signs must agree. The three eight-dimensional central characters separate the four central elements. Conversely equal central choices in all four slots act trivially. Consequently

$$
            K=P_4/\Delta Z(\operatorname{Spin}(8))
                \ \hookrightarrow\
        PSO(32)^3,\qquad K\ \hookrightarrow\ E_8^6 .              \tag{5}
$$

These are faithful embeddings because the two parent adjoint representations are faithful. We can now use a common **group**, not merely the common subalgebra of (1). Its algebra has dimension 112. Its complement in either parent has dimension 1376, including two extra copies of each old adjoint.

The three equally weighted copies are forced within this design. Give each $D_r$ a nonnegative coefficient $u_r$ and each $E_M$ a coefficient $v_M$. The tensor products on different edges or with different labels are inequivalent irreducible modules. Matching their multiplicities requires $u_r=v_{M(ij)}$ for every $r$ and edge $ij$. All six coefficients agree. This proves minimality only in this specified family of embeddings with these triality choices.

## 3. What is exactly common

Use equal coefficient $b$ per simple adjoint trace in both assemblies. For each $K$ plaquette, (4) makes the two log weights $b(\chi-1488)$ identical. The equality therefore survives integration with Haar on $K$ on any graph, including **all** plaquettes and repeated time steps. The restricted transfers, vacuum normalizations and marked correlations of common $K$ observables agree. This common endpoint is an interacting $K$ theory. It is not the independent product of four pure eight-color orthogonal theories. Its mixed tensor-product traces in (4) must be retained.

One can also eliminate all ambient modes **at quadratic order in fluctuations** on the same $K$ background. Equip each simple parent with the basic inner product in which long roots have square two. The adjoint traces give that metric times 60 on every simple factor. They induce the same metric on $\mathfrak k$. Under (4) one may match the diagonal tangent space of $K$ and then its orthogonal complement. In background Feynman gauge the continuum operators on one-forms and ghosts have the form

$$
       -D^2\delta_{\mu\nu}-2\operatorname{ad} F_{\mu\nu},
                         \qquad -D^2 ,
$$

up to the curvature sign convention. All background coefficients are in $\mathfrak k$. A fixed $K$-module intertwiner carries every covariant derivative and curvature action to its counterpart, also on associated bundles of a common $K$ bundle. Thus the regulated spectra and Gaussian determinants agree with the same boundary conditions, spectral regularization and zero-mode prescription. This uses the ordinary [background-field expansion of Yang–Mills](https://www.columbia.edu/cu/neurotheory/Larry/AbbottNP81a.pdf). The intertwining follows from (4) directly. It does not imply equality of the Hessians of two arbitrary nonlinear lattice actions away from the continuum quadratic prescription.

For a separate exact lattice experiment, multiply the image of each $K$ bond by independent heat increments in every simple parent factor, at heat time $t$ with generator $\Delta/2$ for the basic metric. The mean adjoint matrix of one increment is $e^{-30t}I$. For an elementary face with four distinct bonds, the conditional mean of its character is exactly

$$
                          e^{-120t}\chi(h_p)                     \tag{6}
$$

on either assembly. Hence the first plaquette insertion at zero plaquette coefficient agrees **for every heat time**. This follows by independence and the adjoint Casimir, with inverses allowed. The heat deformation is a positive central convolution. At zero time it fixes the indicated common image, and at infinite time it gives independent Haar in the parent. It need not keep the conditional average of a product of overlapping plaquettes equal.

## 4. A signed difference at the first shared bond

Let $\Psi(t;b_p,b_q)$ be the conditional log expectation of $\exp(b_p\chi_p+b_q\chi_q)$ over the independent heat increments at fixed $K$ background, for two plaquettes sharing one edge. Use the same positive orientation of that edge first in each trace, inverting the whole face as needed. Set its starting link to identity and arrange both background holonomies to be the same $h$ at its tail. This is possible using the unshared edges. The heat product rule gives

$$
       \left.\partial_t\partial_{b_p}\partial_{b_q}\Psi\right|_{0}
             =|\nabla\chi(h)|^2_{\rm parent} .                    \tag{7}
$$

Indeed the two source derivatives give the covariance. At time zero all terms involving Laplacians of the separate functions cancel and only a common-edge gradient contraction survives. There is no factor two since the heat generator is $\Delta/2$.

Use Cartan angles for the four $\operatorname{Spin}(8)$ blocks with unit rotation in one plane of norm one in the basic metric. The embeddings in each simple parent have index one. For example the quadratic index is two for each of the three eights. A given old $28$ has index 12 and each of the three tensor pairs involving it in a simple parent adds $8\cdot2$, giving $12+48=60$. The four block Cartans together form a maximal torus in each $D_{16}$ copy. The two paired Cartans form one in each $E_8$. A character gradient on a torus lies in that torus, even at singular torus elements by invariance under the whole torus. Thus computing (7) requires summing the separate gradient squares **before** identifying the three copies of any old Cartan.

Write $g_i^r=\nabla_i x_i^r$. In the three copies through vertex $i$ the common $\nabla_i a_i$ cancels in the difference of squared norms because the sums of gradients agree. The exact difference, orthogonal minus exceptional, is

$$
 \mathcal D(h)=\sum_i\left[
   \sum_r\left|g_i^r\sum_{j\ne i}x_j^r\right|^2
       -\sum_{j\ne i}\left|\sum_r g_i^r x_j^r\right|^2\right].    \tag{8}
$$

This compares variances across triality labels and across partners. Since the tangent projection onto the common group is identical, the same difference is obtained from the transverse gradients. Two explicit tests decide its sign.

**One plane.** Vary just block 1 with angles $(x,0,0,0)$ and leave the other blocks at identity. The characters are $6+2\cos x$, $8\cos(x/2)$ and $8\cos(x/2)$. The gradients are supported on the first coordinate and equal $-2\sin x,-4\sin(x/2),-4\sin(x/2)$. Equation (8) gives

$$
        \mathcal D=384\,[4\sin(x/2)-2\sin x]^2
                         =24x^6+O(x^8).                          \tag{9}
$$

At $x=\pi$ the answer is $6144$ in this metric.

**Two equal planes in two blocks.** Take blocks 1 and 2 at $(x,x,0,0)$ and the rest at identity. All three eight-characters on a moving block have value $v=4+4\cos x$ and the same gradient $g=(-2\sin x,-2\sin x,0,0)$. These formulas follow from $x^v=2\sum_i\cos x_i$ and $x^{s,c}=8(\prod_i\cos(x_i/2)\pm\prod_i\sin(x_i/2))$. For each moving vertex the three sums on the orthogonal side all have coefficient $v+16$. The three coefficients on the other side are $3v,24,24$. Consequently

$$
         \mathcal D=-12(8-v)^2 |g|^2
                    =-1536(1-\cos x)^2\sin^2 x
                    =-384x^6+O(x^8).                             \tag{10}
$$

Thus the connected cross responses are not ordered even in a neighborhood of the identity. These signs do not decide the average after integrating $K$ or an energy inequality. They rule out cancellation of the first shared-bond response by character matching and a pointwise sign comparison of that term.

## 5. A conditional transfer between simple endpoints

For this comparison the observable on each product is the sum of the separately normalized stress tensors. At the two independent endpoints,

$$
       \Delta_{PSO(32)^3}=\Delta_{PSO(32)},\qquad
                  \Delta_{E_8^6}=\Delta_{E_8},
$$

and similarly for the measured energy-density edges. This is the ordinary tensor product rule, with identical copies. The [Clay statement](https://arthurjaffe.com/Assets/pdf/QuantumYangMillsWebRevised.pdf#page=6) covers the simple factors. A direct product is useful as a comparison because an edge on its total energy density bounds every factor.

A path can start at the independent orthogonal copies, descend to the $K$ law of §3, and then ascend to the independent exceptional copies. Use the two embeddings (5) with the same intermediate marked reading and coefficient, varying endpoint coefficients to their separately matched values. The effective coupling on the common group is not automatically its own continuum running coupling. If necessary use the two-layer construction of [group induction §2](group-induction.md#2-a-positive-comparison-with-two-honest-endpoints), or keep the common $K$ law only as a finite-regulator join. For the latter, concatenate the paths **before** taking the physical limits in (4) there. No separate $K$ gap assumption is required if the hypotheses on the marks and force hold along the full comparison.

If the starting simple adjoint group has physical gap at least $\delta$ and the two directed steps have finite integrated loss coefficients $B_D,B_E$, the conclusion is

$$
       \Delta_{E_8}\ \ge\
        -\frac{1}{2h}\log\!\left[
          1-e^{-B_D-B_E}(1-e^{-h\delta})\right].
                                                                  \tag{11}
$$

The same argument in reverse needs the reverse bounds. For a starting **vector** $SO(32)$ gap, one can first compare to $PSO(32)$ by a separate finite-kernel step and include its cost. There is also a way to avoid comparing the global forms as an independent theorem. Start with three genuine vector-group copies and use the simply connected source $P_4$ in the two-layer interpolation. At the join keep a common specified $P_4$ action. On the orthogonal side interpolate from vector plaquettes to an adjoint term, retaining the central variables in the independent coordinates. The exceptional map then kills the diagonal center. The associated change of action and center sensitivity must be included in the force bound. The same qualification applies to semispin. No single vector trace is equated to an adjoint trace in this argument.

The gain is an exact common restricted action and a common background fluctuation operator. A comparison starting from dimension 496 alone would have neither. The [interacting Wilson calculation](triality-response.md) averages the polarized form of (8) and finds a sign change during release. Equal determinants on a prescribed background do not show that the remaining interacting singlets have comparable propagation.
