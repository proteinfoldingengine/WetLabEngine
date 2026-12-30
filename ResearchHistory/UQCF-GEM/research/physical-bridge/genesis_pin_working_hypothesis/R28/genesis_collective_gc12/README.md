# GC12 · Three branches that fit two at a time

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC12 · 25 December 2026. Conditional mathematical result, author proof for challenge. Scope ab6121e87e182b89c6488cc7ad4257fb84206ef8. Extends [GC11](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8076349704) with a different obstruction.

**Result.** There is a closed box with nonempty interior of 21 supplied pair fidelities on 14 distinct pure rays. Every two whole branches admit a common qubit fit. All three together require exactly three complex dimensions. Deleting even one supplied comparison restores minimum two. The single constraint shared indirectly is the fidelity of two terminals, which is never supplied. Each branch separately leaves separated alternatives for it. Checking two branches at a time misses the contradiction in two dimensions.

## Meaning and controls

For finite labeled normalized complex rays supply Fij = |⟨i,j⟩|² on listed pairs. Minimize rank over all PSD Hermitian unit-diagonal Gram completions with those magnitudes, all phases and all missing pairs free. Require distinct labels to be different rays here. The lower bound even allows coincidences. An empty feasible set is infeasible, not a rank. By Gram factorization minimum rank is least span dimension. In each fit a ray outside the span of a selected subfamily has strictly positive squared projection onto its orthogonal complement, a possible one-sided test with zero response on that subfamily if projective tests were supplied. No test is used to impose the constraints. The extra independent direction is an existential span requirement. It gives no named new ray, canonical basis, independently readable record, factorization, preparation, dynamics or physical occurrence. Static fits suffice. The model supplies quantum kinematics, labels, incidence and numerical comparisons. Neither the graph nor values are derived from bare information. Center coincidences among numbers are dispensable within the box.

For three distinct rays with magnitudes a,b,c in (0,1), every pair needs two. The determinant ranges over 1−a²−b²−c² ± 2abc (one free cyclic phase). Negative maximum excludes completion, positive minimum forces three, otherwise determinant zero is attainable and all smaller principal minors are positive, giving two. Equal 1/3 forces three, equal 1/2 allows two. Unequal (1/5,1/3,2/5) forces three, (3/5,4/5,1/10) allows two, (9/10,9/10,1/10) is impossible. Thus necessity is conditional. For GC12, every proper vertex subset omits an edge since there are no isolates. Restrict an appropriate deletion fit. Every single-vertex deletion retains an edge, so the maximum proper-subset minimum is two. Every subset with at least two distinct labels needs at least two.

## Data

Write D=2F−1. In a qubit this is exactly the dot of unit real Bloch rows (expand the rank-one projectors in the Pauli basis). Conversely every such row gives a ray. This parametrizes all qubit phases, with no real-amplitude restriction. We only use a Bloch sphere to test rank ≤2 and to construct fits.

Take terminals P,R. In each branch k=0,1,2 use fresh x,y,p,q and prescribe xp,xq,yp,yq,pq,Px,Ry. Put e=1/100. Choose (lo,hi) respectively (−e,0),(0,e),(−e,e). Write X=√(3/8), t=(lo+hi)/(4X), s=√((1−(hi−lo)²)/2−t²). In the listed order take centers

    X, X, t−s, t+s, 0, 1−5/10⁹, 1−5/10⁹.

Allow each D independently to differ by at most 10⁻¹¹, i.e. absolute F radius 5×10⁻¹². This is sufficient, not optimized. Use A,B,C,Dy,H for the first five actual numbers. Call the last two angles (arccos of the entries) a,b. Both lie strictly between 0.00009 and 0.00011 radians by the cosine Taylor bounds in verify.py.

## Why qubits fail

Set p=(1,0,0), q=(H,√(1−H²),0). Define J(r,v)=(v−Hr)/√(1−H²). The rows x,y have first coordinates A,C, second coordinates L=J(A,B), M=J(C,Dy), and third coordinates of absolute values N=√(1−A²−L²), T=√(1−C²−M²). Both are strictly positive. Hence the exact options for x·y are AC+LM ± NT. Each stays within w=10⁻⁷ of its respective lo or hi, by rational interval evaluation. Independently, the four-row determinant changes sign across each of the two w windows and is quadratic in x·y.

Since chord is at most angle, |P·R−x·y| ≤ a+b. The three terminal windows of radius w+0.00022 about −e,0,e are disjoint. No window occurs in all branches. This excludes every qubit completion. With a supplied terminal dot admitting fits for each branch, ordered pairs could instead be aligned by an orthogonal map, permitting gluing if collisions are allowed. Compare [Laurent and Varvitsiotis, Gram dimension, clique sums](https://homepages.cwi.nl/~monique/files/LaurentVarvitsiotis.pdf#page=6). Here the separator is incomplete and the rank question concerns a specified table. No priority claim.

## Attaching a branch

Fix terminal dot d in {−e,0,e}. Suppose the inner pair has dot z within w of d. Write θ=acos d, φ=acos z, so |θ−φ|<2w by the derivative bound. Choose the intermediate angle P,y near θ. It forms strict spherical triangles with sides (θ,b) and (a,φ), because the gaps are smaller than the short sides and all perimeters are below 2π. This is an open interval of choices. Construct y then x by these triangles, aligning the inner pair by an orthogonal map. Along either fixed choice of triangle signs the positions vary analytically. Both x and y vary, since varying P,y moves y, and a fixed x would confine y to the intersection of two independent planes with the sphere (x is near P and far from ±R). Thus they sweep arcs of their respective arm circles.

For any two branches choose the shared option as d. After any edge loss in branch k take d equal to the option missing there. The other two attach as above.

* Loss of pq. Use x·y=d. Each triangle xyp, xyq is strict by its determinant >1/10. Put p,q on opposite sides of span(x,y).
* Loss of one peripheral comparison, say xp. Again set x·y=d. Form xyq and attach ypq along yq. The second is a strict original triangle since T>0. Interchange x,y or p,q for the other losses (N,T ensure both original triangles are strict). The missing pair cannot collide since its two endpoints have different dots with the opposite inner endpoint, one d and one of A,B,C,Dy with magnitude >0.02.
* Loss of one arm. Use an intact diamond at either allowed fold. Place the attached end on its arm circle. Rotate the rest around it freely. No other inner row is parallel or antiparallel to that end.

These constructions give distinct rays. Within an intact diamond all listed dots are interior and the fold is near zero. The broken cases were checked above. With both arms present each inner endpoint avoids both terminals by the short positive angles and terminal separation. Each auxiliary row p or q has a retained dot of magnitude <0.8 with at least one moving endpoint. If constant along the parameter interval it would have to be parallel to that arm axis to have constant dot on a circle arc, inconsistent with the dot bound. Analytic alignment is available by orthonormalizing the ordered inner pair and completing by cross product. Thus coincidences with any finite set of previously placed rows can be avoided, since a nonconstant analytic path hits a fixed point only at isolated parameters in the interval. For one arm, first avoid prior rows with the attached end and then use the free rotation for the remaining rows. This also proves distinctness for the two-branch fits.

## Simultaneous qutrit fit

Take d=0 and attach the first two as qubits. In the last branch keep p,q and x=(A,L,N) in a qubit. Set

    c=(1+u)C+u, m=J(c,(1+u)Dy+u), n=(u−Ac−Lm)/N.

The polynomial c²+m²+n²−1 is strictly negative at 0 and positive at 1/1000 throughout the box (interval replay). At an interior root use the unit Bloch row (c,m,n) for a qubit representative v. Replace that representative by (v+√u h)/√(1+u), h a unit vector orthogonal to the qubit. Its fidelities against p,q,x divide by 1+u, giving precisely C,Dy,0 in D convention. This is a static construction of rays.

Use the two-arm construction for a target qubit pair of dot zero, avoiding prior rows. Rephase the ordered source and target pairs to have equal inner products. Their two-vector isometry extends to a qutrit unitary, hence both arms fit. Neither p nor q lies in the source pair span, whose intersection with the original qubit is exactly the x line because u>0. They therefore avoid all earlier target qubit rays and remain distinct from each other. This proves the upper bound without imposing a qutrit on the lower-bound argument.

## Replay and checkpoint

Python 3.12.16, standard library. Run python3 verify.py with assertions enabled and compare stdout to expected.txt. Bounds use exact fractions with outward square roots. The 21 identity checks enumerate the repair assignment and reject corrupted lists. Triangle checks are grouped by type. They do not numerically solve 21 embeddings. Review the geometric proof separately. A qubit full fit or failure of any deletion anywhere inside the box refutes the conclusion.

Next check signed disposition on #284 and route through the sole coordinator. Investigate arbitrarily many parallel branches via a fan of triangles about a common axis within each branch. Signed azimuth increments could realize grids with one omitted value per branch. Test both unintended reflected sums and whether deleting each spoke releases the missing value. This extension is open.

