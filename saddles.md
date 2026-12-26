# The rational unfolding and its saddle connections

Use the [table and notation](README.md). Suppose $\alpha=p\pi/q$ for a prime $q\ge11$ and that $H,a$ are algebraically independent over the real algebraic numbers. In particular $b=a\tan\alpha<H/2$. These parameters are dense for each fixed such $\alpha$.

## Sheets

Identify the physical plane with $\mathbb C$ and put $\omega=\exp(2\mathrm i\alpha)$, a primitive $q$-th root. The reflections in the two side directions of the diamond generate the $2q$ maps
$$
 g_{j,\nu}(z)=\omega^j\begin{cases}z&\nu=0,\\ \bar z&\nu=1,\end{cases}
 \quad j\in\mathbb Z/q,\quad \nu\in\{0,1\}.
$$
Indeed their product rotates by $4\alpha$ and $q$ is odd. Take one copy of the punctured torus for each $g$, drawn in coordinates transformed by $g$. Here the puncture removes the open diamond. At a diamond side with linear reflection $R_s$, join the copy $g$ to $gR_s$ by identifying the same physical points on that side. The two charts differ there by a translation and the interiors are opposite. Thus we get a compact connected translation surface. The four tips are cone points. For instance the angles around a vertical and a horizontal tip are respectively $2q(\pi+2\alpha)$ and $2q(2\pi-2\alpha)$, each an integer multiple of $2\pi$.

Motion in the fixed surface direction $h$ has velocity $g^{-1}h$ in the physical torus of sheet $g$. Write $\theta=\arctan H$. This physical velocity has entries
$$
 \cos\chi_j,\quad (-1)^\nu\sin\chi_j,\qquad \chi_j=\theta-2j\alpha .
$$
No such direction is axial or parallel to any diamond side by the choice of $H$. Call index $j$ **horizontal** when $|\tan\chi_j|<\tan\alpha$ and **vertical** otherwise. These words always refer to this comparison. Index 0 is horizontal. The intervals for the two types on the angle circle modulo $\pi$ have lengths $2\alpha$ and $\pi-2\alpha$.

## Claim

The only saddle connections in direction $h$ are the following four loops. In each of the two sheets $j=0$, a straight line through the upper or lower tip goes once around the torus to that same tip. A saddle connection here means a straight segment between cone points with no cone point in its interior.

To prove this claim, take such a segment with $N$ intermediate diamond-side reflections. There are finitely many since distinct obstacles are separated by a positive distance and a reflected path cannot immediately return to the same convex obstacle in the plane. Write $g_i=g_{j_i,\nu_i}$ for the sheets of the consecutive flights, $0\le i\le N$. An impact on a side in quadrant $(\sigma,\tau)$ of its own diamond, $\sigma,\tau=\pm1$, changes the label by
$$
 \nu_{i+1}=1-\nu_i,\qquad
 j_{i+1}-j_i=-(-1)^{\nu_i}\sigma\tau\pmod q . \tag{1}
$$
This follows since that side has angle $-\sigma\tau\alpha$.

For $i=0,\ldots,N+1$ write $p_i$ for the physical contact point relative to the centre of its obstacle. The first and last are tips. Let $(2m_i,2H n_i)$ be the difference of the centres during flight $i$. The developed displacement is
$$
 Z=\sum_{i=0}^N g_i(2m_i+2\mathrm i H n_i)
   +g_N p_{N+1}-g_0 p_0+
   \sum_{i=1}^{N}(g_{i-1}-g_i)p_i . \tag{2}
$$
For an intermediate contact $p_i$ the last summand is unchanged if $p_i$ is replaced by either tip of its side, $\sigma_i a$ or $\mathrm i\tau_i b$, since the linear maps agree on the side direction. Consequently $Z=U+HV+aW$ with algebraic complex coefficients. The direction condition $\operatorname{Im} Z=H\operatorname{Re} Z$ and independence of $H,a$ give
$$
 W=0,\qquad U=2\sum_i m_i\omega^{j_i}\in\mathbb R_{>0},\qquad V=\mathrm i U .
 \tag{3}
$$
Positivity uses the orientation of the trajectory.

The tips at the two ends must be of the same type. Indeed for mixed types use horizontal tips for every intermediate replacement. For the one vertical endpoint use
$$
 \mathrm i b/a=\frac{\omega-1}{\omega+1}.
$$
Multiply $W=0$ by $\omega+1$ and reduce at $\omega=1$ modulo $q$. This is valid since the minimal polynomial is $1+X+\cdots+X^{q-1}$, of value $q$ at one. All intermediate terms and the vertical tip vanish, leaving $\pm2$, impossible.

We use another consequence of that minimal polynomial. An integer relation $\sum_{j=0}^{q-1} c_j\omega^j=0$ forces all $c_j$ equal.

## Ends on horizontal tips

Use the horizontal tips in (2), and write $\sigma_i$ for their signs, including the two endpoints. The zero coefficient $W$ gives
$$
 \sum_{i=0}^N (\sigma_{i+1}-\sigma_i)\omega^{j_i}=0 .
$$
The grouped coefficients sum to $\sigma_{N+1}-\sigma_0$ of absolute value at most two. They are all equal, so all are zero.

In any horizontal flight, the outgoing contact must have $\sigma_i=\operatorname{sign}\cos\chi_{j_i}$ and the incoming one $\sigma_{i+1}=-\sigma_i$. Indeed the horizontal contribution to the outward normal component
$\sigma v_x/a+\tau v_y/b$ dominates. The same test applies to a horizontal tip since the two incident sides give the same sign. Every use of that index would therefore contribute the same nonzero coefficient. No horizontal flight is possible.

Two consecutive indices cannot both be vertical. The angular step modulo $\pi$ has shortest length $\pi-2\alpha$, the whole width of the open vertical interval. Thus $N=0$. Now (3) forces $j_0=0$ since $\omega^j$ is real only for $j=0$, contradicting verticality.

## Ends on vertical tips

Using the vertical tips in (2) and dividing out $\mathrm i b$ in the vanishing part gives
$$
 \sum_{i=0}^N(-1)^{\nu_i}(\tau_{i+1}-\tau_i)\omega^{j_i}=0. \tag{4}
$$
Again the grouped coefficients are all equal. At a vertical index every use has contribution $-2\operatorname{sign}\sin\chi_j$ by the same normal-component test. There are vertical indices of both signs, since the $\chi_j$ are equally spaced as a set modulo $2\pi$ and each such interval has width $\pi-2\alpha>\pi/3$. At one sign the grouped coefficient can only be nonpositive and at the other only nonnegative, with unused indices contributing zero. Thus the common coefficient is zero, and no vertical index occurs.

A connected run of horizontal indices in the cyclic index graph has size at most two. Three consecutive ones would require $2(\pi-2\alpha)\le2\alpha$, whereas $\alpha<\pi/3$. More explicitly, on the circle modulo $\pi$ the successive steps may be drawn in the same sense with length $\pi-2\alpha$. They cannot skip the whole open vertical interval, of that same length, between two horizontal points. By (1) the sequence therefore alternates between two adjacent indices if $N>0$. Each of these has a fixed $\nu$ throughout those visits.

There cannot be an interior flight, that is, one between two side impacts. For a fixed one of the two indices, the other index is its only allowed neighbor. When a flight starts at a side, its $\sigma_i$ is the sign of its horizontal velocity and the preceding index step fixes $\tau_i$ by (1). When it ends at a side, $\sigma_{i+1}=-\sigma_i$ in the interior case and the next step fixes $\tau_{i+1}$. These two steps are opposite and the parity flips. Thus $\sigma_i\tau_i=\sigma_{i+1}\tau_{i+1}$, so $\tau_{i+1}=-\tau_i$. Every interior flight of this index gives the same nonzero contribution in (4). A first or last flight at the same index can only give that contribution or zero. In fact its side contact has the same sign as the corresponding end of the interior flight, and the tip at the other end has just two possible signs. This contradicts zero grouped coefficient.

It remains to exclude $N=1$. Both horizontal flights have $m_i\ne0$. Indeed with no horizontal centre shift their horizontal displacement would be at most $2a$, so their vertical displacement would be less than $2b$. Distinct such obstacles are vertically at least $2H-2b>2b$ apart. A chord back to the same convex obstacle is impossible. The signs of $m_0,m_1$ are those of the horizontal velocities and are opposite. Two adjacent horizontal indices cannot have the same cosine sign since the angular step $2\alpha$ is the width of one horizontal interval on the full circle. But (3) gives
$$
 m_0(\omega^{j_0}-\omega^{-j_0})+m_1(\omega^{j_1}-\omega^{-j_1})=0 .
$$
All grouped coefficients vanish since their sum is zero. For distinct indices and nonzero $m_i$ this requires $j_1=-j_0$ and $m_0=m_1$, impossible.

Finally for $N=0$ equation (3) requires $j_0=0$ and the endpoints are identical tips relative to their centres. The motion is along $(1,\pm H)$, with the sign given by the sheet. In these sheets the obstacle projects onto $[-b,b]$ in the coordinate $y\mp Hx\bmod 2H$, attaining its extreme values only at the two vertical tips. The four lines in the claim therefore give exactly the first-return saddle connections described there.

## The connected complement and the special ray

In each sheet with $j=0$ remove the closed periodic band where $y\mp Hx\bmod 2H$ lies outside $(-b,b)$. Its area is $4(H-b)$, and its two boundaries are precisely the saddle loops just found. The remaining open surface $M$ with the cone points omitted is connected. In each altered torus sheet the remaining strip minus the obstacle is connected. In the transverse coordinate $r=y\mp Hx\in(-b,b)$, the circle of $x$ values modulo 2 has one closed interval removed, an interval inside $[-a,a]$. Every remaining fibre therefore connects to $x=1$, and that section connects the fibres. The other sheets have connected interiors. All open side identifications remain and their sheet graph is connected.

The ray in the [overview](README.md) lifts to the direction $-h$ in the sheet with $g=R$. It leaves the tip into the interior in a sheet with nonzero index. It can never hit a cone point, by the classification just proved after reversing the segment. It cannot cross a boundary saddle loop, as the motion is parallel to it in local charts. Nor can it pass through a right-angle corner of the original table. Such a corner lifts to a point $c$ of the torus with $2c=0$ away from the obstacle. Continuing the segment by its reverse followed by the central inversion about $c$ gives a straight continuation in the billiard sense from the initial tip to the opposite tip. This would give a forbidden saddle connection. Thus all positive times of the ray are regular in the forward direction.
