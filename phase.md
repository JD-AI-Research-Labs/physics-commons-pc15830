# Density with time taken modulo the cylinder period

Retain the rational parameters and the open connected surface $M$ in [the unfolding](saddles.md). Consider the direction $-h$ of the special ray. We prove that it visits every interior flow box in $M$ with times dense modulo $P$. The sign choice does not affect the saddle classification. The proof includes details on the minimality and coding needed at a ray issuing from a cone point.

## 1. No periodic leaf remains

There are no interior saddle connections by construction. There is also no closed regular trajectory in this direction in $M$.

Here is the cylinder argument. In the compact surface a closed regular leaf of least period $L$ has a small parallel annulus of leaves of the same length, by translating its compact trace in flat charts. Extend this annulus transversely as a product cylinder while the leaves are regular. Two regular parallel leaves that meet coincide. A transverse identification before reaching a singularity would give a compact flat torus open and closed in the connected surface, impossible in the presence of cone points. More explicitly, perpendicular displacement through an entire first repeat of a leaf identifies the two ends of the swept cylinder by a shift on a circle of length $L$. This yields that torus. Likewise no first decrease of the period can occur at a regular leaf, since a shorter return would translate back to nearby leaves.

The cylinder has bounded width by area. At either width endpoint the length-$L$ circles have a uniform limit by the transverse distance bound. This limiting curve must meet a singularity since otherwise the cylinder extends. It is straight off singularities and consists of saddle connections. To see the local assertion at singularities, use disjoint small Euclidean cone discs. In a cone disc a line segment of a regular approximating leaf meeting a concentric disc of half the radius must traverse the intervening annulus each way before leaving the larger disc. Inside the disc its projection to the Euclidean disc is straight. Thus the limit cannot stay at its centre for positive time and has only finitely many visits to the centres during length $L$.

Every boundary of this cylinder must therefore have been removed from $M$. A cylinder meeting $M$ would lie entirely in $M$, since it cannot cross a removed boundary. It would be both closed and open there, hence all of $M$. But $M$ contains the interior of a full torus sheet minus its diamond, for any nonzero index. In that sheet two closed curves can intersect transversely in exactly one point, for instance the two coordinate circles away from the hole. This cannot happen in an annulus. This proves the assertion.

## 2. A finite coding and bounded waiting times

Cut the torus sheets into the four coordinate quadrants of $[-1,1]\times[-H,H]$, omitting the diamond. In the two altered sheets cut also along the straight boundaries of the removed cylinder, taking the pieces of the remaining band. This gives finitely many convex polygonal pieces. Subdivide shared edges at any extra endpoints so the side identifications match. All the partition vertices are cone points, right-angle corner lifts, or points on removed saddle loops. This follows directly by drawing the two axes and the boundary of the fundamental rectangle. Every interior edge of the partition is transverse to $-h$.

Take the disjoint union of the open transverse edges, counted once each after identification, with the crossing orientation given by the flow. Use transverse length on them, namely the absolute change of projection onto a unit perpendicular to $h$ in the developed charts. Following a trajectory to the next edge defines an interval exchange $T$ off finitely many cuts. Each passage through a polygon is a translation in this coordinate on each interval of continuity. Label the intervals separately according to the incoming edge, piece and outgoing edge. The roof $r$ is the Euclidean time across the piece, affine on each interval and bounded since the pieces are bounded. The measure $\ell$ given by transverse length is preserved. These passages cover $M$ up to area zero, and
$$
 \int r\,d\ell=\operatorname{area}(M).
 \tag{1}
$$
This follows by integrating the length of parallel chords of each piece.

We call orbits avoiding all partition vertices in both time directions generic in this section. They have full transverse measure. Take an open interval $J$ inside a transverse edge. We first show that for almost every initial point on the edge system there is a uniform finite bound, depending on $J$, on gaps between visits to $J$.

The first-return map to $J$ has finitely many branches. Indeed, it is defined almost everywhere there by recurrence for the finite invariant measure. A branch with a given finite itinerary of continuity intervals is an interval by translation, after requiring avoidance of $J$ up to return and subdividing at its endpoints. Equivalently, refine the base partition at the endpoints of $J$ before taking itineraries. Each endpoint of a return branch in the interior of $J$ traces either to a partition cut or to an endpoint of $J$ before any intermediate return. For each of these finitely many targets, only the first backward hit of $J$ on each of its two sides can give such an endpoint. This uses the one-sided inverse, which is uniquely determined by the side and preserves the approach direction in the transverse coordinate. If a backward path meets an endpoint of $J$, membership is interpreted on that same side. Thus there are finitely many endpoints. In particular return times in numbers of steps are uniformly bounded on the branches.

Sweep out the corresponding finitely many return strips. Their union, up to null sets, is invariant under the flow wherever it is defined. Indeed almost every starting point in $J$ returns indefinitely in both directions. The swept set has full area in $M$. Otherwise it and its complement would both have positive area. Since the set is a finite union of polygonal strips, connectedness would give a nonempty interior interface separating two regions of positive area. More precisely, ignore edges with the same membership on both sides and use the points of $M$ where every small disc meets both parts in positive area. In every small flow box invariance up to null sets makes this interface a finite union of parallel straight sections in the flow direction. It has finite total length. Following a section both ways must therefore give either a closed trajectory or a connection between singularities. A regular leaf cannot end at a regular point of a removed boundary, since the flow is parallel there. Both possibilities have already been excluded. This proves the full-area assertion. By transversality the return strips cover almost every point of the edge system too, proving the claimed bounded gaps.

Let $X$ be the closure of the two-sided symbol sequences of generic points, with the shift $S$. This compact symbolic system is minimal. Every occurring finite word is realized on a nonempty interval, since any finite itinerary avoiding partition vertices persists on an interval and every word in the closure occurs before taking closure. Apply the bounded gaps conclusion to a subinterval. The same finite bound holds for every sequence in $X$, since a longer avoiding word would itself have positive transverse measure.

The roof is continuous on $X$ when extended by the itinerary. Here are details. A cylinder prescribing symbols from $-m$ to $m$ determines an interval of possible current edge coordinates. Their maximum diameter tends to zero as $m$ grows. Otherwise nested words with widths bounded below give a positive-length interval with a single complete itinerary, by a subsequence and compactness. Its images are intervals of the same width. Two must overlap in positive length and the common itinerary is then periodic. The return through one period translates the transverse coordinate by a fixed amount, necessarily zero since it can be repeated indefinitely in a bounded edge. This would give regular closed leaves. The shrinking diameters determine the current coordinate continuously, allowing the two symbolic sides at a cut. Since the roof is affine on the single-symbol branch it extends continuously as well.

## 3. Excluding a phase restriction

Consider the homeomorphism
$$
 (x,t)\longmapsto(Sx,t+r(x)/P\bmod1)
$$
of $X\times(\mathbb R/\mathbb Z)$. If it is not minimal, take a proper minimal closed invariant subset $Y$. It projects onto $X$. Its stabilizer under circle translations is a proper closed subgroup and hence is the group of $k$-th roots of unity for some integer $k\ge1$, in additive notation. Each fibre of $Y$ is exactly one coset of this subgroup. Indeed any translate meeting $Y$ must equal $Y$ by minimality. It follows that $kt$ on $Y$ defines a continuous circle-valued function of $x$ by compactness.

Lift this function to a continuous real function $F$ on $X$. A finite partition by clopen cylinder sets with images in short arcs gives such a lift. Consequently
$$
 k r(x)/P=F(Sx)-F(x)+N(x)
$$
for a continuous integer-valued function $N$, constant on each of finitely many cylinders. Integrate with the shift-invariant measure obtained from $\ell$ by coding. By (1),
$$
 k\,\operatorname{area}(M)/P
$$
is an integer combination of transverse lengths of finite-word intervals.

For fixed $\alpha,H$ all these lengths, at the chosen $a$, have the form $c_0+c_1 a$ with coefficients algebraic over $\mathbb Q(H)$. The polygon vertices before subdivision have this form. So do those obtained by intersection with the removed boundary lines $y\mp Hx=\pm b+2Hj$. Developing a sheet and projecting transversely preserves the form. The interval-exchange cuts are transverse coordinates of vertices, and the translations are differences of coordinates at identified edges. Computing the endpoints of any finite itinerary uses only these cuts, translations, and choosing among finitely many candidates. This proves the assertion also if the subdivision combinatorics vary with $a$.

But
$$
 \operatorname{area}(M)=2q(4H-2ab)-8(H-b)
 =8(q-1)H+8a\tan\alpha-4q a^2\tan\alpha .
$$
Here $P$ depends only on $H$. The nonzero quadratic term contradicts transcendence of $a$ over the algebraic closure of $\mathbb Q(H)$. Thus the homeomorphism is minimal.

## 4. The ray

The special ray crosses infinitely many transverse edges. By [the last part of the unfolding proof](saddles.md#the-connected-complement-and-the-special-ray), after its initial tip it avoids all partition vertices. From its first ordinary edge crossing, every finite forward itinerary occurs on an open interval. Approximation by generic points and compactness give an extension of this one-sided sequence to an element of $X$. The continuous roof on its forward orbit agrees with the actual flight times. Indeed, take the approximating generic points to converge to the first crossing itself, with longer and longer matching futures. Each fixed finite passage then converges to the corresponding passage of the ray. Start the circle coordinate at the actual elapsed time divided by $P$ modulo one.

Forward orbits of a minimal compact homeomorphism are dense. Thus the ray visits every open subinterval of an edge with phases dense modulo one. For clarity, choose a generic point in the subinterval. A sufficiently long finite itinerary about it pins the current coordinate strictly inside the interval by the shrinking diameters. We may take visits to that cylinder arbitrarily late so the finite past agrees with the actual ray. Finally, any open interior region in a polygon piece contains a point reached by a regular straight flight from an edge. A short interval of nearby edge points reaches this region at the same fixed additional time. This gives the claimed density with the time coordinate throughout $M$.
