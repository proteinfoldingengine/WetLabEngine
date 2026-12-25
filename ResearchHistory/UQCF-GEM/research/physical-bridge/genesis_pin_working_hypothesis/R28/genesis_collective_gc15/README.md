# GC15 · Two separate reference rays suffice, three spoil the deletion test

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC15 · 25 Dec 2026 · conditional proof pending review. [Scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/7c38d8b6c842c749268cf6b7c17b9683996af2fd) · [GC14](https://github.com/proteinfoldingengine/WetLabEngine/commit/26ee58a799a59e6f8e4269d7bfedad895946b33f) supplies the idea. Full argument below.

For any split of 2^r+1 branches (integer r≥1) into two nonempty groups, only terminal labels P,R need be shared across groups. Each group has a different pole label. There is no comparison between poles. Every single label deletion, every path-edge deletion and every last internal pole-spoke deletion takes minimum dimension from three to two. For three or more nonempty groups the same terminal calibration itself breaks this deletion property. This is a threshold for this recipe only.

## Input

Distinct pure rays, unit-diagonal Hermitian PSD Gram completions, all phases and missing pairs free subject to distinctness. Minimum rank equals least complex span reproducing the listed fidelities |Guv|². Write D=2F−1. A qubit fit is equivalent to unit vectors with these dot products on the Bloch sphere. Unit vectors, steps and heights below generate numbers. They are not supplied coordinate constraints.

Put m=2^r, h=1/(10m), a=(m−1)h/2, b=(m+1)h/2. Branch j=0,…,m runs from P to R through r+1 private labels. Steps are h/2 times 1,2,4,…,m/2,m+1 followed by B_j=1+jh. Name the last two internal labels A_j,V_j. Assign heights:

* P,R and the first r private labels of branch zero have height 0.
* Private label k=1,…,r on branch j≥1 has height ((j−1)r+k)/(100(mr+1)).
* V_j has height √(1−q_j²), q_j=1/2+j/(10(m+1)).

The group containing branch zero uses sign +, the other uses −. Supply D(pole,u)=sign times height d_u for each label on each group's paths, including both terminals. Supply D(u,v)=d_u d_v+√(1−d_u²)√(1−d_v²) cos(step) on path edges only. Nothing else. In particular no terminal-terminal value.

## Exclusion

In any qubit fit each path's own pole defines north locally. Its terminal vectors are equatorial. Each consecutive azimuth difference is either sign of the step modulo 2π, since the common sign cancels in the height product. Binary subset sums are 0 through m−1, adding m+1 gives m+1 through 2m. Signed sums of all weights divided by two thus give exactly −m through m excluding zero. Orient the last step positively. Totals in [0.9,1.2] are minor angles, hence measure the same terminal distance regardless of pole. The index (distance−1)/h belongs to [j−m,j+m] in integers, excluding j. Branches 0 and m restrict it to 0 through m, each forbidden by its own branch. This rules out every qubit phase choice.

## Deletions

Choose the poles north and south. These are two distinct orthogonal rays. Actual heights can now be exactly d_u for every branch. To cut any edge of branch j choose terminal azimuths 0,B_j. On each intact branch i use signed half-sum j−i and positive last step. On the cut path grow the prefix forward and suffix backward using positive steps. Nonzero heights distinguish every private label except the first r on branch zero. When that branch is intact, its signed prefix positions stay within 0.1 of P and are distinct since each weight exceeds all earlier weights combined. When cut, those prefix labels attached to P increase strictly from P. If V_0 stays attached to R it has azimuth 0 and positive height, and preceding equatorial suffix positions are strictly negative. All are separated from R. Thus the fit is distinct. Restrict any incident cut fit to delete a nonpole label.

For deletion of the spoke to V_j alone, fit all other branches as above at separation B_j. Use negative binary steps to A_j. Rotate so A_j has azimuth 0 and R has g=B_j+a. Write q=q_j, d=height of A_j, u=q cos B_j. A southern unit vector V with fixed dot u against R has a continuous arc with vertical coordinate z from −√(1−u²) to 0. Explicitly use horizontal part u(cos g,sin g)+√(1−u²−z²)(sin g,−cos g). Its A_j dot must attain

    T=d√(1−q²)+√(1−d²) q cos b.

At the lower endpoint the dot is at most √(1−d²) q cos B_j cos g < T. At zero the dot is √(1−d²) cos(g−acos u)>0.8 since 1≤g≤1.15, 1<acos u<π/2 and d<0.01. Yet T<0.61. An interior solution is distinct from both poles and all other labels by height. Restricting this fit after removing the corresponding pole covers either group, since neither is empty. A nontrivial pair remains after each single deletion.

## Exact upper bound

Set separation 1 and fit branches 1 through m. Reach A_0 by negative binary steps as above. In three complex coordinates put the poles at the first and second basis rays. Use A_0=(1,1,0)/√2 and R=(1,exp(ig),0)/√2 with g=1+a. For c=cos(π/12), s=sin(π/12) we have 2cs=q_0. Use V_0=(c,sw,s√(1−|w|²)). Its positive pole fidelity is c². With ρ=|c+s exp(ib)| take w=(ρ exp(it)−c)/s between t=±arg(c+s exp(ib)). The endpoints are exp(±ib) and the interior has |w|<1 by expansion. The A_0 fidelity stays ρ²/2. The R fidelity ranges continuously between (1+q_0 cos(g±b))/2 including its target (1+q_0 cos 1)/2 since g−b<1<g+b in (0,π). The nonzero third component ensures distinctness. All other rays stay in the qubit.

## Why three poles fail

Retain three pole labels, both terminals and only one complete path including its private labels. This is a proper subset. In any qubit fit the terminal vectors are linearly independent in real three-space by the intact path's angle bounds. Their common perpendicular line contains only two unit vectors. Three distinct poles cannot fit. The reduced subset itself fits three complex dimensions: realize the one path in a qubit with its own pole, use the antipodal pole as second, and for the third take a normalized superposition of the normalized terminal bisector and a third basis direction with squared bisector weight 1/(1+|⟨P,R⟩|), after gauging their inner product positive. Both terminal fidelities are then 1/2 and the third pole is distinct. No full dimension claim for three groups.

This obstruction uses distinctness and exact terminal comparisons. It does not address other pole calibrations. The two-pole result still supplies common terminal labels and tuned numbers, and in qubit candidates the poles are forced antipodal whenever a path is intact. It does not establish independent records, any uniquely selected extra direction, or physical occurrence. Compactness keeps full qubit exclusion stable for fixed r even with coincidences, without guaranteeing stable deletion fits. No novelty claim beyond the comparison with GC14.

Run python3 verify.py (3.12.16, assertions enabled), compare expected.txt. Exact signed windows and cuts, floating southern solutions through r=8. General split independence, lift and three-pole argument are analytic. A qubit fit of the full two-group data or a failed single deletion refutes the relevant claim. Next test unequal terminal-pole values to escape the two-normal limit.
