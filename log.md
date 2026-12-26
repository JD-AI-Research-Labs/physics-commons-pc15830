# Research and verification notes

## Scope and sources, 26 December 2026

Following the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt), we checked the [founding catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json). It lists the full regular flow question as PC-15830, identifier PC-015830, open and assessed by experts. The [contribution list](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json) and searches of the [issue tracker](https://github.com/OpenRSI-Foundation/physics-commons/issues?q=%2215830%22) by number, both identifier forms and billiard mixing keywords yielded no prior submission to this question in this review. No official algorithmic checker applies.

The other candidates considered included polynomial complexity of generalized diagonals in typical polygons (PC-15831) and regularity of Lorentz-gas diffusion with respect to density (PC-15760). These ask for control over arbitrarily long singularity itineraries or transport series. PC-15830 has a specific opportunity. One can try to make arbitrary finite visits persist under perturbation, and obtain **all** large times from an explicit corridor once the visits are available. This would connect the full angular phase space, a condition left open by results on individual directions.

* [Chaika and Forni, Question 1.6](https://arxiv.org/pdf/2003.00890#page=4) asks about topological mixing alongside several measure questions. Here the quantifier over every sufficiently large real duration is essential.
* [Chaika and Fickenscher, §6, Theorem 4](https://arxiv.org/pdf/1304.8127#page=13) study mixing for a fixed direction in an L-shaped billiard. An open set of initial velocities is part of the present problem.
* [Bobok and Troubetzkoy, Theorem 1](https://arxiv.org/pdf/1702.08260#page=3) give topological weak mixing for discrete billiard maps and shifts. The continuous travel times matter here.
* [Hu, preprint](https://hexagonmath.org/pdf/2612.05241v1) reports Liouville weak mixing on the full phase space of every irrational simple polygon. Weak mixing leaves open the possibility of arbitrarily late exceptional times. The catalogue also points to a [Zenodo copy of work on weak mixing](https://zenodo.org/records/25152798/files/irrational-polygon-billiards.pdf) that was unavailable for direct inspection. The proof here uses neither weak mixing result.

The literature search included “topological mixing” and “topologically mixing billiard flow” with “polygonal billiards” and the original question number. The comparisons above describe the sources inspected, without claiming an exhaustive search or priority.

## How the proof developed

A nearly periodic straight flight can supply a long delay in multiples of the period. Its end directions are constrained by the sides next to the grazing tips. Central inversion makes the two exterior pieces correspond to opposite time orientations of the **same** ray. The extra issue is whether one can choose its visit times modulo the period. Density in ordinary phase space alone leaves a possible timing obstruction.

Rational-angle approximants give finitely many angle sheets and allow exact control of tip-to-tip flights. The first reduction was to separate obstacle size from the period lattice by algebraic independence. Replacing the intermediate contacts by either end of the supporting side then turns the obstacle-size coefficient into a cyclotomic relation. The angular range bounds consecutive horizontal indices and isolates the periodic cylinders.

On their complement a time obstruction would give a continuous character on the symbolic extension. Integrating its integer correction exposes a mismatch between the quadratic area and the affine transverse interval lengths. This gives the required density with time recorded. The approximation step only needs finite visits of the ray. A direct geometric estimate, independent of the rational approximations, then covers every sufficiently large time.

## Separate finite diagnostics

Run the command in the [overview](README.md) with the supplied [Python program](verify.py). The observed output was

~~~text
12 angles, local words by impact count 0 through 4: [4968, 9936, 19872, 39744, 79488]
Words with W = 0: [1104, 176, 0, 0, 0]
8 connecting flights, 14800 intermediate obstacle tests
~~~

1. The first test uses all $p/q$ in the angular range with $q=11,13,17,19,23,29,31$ and $H=0.42$. It enumerates tip choices, starting sheets and lists of zero through four intermediate sides satisfying the local normal-sign conditions. These are necessary conditions only. It also checks each sheet change by reflecting the velocity vector directly. These velocity tests use floating point, with a lower bound of $10^{-8}$ on the absolute normal component in the stated normalization. The computation of $(1+\omega)W$ uses exact rational coefficients and the side midpoints. Reduction modulo $X^q-1$ followed by comparison of all coefficients tests vanishing. For surviving words of length zero it tests reality of $U$ up to a nonzero scale. For length one it checks the velocity signs and tests all opposite centre shifts of absolute sizes one through four, up to simultaneous sign reversal.
2. The second test uses exact rationals with $(H,a,\tan\alpha)=(2/5,1/25,3/2)$ and $(4/9,1/28,4/3)$ and $N=200,500,1000,2000$. It checks the chosen sides, the monotone transverse-coordinate bounds and a squared length estimate implying $|\,|q_N-p_N|-NP-\lambda\,|<1/(N\sqrt{1+H^2})$. For every potentially relevant intermediate diamond it also checks the strict separating inequality of the line against the support function of that diamond.

The test parameters are chosen for the individual formulas. They do not purport to realize the residual existence conclusion. The infinite-word, minimality, Baire and all-times arguments are analytic.

## Complete review

We rechecked the question and its full regular phase space, the exact direction convention, the unfolding and sheet signs. We examined all three endpoint cases for the saddle connections, in particular the reduction modulo the prime and the single reflection case. We checked connectivity after removing the closed cylinders, the treatment of marked corners, recurrence and the finite return strips, the symbolic extension, the affine dependence of its interval lengths and the quadratic area obstruction. We also verified that the argument for the singular starting ray uses only its ordinary forward crossings, that finite visits persist under changing the table, and that perturbing off exceptional trajectories in the final construction preserves the actual time. Two independent reviews found no unresolved issue. The diagnostics were repeated on the assembled version, agreeing with the recorded values. We checked references, scope, reproduction, credit and licensing. The proposed analytic solution remains subject to expert review.
