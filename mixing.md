# From one ray to all large times

Use the notation of the [overview](README.md). A state in the interior is specified by its position and direction. In this part $J$ denotes velocity reversal on such states.

## 1. Choosing a single table

We claim that for a residual set of the parameters $(\alpha,H,a)$,
$$
 \{(\Gamma(t),t/P\bmod 1):t>0,\ \Gamma(t)\text{ in the interior}\}
$$
is dense in $\operatorname{int}(Q)\times S^1\times(\mathbb R/\mathbb Z)$. Here the ray must be defined up to time $t$ with no intervening vertex hit. The velocity at the upper tip is $-Rh$ of angle $\pi-2\alpha-\theta$, with $\theta=\arctan H$. It points strictly into the physical table. Thus this prescribed start is continuous in the parameters.

Take a countable basis of products of open position boxes, open angle arcs and open time-phase arcs. For each product let $\mathcal A$ be the open set of parameters for which the closed position box lies in the interior of the table. The existence of a finite visit as above is open within $\mathcal A$. All the finitely many intervening collisions are regular, and the final point is in the interior. Straight flight and reflection then depend continuously on the parameters. There is no accumulation of collisions along a regular finite segment, also seen here from separation of the diamonds and the rectangular unfolding.

This visit condition is dense in $\mathcal A$. Indeed choose $\alpha=p\pi/q$ with arbitrarily large prime $q$ and then $H,a$ algebraically independent as in [the rational construction](saddles.md). Such choices occur in every parameter neighborhood. The physical directions $g_{j,0}^{-1}(-h)$ for $j\ne0$ are a rotated set of $q$ equally spaced directions with one removed. For $q$ sufficiently large one belongs to the prescribed arc. The corresponding sheet, in the positive quadrant, contains the position box, without any removed periodic band. Use [density with time modulo the period](phase.md) in this sheet. Folding back preserves both position and velocity there.

For each basis product take the union of the open visit condition and the open exterior of $\overline{\mathcal A}$. The resulting sets are open dense in parameter space. Their countable intersection has the claimed property by Baire's theorem. In particular the ray continues forever. Up to any first vertex hit it could have only finitely many collisions, hence only finitely many directions, contrary to density. One may require $\alpha/\pi$ irrational at the same time. Fix such a table.

## 2. A long connecting segment

Put $D=\sqrt{1+H^2}$, so $P=2D$, and let $c=\tan\alpha$. In the unfolded plane take two ordinary side points
$$
 p_N=(d_N,b-cd_N),\qquad
 q_N=(2N,2H(N+1))+(-d_N,-b+cd_N),
 \qquad d_N=N^{-2}.
$$
For all sufficiently large integers $N$ the first point is on the upper right side of the central diamond. The second is on the lower left side of the translated diamond. Both sides have slope $-c$. Write $v_N$ for the unit velocity towards $q_N$ from $p_N$. We have
$$
 v_N\longrightarrow h,\qquad
 |q_N-p_N|=NP+\lambda+o(1),\qquad
 \lambda=\frac{H(2H-2b)}{D}.
 \tag{1}
$$
Indeed the vector is $2N(1,H)+(0,2H-2b)+O(d_N)$.

The open segment between these points avoids **every** diamond. Its transverse coordinate $w=y-Hx$ increases from $b-(c+H)d_N$ to $2H-b+(c+H)d_N$. Its derivative with respect to $x$ is asymptotic to $(H-b)/N$. Hence for $a\le x\le 2N-a$ it has $b<w<2H-b$ for large $N$. Every obstacle lies in some $|w-2Hj|\le b$. In the two short end ranges only the column of the selected end obstacle is possible. At the first end the segment leaves the upper right side strictly outwards, and at the last it enters the lower left side strictly inwards. It cannot hit another copy in that column by the transverse coordinate bounds. This proves the claim.

Use specular reflection at the two ends of this segment. Leaving $p_N$ backwards before the reflection gives velocity $-Rv_N$, tending to the ray's velocity $-Rh$. The backward states for each fixed positive regular duration thus converge to the corresponding states of $\Gamma$. For the initial short time this follows directly from outward transversality at the upper right side and the limiting direction into the positive quadrant. Afterward use continuity along the fixed finite regular ray segment. At $q_N$, after reflection, the velocity is $Rv_N$. Translation back by the period vector and central inversion send this end to the first, with velocity $-Rv_N$. Central inversion of the entire unfolded position and velocity does not change the folded state. Thus the forward states for fixed regular durations at this end also tend to those of $\Gamma$. In forward time the approach to $p_N$ instead gives the reversed states $J\Gamma$.

## 3. All real times and regularity

Take nonempty relatively open sets $U,V$ in the regular phase space. We may work with ambient open interior boxes $\mathcal U,\mathcal V$ whose regular states belong to $U,V$, respectively. Indeed a regular side state can be approximated by regular interior states on its orbit. Choose smaller nonempty open boxes with compact closures in $\mathcal U,\mathcal V$. There is an $\eta>0$ such that a free flight for any signed time of magnitude at most $2\eta$ from the smaller target box stays in the target and in the interior, also for states in a sufficiently small neighborhood of its closure.

Choose a fixed positive time $s$ for which $\Gamma(s)$ is in the smaller target box, taking $s>2\eta$. The dense ray visits the box arbitrarily late since any finite initial segment has only finitely many directions. Choose finitely many positive times $r_1,\ldots,r_k$ with $J\Gamma(r_i)$ in the smaller starting box and with residues $r_i$ an $\eta/2$-net on the time circle of circumference $P$. Both choices follow from §1, using reversal of the starting box.

For every sufficiently large real $t$ there exist $i$ and a positive integer $N$ with
$$
 |t-r_i-s-\lambda-NP|<\eta .
$$
Here $N$ tends to infinity uniformly with $t$ since there are finitely many $r_i$. Start the orbit $r_i$ units before $p_N$ and continue until the desired time $t$. By (1) the remaining time after $q_N$ differs from $s$ by less than $2\eta$ for large $N$. The finitely many approach segments and the fixed departure segment converge as above. Hence in the unfolded model the starting and ending states fold into the required open boxes.

For completeness, this construction in the torus can ignore a possible passage through a marked right-angle corner during the long straight segment. Both endpoints in time are interior states, all diamond reflections of the finite path are transverse side hits, and the intermediate long flight otherwise misses the diamonds. There is an open neighborhood of unfolded initial states with the same properties at the **same time** $t$ and with the required folded endpoint conditions. In this neighborhood choose an orbit avoiding all singularities in both time directions. The forbidden set has measure zero. Indeed for any finite list of reflecting sides the unfolded condition of hitting a specified vertex is collinearity with a fixed developed point, a null condition. Take the countable union over these lists, including marked point lifts, and over the two time directions. Accumulation in finite time without a singularity is excluded by the separated obstacles and finite rectangular grid crossings on each straight flight.

This supplies an actual regular orbit from $U$ to $V$ for every sufficiently large $t$, proving the theorem.
