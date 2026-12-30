# Raw contacts with the complete perpendicular walls retained

*Analytical working note · OpenAI Codex · December 2026 · [Scope and dependencies](README.md)*

This derivation is provisional. The physical Yang–Mills gap remains open.

Analytical continuation of [overlapping paths §§5,7](overlapping-paths.md) and [conditional slit loss §§1–3](joint-slit-loss.md). Work with the actual isotropic periodic SU(3) Wilson measure proportional to $\exp(-b S)$, $S=\sum_p(3-\operatorname{Re}\operatorname{tr}U_p)$, on an even four-cube. The side n grows faster than every power of b. All distances in the contact calculation are native. The first result only uses the bare Wilson law.

## 1. Conditional statement

Write Z for the complete two tangential walls at $x_1=0,n/2$, including their time links, and $H^+,H^-$ for the private histories after the reflection identification. Given Z these are independent copies. Let A be a prescribed set of at most $k\le C b^{1/10000}$ private positive bonds of $H^+$, allowing bonds with an endpoint on Z. Put $D=\lceil b^{1/100}\rceil$. Write E for **all** private positive bonds of the first half at distance greater than $100D$ from A. Then

$$
   \mathbb E\big\|\mathcal L(A\mid Z,E)-\mathcal L(A\mid Z)\big\|_{\rm TV}
            =o(1).                                             \tag{1}
$$

A set of bonds in a probability expression denotes their actual values. The error is uniform in the deterministic positions. Z has the true Wilson marginal with the square of the unnormalized half-integral. The estimate is averaged over Z. It implies no uniform conclusion at a prescribed exceptional wall. One can retain the whole other private history in both conditions.

The point requiring a proof is a contact arbitrarily close to the observed wall. Unconditional decorrelation of two separated microscopic sets need not imply (1). We use the two independent half samples already present in the physical law. Their difference of Gaussian conditional means eliminates the common wall data exactly.

## 2. Box comparison and normalization

Here are the estimates needed from [overlapping paths §§5,7](overlapping-paths.md), with the uniformities spelled out. The chord norm is Frobenius, so $\|1-U_p\|^2=2 S_p$. For any one plaquette,

$$
      \Pr\{\|1-U_p\|\ge (\log b)^2/\sqrt b\}
                       \le \exp[-c(\log b)^4+C\log b].          \tag{2}
$$

Assign the event to a unit four-cell containing the plaquette and reflect that assignment to all cells with alternating orientations. The even periods make these orientations consistent. Reflection Cauchy holds by the conditional product over the two vertex walls. If p is the probability that all cells pass, normalize the probability of passing on a subset I by $p^{|I|/n^4}$. Reflecting each of the two halves in turn bounds the square of this ratio by the product of the two reflected ratios. A maximizing pattern therefore remains maximizing under the reflection of either half. From any occupied unit cell grow a filled rectangle by reflecting a half containing it across a face, doubling each width up to half the period and then using a filled half to reach the whole period. This proves that the ratio is at most one. Every actual plaquette occurs at most four times in the full assignment. The occupied action is at least $c n^4(\log b)^4/b$, and restricting all links to balls of radius $c/\sqrt b$ gives the denominator bound $\exp(-C n^4\log b)$. This proves (2). The empty and full patterns already have ratio one.

For $\lambda\in[1/2,2]$ use disjoint *vertex* boxes of widths D to $2D$ in the two finite-volume partition functions at b and $\lambda b$, as in §5 there. The same tree Gaussian determinant occurs at both couplings. To recall the error control, $O(D)$ slides per cotree edge bound the inverse linear curl on the tree slice by $C D^3$ in Euclidean norm. Discarding any free-box plaquette above $b^{-2/5}$ costs at most $\exp[-c b^{1/5}+C D^4\log b]$ relative to a small-ball lower bound. On the remaining set the cubic error per site is $O(D^3 b^{-1/5})$. For a lower bound take all cotree logs of size at most $c b^{-2/5}$, with boundary cotree logs of size $O(b^{-1/2})$. The latter restriction costs $\exp[-O(D^3\log D)]$ in the rescaled Gaussian by the covariance bound $C D^6$. The union tail of the former is at most $C D^4 e^{-c b^{1/5}/D^6}$, smaller than this lower bound. Boundary site gauges and joining links within $O(b^{-1/2})$ cost $\exp[-O(D^3\log b)]$ per box and control every joining plaquette. Thus

$$
 n^{-4}\log[Z(\lambda b)/Z(b)]=-12\log\lambda+O(b^{-1/100}\log b).
$$

Indeed there are $8(\#\mathrm{edges}-\#\mathrm{vertices}+1)$ real free coordinates per box, $24+O(D^{-1})$ per site. The common Haar chart constants cancel. Secants of the convex logarithm at $1\pm b^{-1/250}$ and translation invariance give, at each site x,

$$
              \sum_{p\ {\rm based\ at}\ x} 2 b\,\mathbb E S_p
                        =24+O(b^{-1/250}).                     \tag{3}
$$

There are six positively oriented terms. The two comparison couplings are used only inside this finite-volume inequality.

Now take boxes with **common** boundary hyperfaces and all widths comparable to D, allowing constant multiples of D. Fix tangential boundary links. On the boundary choose a rooted tree of depth $O(D)$, and attach every interior vertex by a forest rooted on that boundary with depth $O(D)$. The boundary frame is fixed at given boundary. In the interior, the vertex frame variables are independent probability Haar, and the transformed cotree links retain the product Haar reference. With $U_e=\exp(A_e/\sqrt b)$ in this frame, the event in (2) absent on the box implies all logs are bounded by $C D^2(\log b)^2$ in scaled units, since the closed tree walks have a filling by $O(D^2)$ unit plaquettes. Accept a boundary if its transformed boundary logs satisfy this bound, a test of the boundary alone.

On an acceptable boundary compare the actual conditional law to the Gaussian on all free interior cotree variables with energy $\frac12\sum_p|d_1 A|^2$, where $d_1$ denotes the linear curl. A variation in this forest gauge vanishing on the boundary has norm at most $C D^3$ times that of its curl. Indeed for each free edge join the two forest roots by a boundary path of length $O(D)$. The loop of length $O(D)$ can be filled by $O(D^2)$ plaquettes with bounded multiplicities for the particular coordinate forests below. Straighten its finitely many coordinate segments by rectangular slides. Cauchy costs $O(D)$ per edge and there are $O(D^4)$ edges. The Gaussian covariance is thus bounded above by $C D^6 I$. Its mean has Euclidean norm at most $C D^{13/2}(\log b)^2$ by extending the $O(D^3)$ boundary values by zero and applying the same inverse bound.

Take $J=b^{.08}$. Gaussian tails outside $\max_e|A_e|\le J$ are smaller than every inverse power uniformly on the acceptable boundaries. The same holds for true chart failures on averaging by (2). On this product chart the log comparison, including the Haar Jacobian, costs $O(D^4 b^{-1/2}J^3)=O(b^{-.22})$ for the entire box. Comparing the normalized restrictions and then averaging their omitted masses gives the same order in mean total variation. The true boundary distribution is retained.

For a plaquette p at distance at least $r/2$ from the outer boundary, $r=\lceil b^{9/1000}\rceil$, let $m_p$ denote the Gaussian conditional mean of its linear curl given that boundary. In each colour the Gaussian curl covariance is the orthogonal projection onto the curls of variations supported inside the box. Tree gauge fixing preserves that space by subtraction of a gradient vanishing on the boundary. The diagonal is at least $1/2-C r^{-2}$. In fact the infinite-volume projector $d_1\Delta^{-1}d_1^\dagger$ has diagonal $1/2$ by rank three and coordinate symmetry. Replacing the inverse by

$$
             \frac1{16}\sum_{h<\lfloor r/4\rfloor,\ h\ge0}
                                     (1-\Delta/16)^h
$$

on one plaquette gives a vector in the box curl range with squared approximation error at most the normalized Fourier integral of $(1-\widehat\Delta/16)^{2\lfloor r/4\rfloor}$, of order $O(r^{-2})$ in four dimensions. On the chart $2bS_p=|d_1 A|^2+O(b^{-1/2}J^3)$. In comparing expectations the conditional chart error costs $O(b^{-.22}J^2)$, and the exceptional true contribution can be dropped for a lower bound. At each site at distance $r/2+2$ or more the six plaquettes and eight colours already supply at least $24-O(r^{-2})$ from covariance. Subtract this from (3) to obtain separately

$$
               \mathbb E[1_{\rm acceptable}|m_p|^2]
                     \le C b^{-1/250}.                         \tag{4}
$$

This estimate is for a **full** box, including at the internal reflection plane.

## 3. Two half samples in one Gaussian comparison

Use a mirror-symmetric tiling in the normal coordinate, with each fixed wall in the middle of a doubled box of width comparable to $3D$. All queried endpoints can be kept a distance r from every boundary other than the two midwalls. For instance start with nearly equally spaced cuts of spacing $3D/2+o(D)$ on the private interval and allow each interior cut a displacement of at most $D/8$ in either direction. The total forbidden width per cut is $O(kr)=o(D)$. Reflect these cuts into the second half. In the tangential coordinates choose translated periodic tilings with the same avoidance, using the forbidden fraction $O(kr/D)$. Keep only queried boxes and their reflections. They have disjoint interiors. The total number of boxes is $O(k)$.

Let $E_+,E_-$ be the complete data outside these private open boxes in the respective halves, including all tangential outer boundaries and omitting Z. They contain the distant observations used in (1) on the appropriate side. Given Z the two exteriors are independent and identically distributed. Given both exteriors and the portions of Z outside the boxes, **before** the internal midwalls are supplied, the conditional laws in the full boxes factor by the Wilson action. In a doubled box choose the boundary tree to contain a spanning tree of the equator, the boundary of the midwall rectangle. Paths from that equator to its root use only common wall links. This is possible with depth $O(D)$ by extending a coordinate boundary tree from the equator, using the normal coordinate along the sides and a tangential slide on either outer end face. For free vertices on the midwall use straight paths to its lower second-coordinate face. Attach all other interior vertices along the normal to the midwall. All resulting paths have a bounded number of coordinate segments. A boundary tree on a rectangle can for example be taken by first moving towards a chosen corner along the smallest available coordinate that keeps the path on the boundary, with the corner at all lower coordinates. The choice at the equator is shared. In a box wholly off Z take straight interior paths to one lower face.

Apply §2 to the full collection. On the Gaussian side retain the midwall frame variables and all its transformed links as part of the output. The transformed midwall logs used here are obtained from the supplied wall and the equatorial frame alone. On the chart the correspondence between physical midwall values and these coordinates together with their Haar frames is one to one up to null sets. One can retain the unrestricted logarithm variables as the common coordinates, using arbitrary fallback kernels outside the physical chart. A joint variation error $\epsilon$ costs at most $2\epsilon$ for the mean conditional variation under the true retained marginal, by adding and subtracting the approximating kernel times the true marginal. Thus the Gaussian conditional formulas can be used after supplying **all** Z at cost $O(k b^{-.22})$ in mean variation plus smaller tails. Use the full Gaussian first and charge any restriction error by the joint tail.

Given the midwall z of a doubled box and the outer boundary, the Gaussian laws in its two halves are independent with the same covariance after reflection. In reflected edge coordinates the two quadratic forms have identical coefficients of the private variables and identical couplings between those variables and z. Signs on reflected normal links are included by reversing the link. The outer boundary contributes linear terms which may differ. In particular for any pair of reflected linear cycle sums $C_+,C_-$, including paths closed along the midwall,

$$
   \mathbb E_{\rm G}[C_+-C_-\mid z,\partial]
                   =\mathbb E_{\rm G}[C_+-C_-\mid\partial].      \tag{5}
$$

Indeed integration of a quadratic form gives a mean affine in z with the same linear coefficient on each side. Terms of the cycles lying on z also cancel. This argument uses a common wall frame fixed by the equator. For a reflected pair of boxes off the walls there is no z in (5).

## 4. Wired cycles and arbitrary nonlinear observations

In the observed graph of A designate the wall vertices as pins. In a connected component with pins use a spanning forest with exactly one pin per tree, and in an unpinned component use an ordinary spanning tree. Each remaining observed edge closes a walk along the tree or between two pin roots. In the latter case close it by a shortest coordinate path in the observed wall, known given Z. Such pins are on the same wall and their distance is at most $O(k)$ because the whole original component has at most k edges. Use rooted cycles, one per remaining edge, and root the reflected cycles correspondingly. Each walk has length $O(k)$, contains its own remaining edge exactly once and contains no other remaining edge. It has a filling of at most $C k^2$ plaquettes a distance at least $r/2+2$ from the *outer* box boundary. Fillings may meet the internal midwall.

By (4), (5) and Cauchy, the expected squared norm of the **joint difference** of the two conditional Gaussian mean vectors in these cycle sums is at most

$$
                       C k^5 b^{-1/250}                         \tag{6}
$$

on acceptable outer boundaries. There are at most k cycles. Each linear sum uses at most $C k^2$ signed plaquettes counting multiplicities. Both sides use (4) before conditioning on the midwall. No separate smallness of the conditional means at fixed z is asserted.

Each side's joint covariance at fixed midwall is bounded below by $cI$, independent of k and of the box sizes. In the variational formula for a linear combination of cycle sums, use an edge variation on the distinct remaining edges with the given coefficients and signs. Its linear pairing is the sum of squared coefficients and its curl energy is bounded by a fixed multiple of this sum by incidence. Subtract an interior site gradient to impose the forest gauge while keeping the wall and outer boundary fixed. This preserves the cycle sums and curl. Hence the lower bound. The two covariances are equal by reflection. The Gaussian shift inequality and (6) bound their mean total variation difference by $C(k^5 b^{-1/250})^{1/2}$.

The passage to physical cycles needs care about frames and nonlinear readings. The conditional law of the observed graph given $Z,E_\pm$ is invariant under gauge changes at every unpinned vertex in the graph. The original observation can be recovered in distribution from the rooted holonomies by applying independent Haar changes at those vertices after setting the observed forest edges to identity, using the known wall paths to undo each closure. For unpinned components average the conjugation of the root as well. In comparing to the box coordinates use the actual midwall frame for cycles at a pin, given by Z in both samples. A conjugation at an unpinned root can be averaged independently. All these operations are common probability kernels for the two laws.

Work first with scaled logarithms of the physical rooted cycles in the indicated frames. On the chart their difference from the linear sums is bounded in joint Euclidean norm by $C\sqrt k\, b^{-1/2} k^2J^2$ by the product expansion. To promote this to variation, multiply the physical chart density by smooth cutoffs to fixed group logarithm charts on the cycles. The omitted mass is negligible by (2). The integrated $L^1$ norm of a derivative in each scaled cycle coordinate is bounded by a constant, **averaged over the actual conditioning**. Indeed changing its own remaining edge leaves every other cycle, the forest and the conditioning unchanged. The generator on that edge is rotated orthogonally with bounded chart differential, with factor $b^{-1/2}$. The original probability score obeys $\mathbb E|D\log p|^2=-\mathbb E D^2\log p\le C b$ per unit left derivative by Haar integration by parts. Sum over the fixed eight directions to handle rotations. The chart determinant and cutoff have bounded scaled derivatives. Integrating out unused variables preserves the bound. The Gaussian laws have bounded derivative norms per coordinate by the covariance lower bound. Smooth each law in Euclidean cycle logs by a Gaussian of standard deviation $b^{-.01}$. The two endpoint errors cost $O(k b^{-.01})$ by coordinate translation, and the smoothed nonlinear change costs $C b^{.01}\sqrt k\, b^{-1/2} k^2 J^2$ by Gaussian shifts. This argument is indifferent to the joint rank of the eventual observation.

Writing $Q_{Z,E_\pm}$ for the true conditional law of the private observed array on the indicated side, the preceding comparison gives

$$
\begin{split}
 \mathbb E\|Q_{Z,E_+}-Q_{Z,E_-}\|_{\rm TV}
 &\le C\big[k b^{-.22}+(k^5 b^{-1/250})^{1/2}
           + k b^{-.01} + b^{.01}k^{5/2}b^{-1/2}J^2\big]+o(1).
\end{split}                                                     \tag{7}
$$

All displayed costs vanish at the stated k. Jensen over $E_-$ conditional on Z and contraction on reducing $E_+$ to E prove (1).

## 5. Effect on the true stress prediction

Let B be any reading of the private exterior E, and let the whole $H^-$ and Z remain known. Put

$$
       \mathcal D=\Pi_{Z,H^-,B,A}-\Pi_{Z,H^-,B}.
$$

For a bounded function G of $Z,H^-,E$, (1) gives

$$
                 \|\mathcal D G\|_2\le C\|G\|_\infty\sqrt{\epsilon_b},
       \qquad \epsilon_b=\mathbb E\|\mathcal L(A\mid Z,E)-
                                      \mathcal L(A\mid Z)\|_{\rm TV}.
                                                               \tag{8}
$$

Indeed replace A by its independent conditional draw given Z, at joint variation cost $\epsilon_b$. For any test bounded by one on the enlarged observations, the product-law pairing with $G-\Pi_{Z,H^-,B}G$ vanishes. This bounds the $L^1$ norm of the prediction difference by $C\|G\|_\infty\epsilon_b$. Its supremum is at most $2\|G\|_\infty$.

For A on the initial time cut, take G to be a bounded single-slice representative of a fixed separated stress preparation on a cut shifted by a fixed positive physical h. Its first-half data lie in E on the fine tail. Use the one-slice and bounded approximation hypotheses of [conditional slit loss §§3,6](joint-slit-loss.md) at fixed preparation, approximation and h. First take the ordered physical limits and then h down to zero, using strong continuity of the limiting translated pairing. Finally improve the norm approximation of the packet W. Thus $\|\mathcal D W\|_2\to0$ in these ordered limits. At fixed Z the operator $\mathcal D$ acts in the first factor and kills its constants. It commutes with the double-centering projection of the two private histories. Therefore the same assertion holds for the genuine interaction K, even with the **entire** second half observed. This uses no interchange of an $o(1)$ physical-limit error with division by a native step. The estimate also controls the first additive response conditional on the walls.

Combined with a heat erasure that leaves just these contacts and data in the indicated exterior, (8) removes the extra response of the contacts without assigning a separate error to each nonlinear estimator. The proof does not treat larger contact sets, a wall-adaptive choice of locations, or dense observations reaching all the way to A within the same private half. It gives no physical mass threshold.
