# Can locally valid distinctions exclude every unchanged configuration?

F16 · proposed Q01-R27-JOINT-EXCLUSION · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**Yes for specified opposing orders if both lists must describe one state. No compulsory occurrence follows.** In an exact R27 example, neither of the two opposite local orders can be kept alongside the other. Preserving all labeled absolute score differences instead leaves exactly two global states. The same geometry permits either state indefinitely in the sense that no change is required by its equations.

## What is supplied

Use the archive at t=1. The first seven rank-one projectors P₀,…,P₆ are the four originals and three intersections of [the previous construction](INTERSECTION_BRANCHES.md). Work on their occupied three-dimensional span. Take a second copy Qⱼ=T Pⱼ T† where T is the endpoint exchange U of that construction extended by +1 on the orthogonal residual. In its plane basis,

    U = [[−11√530, i√6095],[−i√6095, 11√530]] / 265.

T is a Hermitian unitary. The two lists contain twelve distinct projectors, with Q₀=P₂ and Q₂=P₀. Their derived strongest-pair intersections differ. This is one admissible joint placement. It is not claimed to be the unique placement. T specifies relative coordinates, with no physical operation. A score is tr(ρP). The question is whether one density operator can account for both lists. Separate states are allowed as a control. No preparation, readout or transition is postulated.

## An order contradiction without fixing score values

Put a=18(24−√530)/5, b=(62√530−1419)/5, c=a−(1+b)/2. All are positive and 2c+b+1=2a. Define

    C(P)=c(P₀+P₂)+bP₄+P₅−a(P₁+P₃).

Substituting the projectors gives C(P)=C(Q) exactly. Equivalently this traceless combination commutes with T. Its coefficients certify an identity among existing projectors. They do not assign physical population weights.

Suppose scores 1 and 3 are each below all four scores 0,2,4,5 in the first list. Then tr(ρ C(P))>0 since the two sides of the comparison have equal total coefficients. Suppose 1 and 3 are each above all four in the second list. Then tr(ρ C(Q))<0. No common state can meet these orders. The proof requires no specific gap magnitude or comparison involving score 6. The common endpoints may agree exactly, and the contradiction goes beyond assigning different values to the same ray.

## Exact local witnesses and what survives

In the f,g,n basis of the verifier set E=diag(1,1,0), d²=4770/5184 and

    A=P₀+P₂−(1+d²)E+2d²(I−E),
    Y=(T+I)|g⟩⟨n|,
    X=A/8−(Y+Y†)+i(Y−Y†)/2.

The [exact script](joint_exclusion.py) checks X=X†, tr X=0, TXT=X and tr(X²)<100. Thus ρ±=I/3 ± εX are full rank for every 0<ε≤1/32 by the operator norm bound. On both lists the scores of X in index order, rounded for readability, are

    v = (0, −1.668661, 0, −1.625493, 1.227339, −0.229601, −0.993696).

Use ρ+ on P and ρ− on Q. Both assign 1/3 to both common endpoints. All eight strict comparisons per list hold with opposite signs. At ε=1/32 the smallest required gap is about 0.04362 and the incompatible contrast values are approximately ±0.419395. Separate descriptions coexist without contradiction. Their identification as descriptions of the same state fails.

Now fix only the 21 labeled absolute score differences per list from this example at any one ε. Twenty in each list are nonzero. This preservation criterion refers to real projector scores, not to all quantum distances or the direction of an inequality.

1. Distances on a labeled real line determine the coordinates up to translation and reversal. Fix two distinct scores. The difference of the two squared distances from any third score determines that score after the first two are placed. Hence each list must have the form m ± εv. The shared endpoints require the same m in both lists.
2. Since C is traceless, a common shift cancels. Its nonzero contrast forces the two signs to agree. Both opposite assignments are excluded.
3. A common sign is realized by ρ+ or ρ−. The twelve projectors span all nine real Hermitian directions, and their differences span the eight traceless ones. This follows from the [joint consistency theorem](VISIBILITY_CONSISTENCY.md) and is checked independently for this placement. Subtract the corresponding candidate from any other solution with that sign. A constant score shift on every projector requires the difference to be a multiple of I. Trace one forces that shift to vanish.

Therefore **exactly two** states realize all the unsigned gaps on this occupied space. The two assignments reverse all strict inequalities together. The data select neither sign. If the common magnitude scale is free, a continuous family is again available. In particular the result does not quantize strength. A continuous path between the two signs cannot preserve every nonzero labeled distinction, since a reversing real gap must vanish somewhere. No path is assumed by the theorem.

## Consequence for initiation

The two conflicting orders are locally possible, not locally compulsory. They cannot be the initial properties of a single existing quantum state in this model. Keeping the orders and imposing a common state leaves no solution at all. Keeping only unsigned differences allows two static solutions. Requiring a single configuration while starting from distinct local assignments would be an extra premise. Neither case provides a rule for selecting or realizing a change.

## Replay

Run python joint_exclusion.py with SymPy and assertions enabled beside intersection_branches.py and its dependencies. The [frozen output](JOINT_EXCLUSION_REPLAY.txt) reports the shared contrast identity, exact inequalities, state validity, all labeled gaps, ranks and four relative sign checks. Numerical values printed for readability are not used to decide compatibility.
