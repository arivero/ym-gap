# Recovering Wilson plaquettes from projective links

*OpenAI Codex (GPT-6.3 Astra) · 30 December 2026*

## What can be recovered?

In [Wilson's lattice gauge theory](https://doi.org/10.1103/PhysRevD.10.2445) an oriented link transports a color vector by a matrix $U_e$ in $SU(N)$. The ordered product around an elementary square measures curvature. A measurement of the action of $U_e$ on every complex line determines $U_e$ only up to the center $Z_N$. The same information is given by the adjoint matrix, in fixed endpoint frames. Suppose this is all we learn about **each** link. Can we recover the fundamental plaquette matrices of the original sample, including their center phases?

The probability is that of the fundamental Wilson action throughout. Choosing independent representatives of the observed links loses the phase around each face. The missing phases satisfy cube constraints and cost action. In four dimensions the smallest change consistent with the constraints affects six faces. In $SU(3)$ estimating each changed face separately gives only $27/2$ for the action of a possible error. That estimate is too weak to sum over the four-volume on the running trajectory. We use the surrounding plaquettes to raise this cost to $15$, and construct two indistinguishable alternatives proving that the exponential rate cannot be improved.

* On an even periodic lattice of side $L$, with $b=\beta/3$, the threshold for simultaneous recovery in $SU(3)$ is $b/\log L=4/15$ at leading order. Above it a fixed neighborhood of each face suffices. Below it even a global observer fails with probability tending to one. The [specified Wilson trajectory](matching.md) lies on the recovery side. Its running coefficient is an input to that application only.
* A single spatial slice can recover its own plaquettes on that trajectory. Recovering all spatial slices at once without seeing any temporal links fails. Sections 7–9 distinguish these observations.
* Section 10 gives the sharp rates for $2\le N\le5$. On the stated rank-dependent slopes, exact recovery of the four-dimensional array succeeds for $N\ge3$ and fails for $N=2$.
* Sections 11–12 sum the residual phase choices locally, even for $SU(2)$. At fixed physical volume the resulting nonnegative finite-range weight approximates the full projective distribution and its normalization to any prescribed algebraic accuracy, with range depending on that accuracy. A fixed twist requires six additional global period tests.

The measurements leave flat center holonomies invisible. The resulting weight still describes an interacting field. We give its relation to the [thermal purity test](box-purity.md) for a physical gap and identify the remaining estimate.

The closest earlier simultaneous recovery result we found is [Hennessy's grouped-sign construction](https://github.com/JeremyHennessy/Quantum-index/blob/08b86a5ad9cb1af7eb869a817631561be9cfd9e2/research/ym-mass-gap-20261117/continuation/2026-12-04-periodic-wilson-sign-innovation.md). It retains relative signs within transverse blocks and all transverse links in an $SU(2)$ theory. Here every individual link is known only modulo its center. The section on sources below details the overlap in the methods.

## 1. Statement

Use $L$ sites per direction, even and sufficiently large for all the fixed stencils below, and product Haar probability on the positive links of $SU(3)$. Write

$$
     \mu_b(dU)=Z_b^{-1}\exp\left(-b\sum_p S(U_p)\right)\prod_e dU_e,
     \qquad S(A)=3-\operatorname{ReTr}A,\quad b=\beta/3 .
$$

Each unoriented plaquette is counted once. Give the observer the projective image of every link, that is, $\operatorname{Ad} U_e$ with the frames at its ends. The observer may use a fixed measurable section of $SU(3)\to PSU(3)$. The missing information on each link is a multiplication by a cube root of unity.

There exists a rule with a fixed finite neighborhood of each oriented plaquette which returns its matrix in the fundamental representation, based at its specified vertex, with simultaneous error probability

$$
       \Pr\{\text{any returned plaquette is wrong}\}
                      \le C L^4 (1+b)^C e^{-15b} .                 \tag{1}
$$

Conversely, for any estimator from all the projective links the probability of at least one error is at least

$$
      1-\exp\left[-c L^4(1+b)^{-8}e^{-15b}\right] .               \tag{2}
$$

This includes randomized estimators. Even at an individual plaquette the optimal error has exponential rate $15$ in $b$, uniformly in the torus size. If $b/\log L\to\alpha>0$, then for $\alpha>4/15$ the optimal probability of any error is $L^{4-15\alpha+o(1)}$. If $\alpha<4/15$ it tends to one. The leading comparison makes no transition claim on the equality line.

On the [specified returning history](matching.md), at fixed physical return period $R$ we have $L=R/a$ and $b=(11/(4\pi^2)+o(1))\log(1/a)$. Since $165>16\pi^2$, even the **whole** set of fundamental plaquettes is recovered with optimal error

$$
          a^{\,165/(4\pi^2)-4+o(1)}.                             \tag{3}
$$

A flat center one-form can remain undetermined. The original periodic measure is invariant under these transformations. There is no claim to determine a winding fundamental Wilson line. A second issue is that the projective data themselves are sampled with the induced interacting distribution. Recovery does not independently establish decay under that distribution.

### An equivalent observation using a single spin

For $N\ge2$ let $J_1,J_2,J_3$ be the anti-Hermitian generators of the irreducible spin $j=(N-1)/2$ representation of $SU(2)$, normalized to Casimir $j(j+1)$. In the stated endpoint frames, observing the three transported matrices $U J_i U^*$ is equivalent to observing the projective link. Indeed a unitary commuting with all three is scalar by irreducibility. More quantitatively, for $Q=U^*V$,

$$
  2\left(N-\frac{|\operatorname{tr}Q|^2}{N}\right)
   \le \sum_i\|U J_i U^*-V J_i V^*\|_{\rm F}^2
   \le N(N-1)\left(N-\frac{|\operatorname{tr}Q|^2}{N}\right).
$$

The sum is $\sum_i\|[J_i,Q]\|_{\rm F}^2$. The Clebsch–Gordan decomposition of the matrix space contains spins $0,1,\ldots,N-1$ once each. Removing the scalar leaves Casimirs from $2$ through $N(N-1)$. This is the type $A$ case of the [principal three-dimensional subalgebra](https://doi.org/10.2307/2372999).

For $N=3$ this spin-one subgroup has image $SO(3)$ and the traceless matrices split into a triplet and a quintet. An ordinary block $SU(2)$ instead fixes a line and has a continuous centralizer. The three observations above retain their full matrix values, including the spin-two part. Their law is induced by the parent Wilson theory. The equivalence does not transfer a spectral gap from an independently sampled pure $SU(2)$ theory.

## 2. A local rule using only projective links

Give each positive link an arbitrary lift $s_e$ of the observed projective link. Use its inverse for the reverse link. For positive plaquettes let $s_p$ be the resulting holonomy. For the true lifts $U_e=z_e s_e$, $z_e\in Z_3$, one has $U_p=c_p s_p$, $c=\delta z$. In particular the product of $c_p$ with the incidence signs around any elementary three-cube is one. We call this the closure constraint. It does not impose a flatness condition on $s_p$.

Two plaquettes are adjacent if they bound a common elementary three-cube. Around the requested plaquette $p_0$ take the ball of radius six in this graph. Minimize

$$
                \sum_{p\ \mathrm{in\ ball}} S(d_p s_p)             \tag{4}
$$

over $Z_3$ face labels $d$ satisfying closure on every cube wholly in the ball. Use no other constraints. The true $c$ is feasible. Return $d_{p_0}s_{p_0}$. A change of edge lifts multiplies the comparison labels by the inverse coboundary, preserving all candidate fundamental matrices. On a tie with distinct candidates at the requested face the rule may instead flag an error. This gives a covariant prescription, also with respect to changes of frames at sites. An error is charged even if just one minimizer differs from the true face.

Suppose a minimizing label differs at the root and put $r=d c^{-1}$. On the connected component $D$ of the discrepancy containing $p_0$, revert from $d$ to $c$, leaving the rest untouched. The result satisfies every imposed constraint. All the discrepant faces of a given cube are adjacent, so they are reverted together or not at all. Hence

$$
     \sum_{p\in D} S(U_p)\ \ge\ \sum_{p\in D} S(r_p U_p).           \tag{5}
$$

This avoids a comparison requiring an edit of one plaquette in the original Yang–Mills measure.

For $\omega=e^{2\pi i/3}$ and $U\in SU(3)$,

$$
 -\tfrac32\le\operatorname{ReTr} U\le3,\qquad
 S(U)+S(\omega^{\pm1}U)\ge9/2 .                                   \tag{6}
$$

Indeed, for eigenangles $a_1,a_2,-a_1-a_2$ put $x=\cos((a_1+a_2)/2)$ and $y=\cos((a_1-a_2)/2)$. The real trace $2xy+2x^2-1$ is at least $-3/2$. For the second claim use $1+\omega=-\omega^2$ and the same lower bound on the rotated trace. It follows that

$$
                  \sum_{p\in D}S(U_p)\ge(9/4)|D| .                \tag{7}
$$

In particular seven or more discrepant faces cost more than $15$.

## 3. Which small discrepancies can occur?

If $|D|\le6$, each of its faces lies within graph distance five of $p_0$. Every three-cube touching $D$ is therefore wholly inside the ball. Extend the discrepancy on $D$ alone by the identity. It is a closed two-cochain, since each touching cube saw all its nontrivial faces in this same component. In the dual lattice we have a cycle of at most six elementary squares with nonzero coefficients mod three. The following elementary argument also excludes branching at this size.

Pick one dual face $P$. There must be a second face $Q_i$ along each of its four sides, with the four $Q_i$ distinct because two different squares share at most one side. Each $Q_i$ has a far side, parallel to its side on $P$ and disjoint from $P$. Another chosen square cannot supply this far side. In fact for the opposite side the coordinate intervals lie at opposite edges of $P$ or further out. A square on an adjacent side would have to be coplanar to have an edge parallel to the specified one, in which case those parallel edges touch $P$. Thus all four far sides must belong to a single sixth square. Its axes agree with those of $P$. Its width one in each axis rules out a coplanar outward extension on any side. The four $Q_i$ must all go in the same signed direction orthogonal to $P$. These six faces bound a single dual cube. Closure determines the relative coefficients on its faces.

In the original lattice the six faces thus form the star of one link. Orient them all starting at that link, with the same base point and the same orientation of the link. Then the alternative lifts multiply each of their holonomies by the same $\omega$ or the same $\omega^2$. By complex conjugation we may take $\omega$.

## 4. The action of an ambiguous star

### 4.1. The trace near the symmetry line

For $U\in SU(3)$ write $W=e^{i\pi/3}U$, $t+i s=\operatorname{tr} W$. Thus $\det W=-1$ and

$$
     S(U)=3-\tfrac12 t-\tfrac{\sqrt3}{2}s,\qquad
     S(\omega U)=3-\tfrac12 t+\tfrac{\sqrt3}{2}s .
$$

We will use

$$
                      t\le 1+\tfrac{2}{27}s^2 .                   \tag{8}
$$

Write the eigenvalues of $W$ as $e^{i a_1},e^{i a_2},-e^{-i(a_1+a_2)}$. With $x,y$ defined as for (6),

$$
       t=1+2x(y-x),\qquad s=2\sin((a_1+a_2)/2)(y+x).
$$

If $t>1$, put $z=x/y\in(0,1)$. Then

$$
    \frac{t-1}{s^2}
       =\frac{z(1-z)}{2(1-z^2 y^2)(1+z)^2}
       \le\frac{z}{2(1+z)^3}\le\frac{2}{27}.
$$

The last maximum occurs at $z=1/2$.

### 4.2. The surrounding faces pay for disagreement within the star

Label the $k=6$ incident plaquettes by the two signs of each of the three transverse directions. Two labels $i\sim j$ belong to a common three-cube with the central link precisely when they are not equal or opposite. The graph is the octahedron. Denote the star matrices by $U_i$ and their rotated traces by $t_i+i s_i$. In any of these twelve cubes let $B_{ij}$ be its four faces other than $i,j$. Then

$$
     \|U_i-U_j\|_{\rm F}
         \le \sum_{p\in B_{ij}}\|I-U_p\|_{\rm F} .                 \tag{9}
$$

Indeed, the two detours joining the endpoints of the central link bound the remaining four faces. The relative holonomy is a product of the four face holonomies with conjugations and possible inversions. One can cut the tiled disk along a tree to see this directly. Unitarity gives the inequality. The $48$ surrounding faces are distinct. Each cross-section perpendicular to the link contains one cap per signed pair at each endpoint. Each remaining face is parallel to an incident face and displaced by the other signed direction, which identifies the cube uniquely.

Let $B$ be the set of these surrounding faces. Since $S(U)=\|I-U\|_{\rm F}^2/2$ and $|s_i-s_j|\le\sqrt3\|U_i-U_j\|_{\rm F}$,

$$
  \sum_{p\in B}S(U_p)
     \ge \tfrac18\sum_{i\sim j}\|U_i-U_j\|_{\rm F}^2
     \ge \tfrac1{24}\sum_{i\sim j}(s_i-s_j)^2
     \ge \tfrac{k-2}{24}\sum_i(s_i-\bar s)^2 .                    \tag{10}
$$

Count unordered pairs. The graph is complete with a disjoint matching removed. The complete-graph sum is $k$ times the centered square sum and the removed pairs cost at most twice that sum.

Together (5), (8) and (10) imply

$$
 \begin{split}
 \sum_{p\in D\cup B} S(U_p)
   &\ge \tfrac52 k -\tfrac1{27}\sum_i s_i^2
       +\tfrac{\sqrt3}{2}\Big|\sum_i s_i\Big|
       +\tfrac{k-2}{24}\sum_i(s_i-\bar s)^2\\
   &\ge \tfrac52 k .
 \end{split}                                                       \tag{11}
$$

In the last line use $(k-2)/24\ge1/27$ and $k\bar s^2\le3|\sum s_i|$. The uniform bound is $15$ for $k=6$. Replacing every link by identity except the central link, set to $e^{-i\pi/3}\operatorname{diag}(1,1,-1)$, attains $15$ on both choices of its center phase. The same geometry with $k=4$ on a spatial slice has four surrounding cubes and sixteen different outer faces. Equation (11) then gives $10$.

## 5. A joint action tail on the original torus

For any set $P$ of distinct plaquettes and $b\ge1$ the following estimate keeps the full coefficient of the action,

$$
       E_{\mu_b}\exp\left(b\sum_{p\in P}S(U_p)\right)
                \le (C b)^{C |P|}.                                \tag{12}
$$

Apply the through-site chessboard inequality to the closed elementary four-cells. For a face in $P$ assign a factor $\exp(b S(U_p)/4)$ to **each** of the four cells containing the face. The product is the full insertion in (12). A reflected cell may share links and faces with its copies. The sum of the shares at any one face in the fully replicated product is at most one. This sharing is why putting one full factor in a single cell would be unsafe.

For detail, a reflection in two opposite site planes fixes both boundary link arrays and exchanges two independent halves with reflected conditional laws. The resulting bilinear pairing is positive by conditional expectation even for functions using the closed faces. For a finite list of cell factors, normalize each by the $L^4$-th root of the expectation of the product of its reflected copies on every cell. Faces are mapped by reflection, with adjoints on reversed links, leaving the action unchanged. For positive factors all roots are positive. Take the maximal normalized expectation over assignments of list members to the $L^4$ cells, using the alternating reflection convention for each cell. At a maximizer, Cauchy between two halves implies that each assignment formed by reflecting a half onto the other half also maximizes. Along one coordinate take an assignment with the longest run of identical slices of labels. If the run contains at least a half-period, reflecting that half makes this coordinate constant. Otherwise reflect at the end of the run retaining the half with the run, at least doubling it. Apply successively in the other coordinates, preserving previous constancies. The constant assignment has normalized expectation one. This proves the replication bound.

Each nontrivial replicated numerator is at most one by (12)'s coefficient allocation and the sign of the original action. In the denominator restrict every link to a ball of radius $b^{-1/2}$ at identity. The Haar volume per link is at least $c b^{-4}$ by smooth coordinates and the action per face is at most $C/b$ by the Frobenius triangle bound. Thus $Z_b\ge(C b)^{-C L^4}$. The chessboard root costs only a polynomial in $b$ per nonconstant cell and there are at most $4|P|$ such cells. This gives (12). The constants are independent of $L$, and changing them covers $0\le b\le1$ with $1+b$ in place of $b$.

In the radius-six estimator every error forces action at least $15$ somewhere in its fixed support in the sense that the **sum** of the actions there is at least $15$. This follows from (7) for a large component and (11) for a star, since the four other faces of any touching cube are in the ball. Markov's inequality with (12) proves the upper bound per root and a union bound over $6L^4$ roots gives (1). The same proof estimates the probability of a set of simultaneous separated errors by the number of disjoint neighborhoods in it. The estimate concerns an ordinary Wilson average. Imposing a rare exterior and asserting the same bound uniformly in that exterior would require a separate argument.

## 6. The matching lower bound

Fix one positive link and reveal every other true link. Write $T$ for the sum of its six staple matrices in the orientation for which its conditional log weight is $b\operatorname{ReTr}(U T)$ plus a constant. For every $T$ put

$$
     M=\max_U\operatorname{ReTr}(U T),\qquad C=U_* T,\qquad
                   \operatorname{ReTr} C=M
$$

at a maximizer. Then $0\le M\le18$ by Haar averaging and unitarity. At a maximum, the skew part of $C$ is orthogonal to every traceless skew matrix, hence $C=H+i\kappa I$ with $H$ Hermitian. By (6), $\operatorname{ReTr}(\omega^{\pm1} C)\ge-9$, giving

$$
        \sqrt3\,|\operatorname{ImTr} C|=3\sqrt3|\kappa|\le18-M .
$$

Choose a rank-one orthogonal projector $P$ with $\operatorname{tr}(P H)=M/3$, for instance on the equally weighted sum of eigenvectors in an orthonormal eigenbasis. Set

$$
       V=e^{-i\pi/3}(I-2P)\in SU(3),\qquad U_0=V U_* .
$$

Since $\operatorname{tr}((I-2P)C)=M/3+i\kappa$,

$$
  \min\{\operatorname{ReTr}(U_0T),\operatorname{ReTr}(\omega U_0T)\}
        = M/6-\sqrt3|\kappa|/2
        \ge M-15 .                                                \tag{13}
$$

Indeed the loss from $M$ is at most $5M/6+(18-M)/6\le15$.

On a small ball of radius $c/(1+b)$ around $U_0$ and its $\omega$-translate, the two log weights at corresponding points are at least $b(M-15)-C$ by a uniform derivative bound. The balls are disjoint and have Haar volume at least $c'(1+b)^{-8}$. The one-link conditional partition integral is at most $e^{bM}$. On corresponding points the projective observations coincide while every incident fundamental plaquette matrix differs. Even allowing every other raw link and the unknown link's adjoint as data, each pair contributes at least the smaller of the two weights to the error. This gives

$$
      c'(1+b)^{-8}e^{-15b}                                         \tag{14}
$$

as a uniform lower bound after adjusting the constant. This is already a single-root converse.

Take a set of at least $c L^4$ links with disjoint stars, for instance one orientation with well-separated base sites. Supply every other raw link. Conditional on the supplied data these variables are independent because no plaquette uses two of them. Their projective readings are separate observations. Select one plaquette from each star. Given the revealed links and all projective observations the posterior factorizes, and the optimal probability of returning all these fundamental matrices is the product of the largest conditional probabilities on their respective three-point fibers. On averaging back over the projective observations the success probabilities still multiply at fixed revealed links. Each is at most one minus (14). Removing the extra observations can only decrease success, proving (2).

## 7. A single spatial slice suffices for its own plaquettes

The space-time rule in §2 reads temporal links. A separate conclusion for the transfer needs only the simultaneous **spatial** projective links of one layer sampled from the original four-torus. Apply (4) using radius five in the three-dimensional plaquette graph of that layer alone. Then

$$
     \Pr\{\text{any spatial plaquette on this layer is wrong}\}
                 \le C L^3 (1+b)^C e^{-49b/4}.                    \tag{15}
$$

In particular this probability vanishes on the specified trajectory since $49\cdot11/(16\pi^2)>3$.

Indeed (5)–(7) are unchanged. Six or more faces cost at least $27/2$. For a component of size at most five every touching spatial cube is checked. In the dual three-dimensional lattice the support is a connected edge graph of minimum degree at least two by closure. It contains a cycle, hence a square for at most five edges on the local cubic lattice. A fifth edge cannot join two of its vertices since there is no chord, and a new endpoint of degree one is forbidden. Thus we have exactly the $k=4$ case in (11). The four star faces have total action at least nine and with their sixteen spatial neighbors cost at least ten.

Use also the temporal cubes immediately above the four faces. Among their side faces the only repeated one is the temporal plaquette containing the common star link. Call its action $S_*$ and denote the other four new actions for the cube above $p$ by $S_{p,j}$. Applying the triangle bound to its five faces other than $p$ followed by weighted Cauchy gives

$$
    S(U_p)\le\left(\sqrt{S_*}+\sum_{j=1}^4\sqrt{S_{p,j}}\right)^2
            \le 8\left(S_*/4+\sum_{j=1}^4 S_{p,j}\right).
$$

Summing over the four faces charges the shared action once. The sixteen other faces are distinct. Repeat below the layer with a disjoint list. The total additional cost is at least one quarter of the star action, hence at least $9/4$. The joint cost of $49/4$ on this fixed neighborhood proves (15) by (12) and a union bound over $3L^3$ faces. The temporal neighbors are used only in the probability estimate. The observation rule is intrinsic to the single spatial layer. One could use radius four with exponent $45/4$ by treating a possible fifth face at the boundary with (7). No matching lower exponent is asserted for (15).

## 8. Which measurements descend to projective data?

On the event that the simultaneous plaquette rule is right, choose any set of link lifts giving the returned plaquettes, for example by solving the finite coboundary problem relative to the initial section. If the returned assignment is inconsistent, use any default output. Two solutions differ by a closed $Z_3$ one-cochain. On a torus this is a center-valued site gauge times one flat holonomy per direction. Indeed on a cut-open box parallel transport in the center is path independent by plaquette closure. The mismatch on opposite faces gives one constant per period and can be represented by multiplying the wrapping links in that direction. This also proves the local claim on a contractible patch with no holonomy data.

Let $X$ be the raw spatial layer in the ordinary torus and $Y=(\operatorname{Ad} U_e)_{e\subset X}$. Suppose $F$ is invariant under both spatial site gauges and the three flat center transformations. For $\|F\|_\infty\le B$, writing $\varepsilon_L$ for the right side of (15) capped at one, we have

$$
      E|F(X)-E[F(X)\mid Y]|^2\le4 B^2\varepsilon_L .              \tag{16}
$$

This holds for the whole algebra of bounded neutral measurements simultaneously in the sense that the same reconstruction rule works for every such $F$. For a family uniformly approximable in $L^2$ by uniformly bounded neutral readings, first apply (16) to the approximants and use projection contractivity, then remove the bounded approximation. A uniform $L^p$ bound for $p>2$ instead gives squared error at most $C_p\|F\|_p^2\varepsilon_L^{1-2/p}$ by clipping. The statements apply to a fixed finite collection of layers with separate neutrality on each, by summing their error probabilities. They do not apply without further work to a pair invariant only under a common center transformation.

In particular let $C$ denote projection onto $X$, and $C_{\rm pr}$ projection onto $Y$. For a gauge-invariant, center-neutral bounded preparation $B$ of a fixed separated stress state, $CB$ is neutral on the spatial slice. Center twists on a spatial sheet can be made consistently at all times and leave both the full measure and $B$ invariant. Conditional expectation is equivariant. Thus

$$
     \|CB-C_{\rm pr}B\|_2^2\le4\|B\|_\infty^2\varepsilon_L .
                                                                    \tag{17}
$$

Under [one slice](one-slice.md) and its matching hypotheses, use bounded representatives first. On the common extraction take the mesh limit at fixed physical size, then the large-volume limit, then the matched norm approximation. A stress state reached in that way, and any fixed finite translated Gram of such predictions, can therefore be measured using one **projective** spatial slice. For the physical observable one must use bounded approximation in the norm justified by the one-slice argument. Equation (16) gives no bare equal-time bound on a literal stress multiplied by a diverging power of the cutoff.

The true fundamental configuration keeps independent flat center uncertainty on the periodic torus even given the full projective history. For example multiply every link crossing one coordinate seam by $\omega$. All plaquettes and all projective links are fixed. Every winding loop of charge one acquires $\omega$. Therefore the three possibilities for that loop's lift have equal posterior probabilities, as matrices in a fixed frame. This explains the necessity of the restriction in (16).

## 9. Why one spatial layer differs from the array at all times

The exponent $15$ is sharp for the space-time observation. It need not be paid when only spatial projective links are measured. In fact give all the spatial projective links at **every** time to one common estimator, withholding the temporal links. On the specified trajectory the probability of getting all the fundamental spatial plaquettes right then tends to zero. This statement concerns exact recovery of a growing microscopic array. Equation (15) still applies to any fixed number of slices in the ordered limits.

### A less expensive pair

Choose one spatial bond $e=pq$ at time zero with the four vertical links at $p,q$ immediately above and below it. Put all other nearby links equal to identity for this construction. Define

$$
     D(u)=\operatorname{diag}(e^{-iu},e^{-iu},e^{2iu}),\qquad
     s(u)=3-2\cos u-\cos(2u) .
$$

Give the spatial bond value $D(\pi/3)$. Set the upward links at $p,q$ from time zero to time one to $D(t),D(-t)$ respectively, and the upward links at $p,q$ from time minus one to zero to $D(-t),D(t)$. The paired configuration is the complex conjugate. Its changed spatial link is exactly $\omega D(\pi/3)$ and therefore has the same projective image. Its other changed links are temporal and unobserved. The two configurations have equal action on all the affected plaquettes taken together,

$$
            A(t)=10+2s(\pi/3-2t)+20s(t).                          \tag{18}
$$

There are four spatial plaquettes with cost $5/2$ each. In each of two time steps the central temporal plaquette has angle $\pm(\pi/3-2t)$ and the ten other temporal plaquettes have angle $\pm t$.

Use $t=\sqrt3/17<\pi/24$. Since $s(t)\le3t^2$, $s'(\pi/3)=2\sqrt3$ and $s''(u)=2\cos u+4\cos(2u)\le2$ on $[\pi/4,\pi/3]$, Taylor's theorem gives

$$
     A(t)\le 15-8\sqrt3\,t+68t^2
             =\frac{243}{17}<\frac{16\pi^2}{11} .                 \tag{19}
$$

This inequality uses the two extra endpoint rotations in **both** time directions. A claim of sharpness for the smaller observation based only on shifting a single spatial link would miss these possibilities.

### From the trial pair to a probability bound

Pack at least $cL^4$ such five-link blocks with mutually disjoint, fixed-size, nonwrapping box neighborhoods. The box for each block contains every incident plaquette. Reveal all the true links except the selected five per block. The conditional law is a product over the blocks. In each block the remaining projective observation is just the spatial link modulo center. Call the revealed links of its neighborhood good if some choice of site gauges puts them all within $\eta$ of identity.

For every fixed $\eta>0$ the probability that a given block is not good tends to zero as $b\to\infty$, uniformly in $L$. In fact, if all plaquettes of the full fixed-size box are sufficiently close to identity, put a spanning tree of the box at identity by a site gauge. Each other link is then a loop made from a bounded number of conjugated plaquettes in the box. Such a bound exists by simple connectivity of this fixed cubical complex. The event that a required plaquette is far follows the tail bound (12). The criterion of goodness concerns only the revealed links, even though its high probability was proved by considering the full box. By Markov, the probability of fewer than half good blocks tends to zero, with no independence assumption on the revealed field.

Fix $A$ strictly between $243/17$ and $16\pi^2/11$. For every good block choose the gauges in the definition and insert two small product neighborhoods of the trial pair. By continuity on a fixed compact space, the two affected actions are at most $A$ with a common choice of sufficiently small $\eta$ and fixed neighborhood sizes. Choose disjoint balls for the two spatial link values. Pair the neighborhoods by multiplying the spatial link by $\omega$ and translating each temporal link from its trial value to its conjugate by a fixed group multiplication. This preserves Haar measure and gives the identical observed symbol. The target spatial face through the central link differs by a nontrivial scalar. The integral of the smaller density is at least $c_A e^{-b A}$ since the conditional partition function, using only affected plaquettes, is at most one. This statement is independent of the gauges used to obtain it.

As in §6, posterior success probabilities for one specified spatial plaquette per block multiply given the revealed field after averaging the residual spatial observations. Even with the extra information the success probability for all these plaquettes is at most

$$
      o(1)+\exp(-c_A' L^4 e^{-b A})\ \longrightarrow\ 0             \tag{20}
$$

on the returning trajectory. This gives a strict distinction between exact reconstruction of each of finitely many layers, all spatial layers simultaneously, and the full four-dimensional experiment with temporal links observed projectively as well.

## 10. Comparison across ranks

The natural analogue of the sharp four-dimensional exponent works at $N=2,4,5$ as well. In this section set $S(U)=N-\operatorname{ReTr}U$, $z=e^{2\pi i/N}$ and $b=\beta/N$. Use a separate pure theory at each rank. None of the following comparisons derives the dynamical scale or the gap at the next rank. For a common notation put

$$
     \alpha_N=\pi/N,\qquad c_N=N\sin^2\alpha_N,\qquad
     d_N=6\left[N-(N-2)\cos\alpha_N\right] .
$$

Then the optimal probability $p_{N,L}(b)$ of at least one error in recovering all fundamental plaquette matrices from the projective links satisfies, for $2\le N\le5$,

$$
  1-\exp[-c L^4 (1+b)^{-(N^2-1)} e^{-b d_N}]
        \le p_{N,L}(b)
        \le C L^4 (1+b)^C e^{-b d_N}.                            \tag{21}
$$

Constants may depend on $N$. The lower bound holds for every $N\ge2$. For $N>5$ the upper bound with $6c_N$ in place of $d_N$ suffices for the scale comparison below. The elementary general rank cost and winding argument for the lower bound come from a parallel Codex derivation. We improve the upper exponent at ranks four and five using the trace boundary and the next possible component size.

### 10.1. The first two component sizes

Use the same local prescription with radius nine and impose the constraints in $Z_N$. For any nonidentity shift $z^j$ with $0<|j|\le N/2$,

$$
        \tfrac12\big(S(U)+S(z^j U)\big)\ge c_N .                   \tag{22}
$$

Indeed when $j$ is even the lower bound is $N(1-\cos(j\pi/N))\ge2c_N$. When $j$ is odd, $e^{i j\pi/N}U$ has determinant $-1$. Its real trace is at most $N\cos(\pi/N)$. At a maximum all eigenangle sines coincide. If the two cosine branches are present, the sum is at most $N-2\le N\cos(\pi/N)$. For the last inequality one may use concavity of cosine on the first quadrant. If only one value occurs, the assertion follows from the determinant. This proves (22). For $|j|\ge2$ the stronger $2c_N$ follows already by bounding the real trace by $N$.

Suppose a connected discrepant component containing the root has at most nine faces. It is an interior closed cochain. In the dual description it is a finite two-cycle of unit squares, and it lies in an elementary four-cube. To see the last statement, slice by a coordinate hyperplane at a half-integer through the support. The crossing squares give a nonempty one-cycle on the perpendicular cubic lattice. Closure is exactly the vanishing boundary at the crossed edges. Thus there are at least four crossing squares per occupied interval. Two occupied intervals in one direction would require at least eight such faces and at least one further face in each of the two extremal planes, by closure at the outermost edges. This would give at least ten. Hence the width of the support in each direction is at most one. A component of this size lifts to the cover for sufficiently large $L$.

Its two-cycle is in the boundary of this four-cube and is the boundary of a linear combination of the eight oriented cubic facets, since the four-cube is contractible. The orientations are induced by that of the four-cube. The support size is the number of neighboring facets with unequal coefficients, because each two-face belongs to two facets with opposite incidences. The adjacency graph is the complete graph on eight vertices with four opposite pairs removed. If a level set of coefficients has size $2\le l\le4$, it has at least $l(8-l)-l\ge10$ crossing edges. If exactly one coefficient is different the support is a six-face star. Otherwise we can either choose a level set or a union of level sets of size two through four, or there is no disagreement. In particular a nontrivial component with at most nine faces is a star.

For $N=2$ the pair cost is $2$ per face. For $N=3,4,5$ we have $10c_N>d_N$. For $N=4$ the two values are $20$ and $24-6\sqrt2$. For $N=5$ use $\cos(\pi/5)=(1+\sqrt5)/4$. Thus with (22) the only remaining case is a six-face star of shift $z$ or $z^{-1}$. On it the sign of the shift is common after orientation along its bond. The larger shifts require at least $12c_N>d_N$.

### 10.2. A determinant minus one inequality at ranks three through five

Let $W$ be unitary with determinant $-1$, $t+i s=\operatorname{tr}W$, $3\le N\le5$. Put $\alpha=\pi/N$, $u=\cos\alpha$. Then

$$
          t\le N-2+A_N s^2,\qquad
          A_N=\frac{N u-(N-2)}{N^2(1-u^2)} .                     \tag{23}
$$

This gives $2/27$ at $N=3$. Here is an elementary trace-domain proof.

Maximize $t-A_N s^2$ in the eigenangles, with their sum fixed modulo $2\pi$. At a maximum all angles $\theta_j$ have common $\sin\theta_j+2A_N s\cos\theta_j$. There are at most two branches. If only one occurs, then all eigenvalues agree, say with real part $x$. We have $x\le u$, and $N x-A_N N^2(1-x^2)$ is convex on $[-1,u]$. Its maximum there is $N-2$.

For distinct branches the quantities $\cos\theta_j-2A_N s\sin\theta_j$ have opposite signs of equal magnitude, and the negative one can occur at most once. Indeed move two equal angles with opposite velocities. The first variation of $s$ vanishes and the second derivative of the objective would then be strictly positive if this sign were negative. Thus $n=N-1$ eigenvalues equal $e^{i\theta}$, and the last equals $-e^{-i n\theta}$. By complex conjugation take $0\le\theta\le\pi$. At this point

$$
         t=n\cos\theta-\cos(n\theta),\qquad
         s=n\sin\theta+\sin(n\theta).
$$

It suffices to treat $t>N-2$. Then $\cos\theta>(N-3)/(N-1)$, so $(N-2)\theta/2<\pi/2$ for the three stated ranks. Equality of the two stationary equations implies

$$
      2 A_N s=\tan((N-2)\theta/2)
$$

unless $\cos(N\theta/2)=0$, which would make the eigenvalues identical. Positivity on the repeated branch gives

$$
        \cos\theta-2 A_N s\sin\theta
              =\frac{\cos(N\theta/2)}{\cos((N-2)\theta/2)}>0 .
$$

Consequently $\theta<\alpha$. Here we used the same bound on $\theta$ to exclude a further positive cosine interval.

For $0<\theta<\alpha$, $s$ is increasing and

$$
         \frac{dt}{d(s^2)}
             =\frac{\tan((N-2)\theta/2)}{2s}
$$

is increasing. Indeed $\tan((N-2)\theta/2)/\theta$ increases whereas $s/\theta$ decreases, by the elementary monotonicity of $\sin r/r$ for $0<r<\pi$. Thus $t$ as a function of $s^2$ lies below its chord from $\theta=0$ to $\theta=\alpha$. This chord is precisely $N-2+A_N s^2$, proving (23).

For the six faces set $W_i=e^{i\alpha} U_i$ and $t_i+i s_i=\operatorname{tr} W_i$, choosing orientation or complex conjugation so that the shift is $z$. The total true action on the star and the $48$ surrounding faces is at least

$$
     d_N-u A_N\sum_i s_i^2 +\sin\alpha\left|\sum_i s_i\right|
               +\frac1{2N}\sum_i(s_i-\bar s)^2 .                  \tag{24}
$$

This repeats (10) with trace Cauchy constant $\sqrt N$ and uses (23) in the two competing star actions. The final coefficient dominates $u A_N$ at the three ranks. In fact $2Nu A_N\le1$ is equivalent to $3Nu^2-2(N-2)u-N\le0$. Use $u=1/2,1/\sqrt2,(1+\sqrt5)/4$ respectively. At $N=5$ this polynomial reduces to $(6u-5)/4<0$. Also $6\bar s^2\le N|\sum_i s_i|$ and $\sin\alpha\ge1/2$. Hence (24) is at least $d_N$. As the cost estimate (12) works with the dimension of $SU(N)$ in the Haar-ball power, this completes the upper bound.

### 10.3. Uniform converse and rank dependence

In the proof of (13) use the $SU(N)$ maximum $M\le6N$ and the same stationarity relation $C=H+i\kappa I$. In a Fourier change of an eigenbasis of $H$, every diagonal entry of $C$ is $q=M/N+i\kappa$. For $N>2$ choose in this basis

$$
      V(t)=e^{-i\alpha}\operatorname{diag}
                  (e^{it} I_{N-1},-e^{-i(N-1)t}) .
$$

The complex number $e^{i\alpha}\operatorname{tr}V(t)=e^{it}(N-1-e^{-iNt})$ winds once about the origin and has modulus at least $N-2$. If $q\ne0$, choose its phase to cancel the phase of $q$. The two scores at $V(t)U_*$ and $zV(t)U_*$ are then both at least $(N-2)u M/N$. If $q=0$ the two scores are zero. The loss is at most $d_N$. At $N=2$ choose a trace zero rotation, making both scores zero. The same small-ball and disjoint-star argument proves the lower half of (21).

If each rank has the conventional leading pure-gauge slope $b=(11N/(12\pi^2)+o(1))\log L$ in this trace normalization, which is an input for this comparison, then

$$
   \frac{11N}{12\pi^2}\times
   \begin{cases}
     12 & N=2,\\
     15 & N=3,\\
     6c_N & N\ge4
   \end{cases}
   \quad=\quad
   \begin{cases}
      22/\pi^2 & N=2,\\
      165/(4\pi^2)& N=3,\\
      11N^2\sin^2(\pi/N)/(2\pi^2)&N\ge4 .
   \end{cases}                                                     \tag{25}
$$

The last expression increases with $N$ and starts at $44/\pi^2>4$. Thus at fixed physical return size every rank $N\ge3$ has simultaneous recovery on the four-torus. At rank two the exponent lies strictly between two and three. The packing proof works on a fixed positive fraction of any prescribed set of distinct target faces by bounded incidence. Even with **all** the space-time projective symbols supplied, recovery on an entire spatial layer then fails with probability tending to one. Any prescribed $O(L^2)$ faces, such as a spanning surface, are recoverable with probability tending to one using their four-dimensional neighborhoods. This difference across ranks concerns the information in the covering projection. It is not a gap of the four-dimensional transfer.

## 11. A finite-range action on the actual projective links

At $SU(2)$ exact all-face recovery fails. This does not prevent recovering the **partition integral** to vanishing relative error. Residual choices can be summed in disconnected components of bounded diameter. The following construction works at every rank above, with a bound on the absolute logarithmic cost, even at rank two. It uses no observed center signs or fundamental links.

Use the same through-site argument on rectangles, applying it successively in the four axes, with root the reciprocal of the total cell count. Let the four side lengths $L_i$ be even, all large compared to the fixed construction, and $V=\prod_i L_i$ the number of sites. Each positive link is observed in $PSU(N)$, with projective field $A$ and arbitrary lifts $s_e(A_e)$. Use additive cochains in $Z_N$ for center factors, using one orientation per cell. For a face cochain $v$ define

$$
     S_p(A,v)=N-\operatorname{ReTr}(z^{v_p}s_p),\qquad
     S_D(A,v)=\sum_{p\in D}S_p(A,v),\qquad z=e^{2\pi i/N}.
$$

Here $s_p$ is the ordered plaquette of the chosen edge lifts. Let $B$ be the six periods of a closed center two-cochain, represented also by a fixed cocycle with these periods. The twisted positive Wilson integral $Z_B$ uses $z^{B_p}U_p$. It has the exact expansion

$$
   Z_B=N^{-3V+3}\int \sum_{\substack{d v=0\\ {[v]}=B}}
                e^{-b S_{\rm all}(A,v)}\,d A .                    \tag{26}
$$

Indeed Haar probability disintegrates into product projective Haar and uniform link phases $a$. The corrected face labels are $v=B+da$. For each admissible $v$ the lifts form a coset of the closed one-cochains. There are $N^{V-1}$ site coboundaries and $N^4$ flat holonomies, as seen by integrating on a cut-open box. Relative to $N^{4V}$ link-phase assignments this gives the factor in (26). The six coordinate two-torus evaluations classify $H^2(T^4;\mathbb Z_N)$, also at composite $N$, by the integral torus cohomology and reduction. Changing the edge lifts translates $v$ by a coboundary and changes none of the terms.

### 11.1. Determining the sites of the remaining choices

Put $K=12 c_N$, where $c_N=N\sin^2(\pi/N)$. On every ball $\mathcal B_p$ of radius $60$ in face adjacency retain the possible values at $p$ of assignments satisfying

$$
      d w=0\text{ on all cubes contained in }\mathcal B_p,\qquad
                   S_{\mathcal B_p}(A,w)<K.                        \tag{27}
$$

Call the resulting set $E_p(A)$. The constant radius leaves ample room for the following argument. Each test is a finite sum or search on $Z_N$ of size independent of $b$ and $V$.

For the proof first suppose a true closed $v$ has $S_{\mathcal B_p}(A,v)<K$ at **every** $p$. Then $v_p\in E_p(A)$. Call $p$ ambiguous if $|E_p(A)|\ge2$. For such a root choose an assignment $w^{(p)}$ satisfying (27) which differs there from $v$. By (22) the total number of its discrepancies from $v$ in this ball is strictly less than $K/c_N=12$. Let $D_p$ be the component containing $p$. It lies within distance ten, and has at least six faces since it is closed in the interior.

Two ambiguous roots cannot be at graph distance $21$. Suppose $p,q$ were such a pair. Their chosen components are disjoint by the radius-ten bound. Both components belong to both balls. A discrepancy of $w^{(p)}$ on $D_q$ would lie in a second component entirely inside the first ball, since it comes within distance $31$ of $p$ and contains at most eleven faces. That second component would also have at least six faces, impossible. The same applies with the two roots interchanged. On $D_p\cup D_q$ the two witnesses therefore differ on at least twelve faces. By (22) the sum of their two actions restricted to this union is at least $24 c_N$, whereas each action is less than $12 c_N$ by (27). This is a contradiction.

Consequently any connected component of ambiguous faces has diameter at most $20$ in the ambient graph. A path from one root to a face further than this would have to pass the forbidden shell. The argument bounds ambiguity among *possible* local lifts. A typical field at rank two need not have an empty ambiguous set.

### 11.2. The local positive weight

Now use arbitrary input $A$ without assuming the existence of the preceding true field.

* Set the weight to zero if any $E_p$ is empty or two ambiguous faces are at distance $21$. This test has fixed range even for a large array of ambiguous faces.
* On every face with a unique feasible label use that value. Enforce closure on every cube which contains no ambiguous face.
* For each connected component $D$ of the ambiguous faces, sum over all assignments on its faces with $v_p\in E_p(A)$, enforcing closure on the cubes which meet $D$. Such a cube touches no other component. Put

$$
     W_D(A)=\sum_{\text{these choices}} e^{-b S_D(A,v)} .           \tag{28}
$$

An empty sum sets the weight to zero. Multiply these factors and the Wilson factors on the uniquely labeled faces. Denote the result by $W(A)$.

On the surviving inputs this is a finite-range product on $PSU(N)$ links alone. To see the precise locality, the component of a specified face is resolved by the radius-$21$ membership tests once the first rejection rule has been imposed. One may distribute $W_D^{1/|D|}$ on each of its faces. To define the corresponding local functions even at rejected inputs, use any default there when the local search reaches the forbidden shell. To evaluate the membership tests themselves requires only (27) at each of these neighbors. Thus a radius of $100$ in plaquette adjacency, including the links of the listed faces, suffices. The resulting weight may vanish. No smoothness or new reflection positivity is asserted.

Any two allowed global assignments differ on each such component by a closed cochain supported in a uniformly bounded set, since all cubes meeting that component were checked. It has zero periods. For each of the six coordinate planes one can translate its two-torus representative so that it misses the component. Thus the assignments have one common class $\mathcal B(A)$, computed for instance by choosing one allowed assignment per component. This class is well defined even when the number of ambiguous faces diverges. Changing the link section or the endpoint gauge frames translates all assignments by a coboundary and conjugates holonomies. Hence $W$ and $\mathcal B$ are independent of the chosen lifts and gauge invariant. Define

$$
       \mathcal W_B=\int W(A)\mathbf 1_{\mathcal B(A)=B}\,dA.
$$

This integral still has the six global period tests. Omitting them gives the **sum over twists**. A pair of constant commuting projective transports around a torus can have lifts commuting only up to the center, so local closure alone would not select the untwisted sector.

### 11.3. Absolute normalization and bounded observations

For the unmodified untwisted Wilson law,

$$
        0\le 1-\frac{N^{-3V+3}\mathcal W_0}{Z_0}
          \le C_N V (1+b)^{C_N'} e^{-12 b c_N}=:\epsilon.          \tag{29}
$$

In fact the integrand in (28) summed with the forced faces is a subsum of the exact expansion (26). By §11.1 it contains every term for which the lifted field has all ball actions less than $K$. A union bound with (12) proves (29), since the size of the balls is fixed. The same proof gives the total variation bound $\epsilon$ between the actual projective marginal and its normalized approximation when $\epsilon<1$. After drawing the projective symbols with weight $W$ in sector zero, one can also draw the independent component assignments in (28) and then draw a uniform solution for the link phases. This recovers the full original law up to the same total variation error. It includes the flat label randomness at its correct multiplicity.

In particular the error in the **logarithm of the full partition integral** is bounded by $-\log(1-\epsilon)$ after accounting for the explicit Haar factor. At fixed physical return size with the slopes in §10,

$$
           12c_N\frac{11N}{12\pi^2}
                   \ge\frac{44}{\pi^2}>4 .
$$

Thus the absolute error tends to zero with $a$ even at $N=2$. This uses the a priori action cutoff in (27) and a sum on every ambiguous component. Simply discarding the residual choices would be incompatible with (21) at rank two.

All twists obey an absolute version of (29),

$$
         0\le Z_B-N^{-3V+3}\mathcal W_B\le\epsilon Z_0 .           \tag{30}
$$

We use a local deletion argument. For completeness let $Z_B(D)$ remove the action on a fixed plaquette set $D$ fitting in a strict half-period on each axis. A single ball suffices. Regard one coordinate as time. By a center change of variables, twists involving this axis can be placed at the temporal join away from $D$. The other twists are static magnetic sheets. They modify the spatial factors identically in all layers. Splitting at opposite site planes away from $D$ gives the inner product of the two arc integrals, one containing the deletion, the other empty, with a unitary center translation on a seam. Apply Cauchy. The deletion-free factor squared is the partition function with these temporal twists removed. The other squared factor repeats the marked half with its mirror and also has no such temporal twists. The remaining magnetic sheets are unchanged by this reflection. The reflected list is disjoint from the original because the deleted closed faces lie strictly inside the open half. This argument also applies with no deletions at all.

Repeat in the other three coordinates. Each reflected list still fits within the required open half in every new coordinate. The deleted local integral is bounded by the geometric average of untwisted partition integrals with at most $16|D|$ marked plaquettes. After division by $Z_0$, (12) bounds each such ratio by a fixed polynomial in $1+b$. In particular $Z_B\le Z_0$ when the list is empty. The integral of the event that the corrected action in $D$ reaches $K$ is at most $e^{-bK}Z_B(D)$. This proves (30), with a harmless change of constants, by the same union bound. There is no relative estimate on an individually suppressed twist.

### 11.4. Where the multiplicity enters the physical test

Use the same shot on all comparison tori. In the following ratios $T$ and $2T$ refer to the temporal circumference with spatial sides unchanged. Write $Z_{\rm u}$ for the untwisted integral (the $Z_0$ of (29)) and use $\mathcal W_{\rm u}$ for the corresponding projective integral. Then

$$
     \frac{Z_{\rm u}(2T)}{Z_{\rm u}(T)^2}
       =N^{-3}\frac{\mathcal W_{\rm u}(2T)}
                      {\mathcal W_{\rm u}(T)^2}(1+O_N(\epsilon)).
                                                                    \tag{31}
$$

Here and below $\epsilon$ denotes the larger bound on the two volumes and is sufficiently small. The factor $N^{-3}$ remains because the explicit $+3$ in the exponent in (26) occurs once per connected four-torus. The term proportional to the volume cancels.

For the projected tests use [neutral bridge §§1–3](neutral-bridge.md). Write $k$ for the three temporal periods and $m$ for the three spatial ones, in the convention of that argument. Introduce the positive neutral trace $\mathcal N$ in magnetic sector zero and the matched trace $\mathcal M_p$,

$$
  \mathcal N=N^{-3}\sum_k Z_{k,0},\qquad
  \mathcal M_p=N^{-3}\sum_{k,m} z^{p k\cdot m} Z_{k,m}.
$$

Positivity of electric characters here means positivity of the **projected traces**. With the temporal join convention $Z_{k,m}=\sum_e z^{e\cdot k} Z_{m,e}^{\rm el}$ one has
$\mathcal M_p=\sum_m Z^{\rm el}_{m,-pm}\ge\mathcal N\ge N^{-3} Z_{\rm u}$. The first inequality uses the positive transfer in each magnetic sector, while the second follows directly from the positive plaquette integrals. Now use the locally computed weight of §11.2. Define

$$
     \mathcal W_{\rm n}=\int W(A)\mathbf 1_{m(A)=0}\,dA,\qquad
     \mathcal W_p^{\rm m}=\int W(A)z^{p k(A)\cdot m(A)}\,dA.
$$

After the Fourier normalization the constant Haar factor in (31) disappears. From (30), for either $(\mathcal Z,\mathcal W)=(\mathcal N,\mathcal W_{\rm n})$ or $(\mathcal M_p,\mathcal W_p^{\rm m})$ one has

$$
  \mathcal Z(T)=N^{-3V}\mathcal W(T)(1+O_N(\epsilon)),\qquad
  \frac{\mathcal Z(2T)}{\mathcal Z(T)^2}
     =\frac{\mathcal W(2T)}{\mathcal W(T)^2}(1+O_N(\epsilon)).        \tag{32}
$$

This compares whole thermal traces. No independently guessed vacuum counterterm or assumption on a Perron eigenfunction is used.

In the second comparison, when $N$ is odd, even the phase can be computed as a product of local factors. Choose one allowed assignment $v$ on each component by a local deterministic rule and retain the forced labels. Use an ordinary cubical cup product, obtained by tensoring the interval diagonal $[0]\otimes[0,1]+[0,1]\otimes[1]$ with the graded shuffles and the vertex diagonal. This uses only faces of each individual cell. In $H^*(T^4;\mathbb Z_N)$, the exterior algebra on the four coordinate classes, with the time factor first,

$$
        \langle v\smile v,[T^4]\rangle=2 k\cdot m\pmod N.
$$

Evaluation follows by multiplying the six coefficients in this basis. Since two is invertible, use half this value in the exponent. This product is independent of every local choice of representative. The six period measurements can instead be used directly at any rank.

For $SU(3)$ and $p=\pm1$ the left-hand ratio of (32) is the matched purity of the actual Wilson theory. The fixed-box sufficient condition in the cited proof is that the ordered lower limit of one minus this ratio be at most $1/20$ on a box of some fixed physical size. We have removed the center summation from that test up to a local calculation and a vanishing error. We have not proved the required bound on the resulting interacting projective fields.

## 12. Arbitrary powers and local insertions

We can improve the error of §11 to **any prescribed inverse power of the cutoff**, retaining a finite range for each prescription. At high precision the direct test (27) can mark too many faces. Instead sum locally the changes whose Boltzmann factors can be large. For the remaining factors we estimate local conditional probabilities with a uniform error.

Fix an integer $r\ge 12$ and use the notations of §11. The native range will depend on $r$ and the rank. On all sufficiently large even tori and for $b$ sufficiently large there is a nonnegative gauge-invariant finite-range weight $W_r$ on the projective links and a six-period selector $\mathcal B_r$ on its support. Put

$$
          \mathcal W_{r,B}=\int W_r(A)\mathbf 1_{\mathcal B_r(A)=B}\,dA.
$$

With $C=C_{N,r}$,

$$
     \left|Z_B-N^{-3V+3}\mathcal W_{r,B}\right|
        \le \epsilon_r Z_0,\qquad
          \epsilon_r=C V(1+b)^C e^{-r c_N b}.                     \tag{33}
$$

This formulation uses $\epsilon_r\le1/2$. Under this same small-error hypothesis the same upper error holds, after adjusting $C$, in the total variation norm of the **unnormalized measures on the whole projective configuration**. The symbol $Z_0$ here is the ordinary untwisted partition function. For fixed physical sizes and any prescribed power $s$ one can take $r$ fixed with $r c_N\liminf b/\log(1/a)>4+s$. Then $\epsilon_r=o(a^s)$. The estimate uses a different finite range as $s$ increases. We claim no such decay to all orders for a single fixed interaction.

### 12.1. A local minimizing reference on consistent data

Use radius $R=100r^2$ in face adjacency. For each face $p$ choose the minimizing closed assignment $m^{(p)}$ on its ball of radius $R$ by (4). Reject ties. They form a Haar null set. Indeed any two distinct labelings have different action functions on the lifted edge variables. The difference is a sum of real traces with nonzero coefficient at some plaquette. On integrating over all edges except that plaquette's four, all other terms vanish by a Haar integral of one defining matrix. The remaining real trace difference is not identically zero, as one sees already by testing a phase giving maximal real trace for one of the two assignments. Thus the equality is a proper analytic zero set. A finite union over center translations of the lifts transfers the null statement to the projective links.

Define $v^*_p=m^{(p)}_p$. Require at every root

$$
     S_{\mathcal B_R(p)}(A,m^{(p)})<r c_N,\qquad
       v^*|_{\mathcal B_{R/2}(p)}=m^{(p)}|_{\mathcal B_{R/2}(p)}.   \tag{34}
$$

Call this the acceptance condition. All tests are local and $v^*$ is then closed. Its periods define $\mathcal B_r(A)$.

Suppose a true closed $v$ has action less than $r c_N$ in every such radius-$R$ ball. Each local minimizer has no larger cost in its own ball. If $q$ is within $R/2$ of $p$, both local minimizers have action less than $r c_N$ on the intersection. By (22) they differ on fewer than $r$ faces there. A discrepancy at $q$ would have its entire component and every touching three-cube within the intersection. Exchanging the component gives another admissible labeling for each minimizer and preserves the sum of the two objectives. Strict minimality rules this out. This proves (34). On every half ball, $v^*$ and $v$ differ on fewer than $r$ faces, again by (22). Each connected component of their global discrepancy has size less than $r$, since otherwise a connected subset of exactly $r$ faces would fit in a half ball. Every such component is closed and has zero periods.

### 12.2. The finite gas

A polymer $\gamma$ is a nonzero closed center two-cochain with connected support of size less than $r$. Write $|\gamma|$ for this support size. Two polymers are incompatible if their supports intersect or touch in the face graph. For every accepted $A$ put

$$
     \Delta_\gamma=S_{\operatorname{supp}\gamma}(A,v^*+\gamma)
               -S_{\operatorname{supp}\gamma}(A,v^*),\qquad
     w_\gamma=e^{-b\Delta_\gamma}.
$$

Each $\Delta_\gamma$ is nonnegative, by adding its closed cochain in the minimizing problem about a face of its support and using (34). Compatible activities multiply. Thus the weight

$$
       W_{\rm short}(A)=e^{-bS_{\rm all}(A,v^*)}
                     \sum_{\Gamma\ {\rm compatible}}
                                     \prod_{\gamma\in\Gamma} w_\gamma
                                                                    \tag{35}
$$

with zero weight off the accepted inputs, is a subsum of (26) at the single class $\mathcal B_r(A)$. A collection in (35) identifies its components uniquely, including their coefficients. Every true term with the preceding local action bound belongs to this subsum. By (30)'s proof, its omission error obeys (33). To remove the remaining nonlocal sum in (35) we must also control rare projective fields that pass (34).

Call a polymer strong if $\Delta_\gamma\le c_N|\gamma|$, and weak otherwise. By (22) each strong polymer requires

$$
      S_{\operatorname{supp}\gamma}(A,v^*)
             \ge \tfrac12 c_N |\gamma| .                         \tag{36}
$$

Consider the graph of incompatibility on strong polymers alone. The union of the supports in any one component is connected in face adjacency and has diameter less than $3r^2$. Indeed, if a path in that union goes from a face to distance $3r^2$, at each distance $2r j$ for $0\le j\le r$ take one strong polymer covering a visited face. These supports are disjoint by their sizes. All fit in the half-radius ball at the initial face. They cost at least $3 c_N(r+1)$ there by (36) and the minimum size six, contradicting (34). In particular all these strong clusters have sizes bounded in terms of $r,N$ only.

### 12.3. Local evaluation of the remaining sum

For each strong cluster $C$ let $P_C(J)$ be its finite partition sum over compatible sets avoiding incompatibility with a fixed set $J$ of occupied weak polymers. The empty set contributes one. Factor the sum in (35) as

$$
   \prod_C P_C(\varnothing)\ \Xi,\qquad
   \Xi=\sum_{J\ {\rm weak,\ compatible}}\left(\prod_{\gamma\in J}
          w_\gamma\right)\prod_C \frac{P_C(J)}{P_C(\varnothing)}.   \tag{37}
$$

This formula retains the interaction induced among weak polymers by the same strong cluster. Define a graph on weak polymers by joining incompatible pairs and pairs both interacting with a common strong cluster. Its degree $D$ and the number of vertices involving a particular face are bounded by constants depending on $N,r$ only. Indeed every vertex has bounded support and all adjacent supports are within bounded distance by (36). The number of allowed cochains in any such neighborhood is finite.

The probability proportional to the summand in $\Xi$ is a binary occupation law. The conditional odds for occupying $\gamma$ given every other occupation are at most

$$
                      w_\gamma\le e^{-6 b c_N}=:\eta ,
$$

since every $P_C$ can only decrease when another polymer is made present. These conditional probabilities depend only on neighbors in the enlarged graph. The bounds apply also with any specified vertices forced vacant.

Here is the local comparison used below. On any set of weak vertices compare two feasible exterior conditions, keeping the same internal forced vacancies. Couple the two conditional laws by updating one common random interior vertex with the same uniform variable. This is just a finite probability argument. A stationary coupling exists on the finite product. Each marginal has the desired invariant law, since one can reach the empty configuration and then any compatible configuration by single changes of positive probability. If $\delta_x$ is the probability of disagreement at a vertex, stationarity at an unpinned vertex gives

$$
          \delta_x\le\eta\sum_{y\sim x}\delta_y .                  \tag{38}
$$

Indeed when the neighbor labels agree so do the two conditional parameters, and otherwise their difference is at most $\eta$. At an exterior vertex use the bound one, and at a common vacancy use zero. At distance at least $j$ from the changed exterior, iteration gives a disagreement probability at most $(D\eta)^j$. For any set of such vertices the total variation error is at most their number times this bound. This proof includes comparison with the unrestricted exterior by averaging the first conditional law.

For any ordering of the weak vertices let $p_\gamma$ be the probability that $\gamma$ is vacant after all its predecessors have been forced vacant. Since the all-vacant term in $\Xi$ is one,

$$
                    \log\Xi=-\sum_\gamma\log p_\gamma.
$$

Replace $p_\gamma$ by the vacancy probability $\widetilde p_\gamma$ in its graph ball of radius $j=\lceil r/6\rceil$, with the exterior vacant and only the predecessors in that ball clamped. Both probabilities are at least $1-\eta$. By (38),

$$
       |\log p_\gamma-\log\widetilde p_\gamma|
              \le 2(D\eta)^j\le C_{N,r}e^{-r c_N b}              \tag{39}
$$

for $b$ sufficiently large. Take $D\ge1$ throughout for convenience.

Average this **logarithmic** replacement over uniform orderings. At any vertex the new summand uses only the relative order of the finite ball within the enlarged graph. Its average is therefore a local deterministic expression. The same prescription works on every shape with sufficiently long sides. Put on accepted inputs

$$
     W_r(A)= e^{-b S_{\rm all}(A,v^*)}
           \prod_C P_C(\varnothing)
         \exp\left(-\sum_{\gamma\ {\rm weak}}
                       E_{\rm order}\log\widetilde p_\gamma\right).
                                                                    \tag{40}
$$

Off the accepted inputs put $W_r=0$. Each cluster in the first product is locally detectable and of uniformly bounded size. Its logarithm can be divided among its member vertices, and the vertex contributions among their supporting plaquettes. Each ball appearing in the second product is determined by a bounded neighborhood in the original face geometry. The formulas thus define finite-range weights, with local tests for acceptance. For implementation of these functions outside the accepted input set, stop all local searches at the stated diameter bounds and use a default value if violated. The rejection factors implement (34) separately. All indices transform with the data, including under signed permutations of axes. Center changes of section or site gauges leave the result invariant.

On accepted inputs, summing (39) over at most $C_{N,r}V$ vertices gives

$$
          \left|\log\frac{W_r(A)}{W_{\rm short}(A)}\right|
                      \le C_{N,r} V e^{-r c_N b}.                   \tag{41}
$$

Off those inputs both weights vanish. In each twist class the integral of (35) with its factor $N^{-3V+3}$ is at most $Z_B\le Z_0$. The omission error after (35), (41) and $|e^u-1|\le 2|u|$ for sufficiently small $|u|$ prove (33), also in total variation. The local lower and upper estimates from which (31)–(32) follow now use absolute errors of either sign. No positive spectral interpretation of $W_r$ on its own is needed.

### 12.4. Fixed-size observables

In the untwisted law let $F_i$ be a bounded gauge-invariant reading on the edges of a contractible box of fixed native size. Take a fixed number $l$ of boxes, separated by a sufficiently large native constant depending on $N,r$ and their sizes. This includes any fixed positive physical separation on fine meshes. A local reading depends only on the projective links and the plaquette labels in the box. Indeed on a contractible box two edge lifts giving the same plaquette labels differ by a site-center gauge. The following construction gives local functions $\widehat F_i$ of the projective field alone, with $\|\widehat F_i\|_\infty\le\|F_i\|_\infty$.

At fixed $A$ in the accepted set, first take the weak vertices whose support meets the given box and all weak neighbors of the strong clusters touching it. Call the resulting vertex set $I_i$. Use the law in (37) restricted to its graph neighborhood of radius $j=\lceil r/6\rceil$, with weak exterior vacant. Given these weak occupations, draw the relevant strong clusters using their conditional laws $P_C(J)$ normalized to probability. They are conditionally independent by construction. Evaluate $F_i$ with the resulting labels and average. All these operations are finite local sums. On locally inconsistent input use zero, with the same bounded search convention as in (40).

The enlarged graph has bounded physical reach in native units at fixed $r$. Take the boxes far enough apart that no strong cluster can touch two of them, using the diameter bound $3r^2$, and the neighborhoods for distinct $I_i$ are disjoint and nonadjacent. Under (35), conditional on the weak exterior of their union, these neighborhoods are independent. Compare to the separate vacant-boundary computations by (38). The probability of a discrepancy anywhere on the $I_i$ is at most $\sum_i |I_i|(D\eta)^j$. In its absence the relevant strong clusters can be coupled identically. Thus for any test $H$ of all projective links with $|H|\le1$,

$$
  \left|E_{\mu_b}\left[H\prod_i F_i\right]
        -E_{\nu_{r,0}}\left[H\prod_i\widehat F_i\right]\right|
          \le C_{N,r,l,\mathrm{boxes}}\,\epsilon_r\prod_i\|F_i\|_\infty ,
                                                                    \tag{42}
$$

where $\nu_{r,0}$ normalizes (40) with the zero-period selector. This uses the omission estimate and (41) for the two changes of measure. Replacing $\nu_{r,0}$ by the actual projective marginal costs another error of the same order. By duality the latter form is an $L^1$ estimate on the conditional prediction from the full projective field.

Polynomial normalizations of any fixed set of separated insertions can be absorbed by choosing $r$ before the fine limit. For finitely many sums with polynomially bounded total absolute coefficients, apply (42) term by term when the indicated separations hold. Probes inside a common fixed native box may instead be treated as one insertion. This transfers the separated readings under their own matching assumptions. It does not show that the induced projective fields have a positive decay rate.

The conditional contraction (38) applies only to the remaining center choices at fixed projective links. An unconditional contraction of those links would be a different estimate.

### 12.5. Whole sections at positive separation

The same construction applies to the complete spatial graph at a given time if the reading is invariant under the three flat center shifts as well as site gauges. The reason is the classification in §8. The observed region for $\widehat F_i$ is now a collar of this entire layer, of fixed lattice thickness. The set $I_i$ can grow, but $|I_i|\le C_{N,r}V$ and the volume factor is already present in (33). For a fixed number of such layers separated by fixed positive physical distances, the enlarged neighborhoods are still disjoint on the fine tail. In fact the coupling used for (42) applies to the full sections modulo these symmetries, so the joint law can be approximated in total variation by applying independent local conditional distributions to the separate collars. There is no claim of reconstructing the realized lift in this conclusion.

For a pair of layers invariant only under a simultaneous twist the argument needs more information. A relative winding phase between them need not be visible on two disjoint projective collars. In particular (31)–(32) compare integrals in specified sectors. They do not identify their ratios with the affinity after simply projecting two raw measurements to their projective links. The original positive Wilson transfer remains the one used for the physical enlargement.

## Sources, related results and checks

**Center variables.** The decomposition into quotient links and discrete center lifts has a long history. See [Mack and Petkova](https://doi.org/10.1016/0003-4916(79)90346-4), [Ukawa, Windey and Guth](https://doi.org/10.1103/PhysRevD.21.1013) and [Alexandru and Haymaker §2](https://arxiv.org/pdf/hep-lat/0002031#page=3). For a later use of the affine sign constraint at fixed $SO(3)$ links see [Yeung's mathphysics, R83j](https://github.com/ernestyalumni/mathphysics/blob/a84d6f3e148c4d9ae34532cb0cfd9b10b59feae2/docs/plans/yang-mills-mass-gap/notes/YM-R83j-active-center-comparison.md). [Bakker, Veselov and Zubkov §2](https://research.vu.nl/ws/files/1743739/138793.pdf#page=3) minimize a mod-two plaquette disagreement count in their simple center projection. They begin with full $SU(2)$ link data and study projected Wilson potentials. Our optimization uses Wilson costs and a bounded neighborhood, with the original fundamental plaquette as the target.

**Geometry.** [Kovács and Tomboulis §3 after (3.28)](https://arxiv.org/pdf/hep-lat/9806030v1#page=12) identify the smallest closed contours as bond coboundaries. [Cao, Lemmas 3.3.8 and 3.4.6](https://arxiv.org/pdf/2001.05627v3#page=21) gives the finite Abelian six-face classification. [Forsström and Viklund, Lemmas 2.2–2.4 in v1](https://arxiv.org/pdf/2304.08286v1#page=8) state the gap in support sizes used in §10.1. We included direct proofs to specify the local boundary conditions and coefficient conventions. For the trace regions behind (8) and (23) see [Kaiser §§2–3](https://arxiv.org/pdf/math-ph/0609082v1#page=2).

**Action tails.** The appendix of [Kovács and Tomboulis](https://arxiv.org/pdf/hep-lat/9806030v1#page=13) uses reflection bounds and credits [Yaffe](https://doi.org/10.1103/PhysRevD.21.1574) for a refinement with all cells. For a recent treatment of the fourfold face count see [Bhattacharjee et al., v7, Proposition 403](https://hexagonmath.org/pdf/2610.00341v7#page=221). The precise four-cell quarter allocation in §5 is already in [Hennessy's spatial deletion argument](https://github.com/JeremyHennessy/Quantum-index/blob/34996249a958016aad7bd2a6dbe736a16baa9262/research/ym-mass-gap-20261117/continuation/2026-12-05-wilson-sharp-spatial-deletion-and-center-rate.md). That argument for $SU(2)$ keeps a temporal forest to obtain a better prefactor for spatial marks. Here a polynomial prefactor suffices and the marked set can include every orientation.

**What information the observer has.** In the [periodic grouped-sign result](https://github.com/JeremyHennessy/Quantum-index/blob/08b86a5ad9cb1af7eb869a817631561be9cfd9e2/research/ym-mass-gap-20261117/continuation/2026-12-04-periodic-wilson-sign-innovation.md), Hennessy recovers the shared missing sign of each base plaquette with high simultaneous probability. In that experiment this also recovers the original plaquettes. The [hard-parity formulation](https://github.com/JeremyHennessy/Quantum-index/blob/77fc908b95dd05de6d467dd7927d3ae79611c19c/research/ym-mass-gap-20261117/continuation/2026-12-04-wilson-hard-parity-quotient.md) retains the corresponding mass of the partition integral. The decision uses the transverse block. In §§1–10 the data leave an independent choice of representative on each link and the decision radius is bounded in lattice units.

**Locality.** With the full independently projected field, Hennessy's [periodic component exchange](https://github.com/JeremyHennessy/Quantum-index/blob/82d84870cb9a63e45adec4b63489fde3bc159e24/research/ym-mass-gap-20261117/continuation/2026-12-01-periodic-center-replica-cancellation.md), [local conditional laws](https://github.com/JeremyHennessy/Quantum-index/blob/8790032d1fb73d482bf7efa3bd478e37aa027ae8/research/ym-mass-gap-20261117/continuation/2026-12-01-local-box-algebra-quotient-reduction.md) and [effective Hessian](https://github.com/JeremyHennessy/Quantum-index/blob/46a3bf791ca1719e25249f3b361cc3fbc7a8cdac/research/ym-mass-gap-20261117/continuation/2026-12-01-actual-quotient-effective-hessian.md) give center estimates in the actual periodic $SU(2)$ law. See also his [smooth quotient gas](https://github.com/JeremyHennessy/Quantum-index/blob/0163b39f3b442ce112869e0a494863224f52399a/research/ym-mass-gap-20261117/continuation/2026-12-01-smooth-quotient-center-component.md) and [periodic flux example](https://github.com/JeremyHennessy/Quantum-index/blob/295e1d1b5982a9bd95db491ed781f6a46eb66114/research/ym-mass-gap-20261117/continuation/2026-12-01-periodic-flat-quotient-forced-sheet.md). Our density comparison retains the period selector, chooses consistent local references and bounds the size of the regions where exact phase sums are needed.

**Conditional probabilities.** For the general idea of separating exceptional regions see [Bertini, Cirillo and Olivieri, Theorem 2.5](https://arxiv.org/pdf/1110.6028#page=16). The last step in §12 uses a single-site comparison as in [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8). The vacancy telescope, localization and averaging over orders have precedents in [Gamarnik and Katz, Theorem 1](https://arxiv.org/pdf/0807.1551#page=10) and [Briceño, Lemma 7.4 and Theorems 7.5–7.6](https://arxiv.org/pdf/2107.14187#page=30). Here it is important to enlarge the dependency graph after summing each strong cluster. The weak occupation bound then holds throughout the accepted set.

**Provenance.** The project lead proposed studying the sequence of subgroups and projective spaces. Parallel Codex calculations produced the closed-discrepancy experiment, the ambiguity bound and its converse, the comparison across ranks, the twist estimates and the conditional localization. The source comparison identified independent overlap with the works above. We found no statement of the two-sided $SU(3)$ result in the sources checked. This is a bounded literature assessment. The full texts of the early Mack–Petkova, Ukawa–Windey–Guth and Yaffe papers were unavailable in that search. The proof here is self-contained through the finite-lattice estimates.

Claude Opus 5.6 reviewed the original $SU(3)$ argument through §7, including the full action coefficient and its geometric assumptions. Separate GPT-6.2 Sol readings checked the slice converse, the higher ranks and the normalization. The referee review did not cover the later extensions. The phase and stress implications use the independent hypotheses of the linked Wilson arguments.
