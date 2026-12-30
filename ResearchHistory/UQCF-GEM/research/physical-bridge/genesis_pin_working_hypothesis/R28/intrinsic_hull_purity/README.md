# Which intrinsic information decides whether a retained qubit family excludes its center?

**F16/Q02-R28-INTRINSIC-HULL-PURITY · 24 December 2026 UTC · proposed working §4.19.4 · conditional theorem, author checked; independent challenge pending.** [Frozen prospective scope](SCOPE.md) · [symbolic checks](verify.py) · [replay](REPLAY.txt).

[The preceding collective-idle result](https://github.com/proteinfoldingengine/WetLabEngine/blob/46a8bebf6f9c90056910801f8194a41d67c5199d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/collective_idle/SURVIVAL.md) makes exclusion of the retained maximally mixed state consequential for the complementary degrees of freedom in its specified reversible model. But exclusion was supplied. Here **the six pairwise distances and only relative differences of individual purities** determine whether the center lies in the hull of any affinely independent four qubit records. For uniformly contracted tetrahedral distances, those distances alone never force exclusion. A sharp obstruction makes a decrease of less than one quarter in all six distances insufficient even to permit exclusion. No common-reference direction or absolute purity level is needed for the intrinsic decision; the actual relative purities and the common retained algebra remain input data, not consequences of the distances or physical onset.

## 1. Full-dimensional intrinsic test

Use standard finite QM. Let the four records be sigma_i=(I+x_i dot Pauli)/2, where x_i are real Bloch vectors of length at most one, and let p_i=Tr(sigma_i^2)=(1+||x_i||^2)/2. The six trace distances d_ij give ell_ij=4 d_ij^2=||x_i-x_j||^2. All records live in one identified qubit algebra. No origin, orientation or chosen reference state is supplied as coordinate data: the algebra's normalized identity fixes the center intrinsically.

Define e=(1,1,1,1)^T, H=I-ee^T/4, t=(sum x_i)/4, y_i=x_i-t, Y=[y_1 ... y_4]. The centered Gram is G=Y^T Y=-H ell H/2. With p the vector of purities and diag(G) its diagonal vector, define

    q=H p - H diag(G)/2.
    G v=q,       e^T v=0.

The equation is uniquely solvable if the four vectors are affinely independent, i.e. rank G=3. Indeed expanding each purity gives q_i=t dot y_i, since sum y_i=0. Therefore q=Y^T t. On e-perp, G is positive definite. Y^T(Yv-t)=0 then gives Yv=t because Y has full row rank. The unique barycentric coordinates of the maximally mixed state are

    lambda=e/4-v.

They sum to one and [x_1 ... x_4] lambda=t+Ylambda=0. Hence:

    I/2 outside conv{sigma_i}  iff  min_i lambda_i < 0.

This is an iff test, including boundary equality; it uses no measurement, supplied direction, optimizing physical process, or absolute purity value. Simultaneously permuting input records permutes lambda, and any common unitary conjugation preserves the scalar input. The geometry alone is centered at t, not necessarily I/2. It is the additional purity comparison that fixes the latter relative to the geometry. These are exact mathematical record relations, not a physical reader.

Rank three is essential for this relative-purity-only test. E.g. four records with vectors (+/-1/2,0,0),(0,+/-1/2,0) and the same four with common displacement (0,0,1/2) have the same distances and relative purities and all are valid states. Only the first hull contains zero. The discarded perpendicular displacement cannot be recovered from these data. Full individual purities would expose that particular ambiguity. This control does not claim that the degenerate sets are the original tetrahedral input or a calibrated occurrence.

## 2. The inherited tetrahedral case: scalar criterion and sharp feasibility

Use the original four unit vectors r_i of #575, r_i dot r_j=-1/3 (i!=j), sum r_i=0. For a common retained qubit CPTP map Phi write its action on Bloch vectors as x=T r+t. Suppose all six retained trace distances equal s times the originals, with s>=0. This hypothesis supplies only a uniform contraction factor, not its value or an orientation.

The three differences from any fixed vertex form a real basis. Their lengths and all mutual inner products (by polarization from the six distances) scale by s^2. Consequently T^T T=s^2 I. For s>0, T=s O with O orthogonal. For s=0, T=0. Positivity on the entire input Bloch ball gives |t|+s<=1 (choose the input mapped in the direction t for s>0; if t=0 use any direction). This is necessary for CPTP; we do not assume every orthogonal O is CPTP. Sufficiency for the examples uses O=I and the explicit CPTP mixture

    Phi(rho)=s rho +(1-s) Tr(rho) tau,
    tau=(I+[t/(1-s)] dot Pauli)/2       (0<=s<1).

It is valid whenever |t|<=1-s. At s=1, identity is valid and |t|=0. Each such map admits a pure-blank isometric realization preserving all full input inner products and distances; the map and application are supplied, not derived.

For s>0, G=(4s^2/3)H and diag(G)=s^2 e. Thus

    lambda_i=1/4-3(p_i-mean p)/(4s^2),
    I/2 outside hull iff max_i(p_i-mean p)>s^2/3.                     (1)

Equivalently, the largest projection t dot O r_i exceeds s/3. In particular, **equal individual purities force the center to remain in the hull**, since affine independence gives t=0. A positive contrast of purities by itself is not sufficient: the quantitative test (1) is exact. An unavoidable source-internal scalar inequality, rather than merely existence of a chosen receiver direction, accompanies an *already required* hull exclusion. If exclusion holds, the minimum purity deviation is at most minus one third of the maximum (their sum is zero), so

    max p - min p > 4s^2/9.                                        (2)

The strict lower infimum is attained asymptotically for each 0<s<3/4: take t=(s/3+epsilon)r_1 with epsilon positive tending to zero, less than 1-4s/3. Then the maximum purity is uniquely at r_1, the other three purities equal, and the spread is (4/3)s(s/3+epsilon). Equality in (2) at this limiting face is *not* exclusion. No vertex is selected by the premises; permuting the family gives the other examples.

Now set delta=dist(0,conv{x_i}). The centered regular tetrahedron contains the closed ball of radius s/3; its four face inequalities are (O r_i) dot y >= -s/3. Consequently delta<=max(0,|t|-s/3)<=max(0,1-4s/3). The maximum is exact: use O=I, t=(1-s)r_1. If t>=s/3 in norm, the nearest point is t-s r_1/3 on the center of the opposite face (its dot with r_1 is the smallest possible). Otherwise the origin lies inside the translated inscribed ball. The formula holds also for the collapsed s=0 family.

    max over admissible common retained qubit channels delta
          = max(0,1-4s/3),       0<=s<=1.                           (3)

For the common-reference statistic b of #575, b=(1-delta)/2. Proof: if delta>0, the nearest hull point z obeys z dot(x_i-z)>=0 (projection onto a closed convex set). Choosing the Bloch reference vector -z/delta gives each overlap <=(1-delta)/2; no reference can beat this because its maximum linear pairing is at least its pairing with z, at least -delta. If delta=0, use the zero vector reference, and the same lower bound follows because zero is a mixture. This characterization is a static optimization over valid density matrices, not a physical procedure.

It follows that strict exclusion is **possible iff 0<=s<3/4**, and never necessary from distance data alone, because the centered depolarizing channel t=0 gives the same six distances for every s. The original ceiling b<=1/3 requires delta>=1/3, hence **s<=1/2**, and that bound is attained. In general b<=c<1/2 is possible exactly for s<=3c/2 if 0<=c<1/2. No claim that the complementary bound of #575 has been optimized under these new distance constraints.

## 3. Exact controls and physical limits

At s=1/2 the centered channel and t=r_1/2 both have all six distances scaled by 1/2, and use the same input family. Both can be globally isometric with a pure blank via the Kraus construction in verify.py; the latter reaches b=1/3, the former gives b=1/2. The unshifted channel is a counterexample to deriving exclusion from all six retained distances. In the shifted channel the purity deviations are 1/4,-1/12,-1/12,-1/12 and the intrinsic test returns exclusion. In the centered channel all are zero. At s=3/4 with |t|=1/4 along r_1, the center belongs to the opposite face; negative barycentric coordinate is strict. At s=0 the relative purities can all agree even though a constant noncentered output excludes I/2, demonstrating the rank restriction. The identity control s=1 has delta=0, retains all the original information on the source and has a constant full complementary record. Equal purities at positive s disallow exclusion, even when the channel is not identity. Relabeling and unitary conjugation preserve the decision.

The proof depends on the full-dimensional common retained qubit algebra and the comparisons on its four records. It does not derive the algebra, the existence of such records, their purity changes, or a native operation. The pure-blank example shows feasibility while retaining global information, not that an accepted physical occurrence has exactly these properties. In the supplied reversible #575 model, an independently established intrinsic inequality (1) implies the center-exclusion premise and hence its nonzero complementary-distinguishability conclusion. That isolates a measurable relative-purity condition rather than presupposing reference alignment; the condition cannot be inferred from the preserved pair distances. No receiver is selected and no actual distinguished outcome, interaction or time is obtained. The strongest falsifier is a full-dimensional four-state counterexample to the barycentric test, a CPTP uniform contraction above 3/4 with strict exclusion, or a channel above 1/2 reaching the 1/3 ceiling. The next physical test is to identify an independently inherited occurrence that already fixes such a purity inequality in a common retained algebra, rather than constructing a new map that satisfies it. No C3 and no independent security investigation.
