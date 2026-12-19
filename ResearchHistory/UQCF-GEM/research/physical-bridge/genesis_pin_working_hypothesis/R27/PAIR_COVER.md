# Shared strength forces pairing at the six reference distances

F16 · proposed Q01-R27-PAIR-COVER · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Computer-assisted mathematics. Author replay only, independent scientific review pending.

**Yes for the R27 data.** With the common [writer family](WRITER_STRENGTH.md) at any compatible unknown strength, the six reference distances alone require the four dependence shares to occur in pairs. The collective spectrum is unnecessary for pairing. Restoring the reference spectrum leaves exactly two unordered profiles.

| Shares per member, rounded | Multiplicity |
|---|---|
| 0.250000000000 | four |
| 0.249577258866 and 0.250422741134 | two each |

The prior [fixed-population proof](PAIRING.md) set k = 1. Here no k, phase, pairing of participants, exchange operation, measurement or evolution is prescribed. The supplied squared overlaps themselves repeat on opposite edges. A common population law and the three-sector representation remain inputs. The result does not derive those repetitions or prove discreteness for arbitrary datasets.

## Premises and rank

In scaled coordinates take four columns (√a,√b exp(ix),√c exp(iy)) with a=72−8k, b=3k, c=5k and 0≤k≤6. In edge order 01,02,03,12,13,23 the deficits 5184−|Gᵢⱼ|² are 1340,414,1694,1694,414,1340. Row phases set the initial angle pair to zero. Call the others P,Q,R. For k≤3/4 all overlaps have modulus at least 72−16k≥60, so a deficit of 1694 is impossible.

Rank is three. Otherwise a nonzero linear relation on rows gives a fixed complex equation in two unit phases. With three nonzero coefficients the circle intersection gives at most two distinct rays. With two, one phase is constant or the phases are proportional. Deficits are then a common multiple of squared chord distances on a circle. Four planar points cannot realize these data. In fact their three opposite-pair contrasts (sum of two points minus sum of the other two) would be mutually orthogonal by opposite-edge equality. Each has squared length proportional to twice the sum of the other two deficit levels minus twice its own level, strictly positive since 414+1340>1694. Thus dependence is unique up to scale.

## Why a phase relation implies pairing

Form the three angle pairs U=(Q+R−P)/2, V=(P+R−Q)/2, W=(P+Q−R)/2. For t=(x,y) put

    S(t) = (sin x, sin y, sin(x−y)),    N(t) = (−cos y, cos x, 1),
    D(t) = diag(ab,ac,bc) S(t).

If S(U)=0 then P=Q+R modulo 2π. Componentwise conjugation followed by the diagonal phases (1,exp(iP₁),exp(iP₂)) exchanges 0 with 1 and 2 with 3. Acting on the unique dependence conjugates and permutes its coefficients. Their squared normalized magnitudes must agree within those pairs. The same argument applies to V or W with labels permuted. This is an inferred mathematical correspondence, with no physical application assumed.

## Excluding all three sine vectors nonzero

The deficit at t equals 4 times the weighted sum of the squared entries of S(t/2), with weights ab,ac,bc. For example P=V+W and R−Q=V−W. Subtracting those deficits gives 4 S(V)·D(W). Thus opposite-edge matches force pairwise weighted orthogonality. Also N(t)·S(t)=0 by the sine subtraction identity.

If all three sine vectors are nonzero, for cyclic indices i,j,l in U,V,W each expression below must vanish, with M=diag(ab,ac,bc).

    Sᵢ · Dⱼ
    Nᵢ · (Dⱼ × Dₗ)
    [M (Nᵢ × Dₗ)] · (Nⱼ × Dₗ)

Indeed Sᵢ is perpendicular to Nᵢ,Dⱼ,Dₗ. Also Nᵢ × Dₗ is a multiple of Sᵢ, including the possibility of zero. The same holds for j. The last identity follows by weighted orthogonality. These tests avoid dividing by a possibly tiny sine.

The [interval verifier](pair_cover.cpp) closes every box by a failed distance condition or a nonzero enclosure of one of these necessary zero expressions. Consequently at least one sine vector vanishes. This proves pairing without assuming which partition succeeds.

## Coverage and replay

For each ray from 0 use t=tan(x/4) in [−1,1]. The code stores half-phase factors X=exp(ix/2), Y=exp(iy/2). The real and imaginary parts of X are (1−t²)/(1+t²), 2t/(1+t²). Their extrema are at endpoints or t=0. Set Z=a+b exp(ix), h=4ab sin²(x/2), f=(a+b)²−h, v=h/(a+b+√f). For deficit d we need

    d = v(144−v) + 4c√f sin²((y−arg Z)/2).

Also h≤d since v(144−v)≥h. Both signs of the relative half-angle are covered. The principal half-angle of Z has sine Im Z / √(2|Z|(|Z|+Re Z)). Inconclusive denominators use the full coordinate box for Y. Sign reversal of a half-phase changes both associated sine components consistently and cannot remove a zero. The other three edge deficits are checked from relative half-phases.

The four real intervals for k and three chart parameters are bisected together. All eight sign charts run. Basic operations and square roots are expanded to adjacent binary64 numbers. Subdivision endpoints are exact dyadics. Use IEEE binary64 with gradual underflow, correctly rounded operations and square root, no fast math or fused operations. A surviving box at the depth limit aborts. Author replay with GCC 14.2.0:

    g++ -std=c++20 -O3 -ffp-contract=off pair_cover.cpp -o pair_cover
    ./pair_cover
    g++ -std=c++20 -O3 -ffp-contract=off -DWIDER pair_cover.cpp -o pair_wider
    ./pair_wider

[Output](PAIR_COVER_REPLAY.txt). Reference run 2,269,672 boxes. Wider run 2,459,528 boxes. Both reach depth 7 with zero unresolved boxes. The wider run uses nextafter instead of bit stepping and includes each of the three levels varying by ±1, still matched on opposite edges, and b=(3+ε)k, c=(5−ε)k with |ε|≤1/128. The same rank and strength bounds hold. This variant shares the proof logic. It verifies pairing only, not the numerical profile list for changed data.

## Closing the spectrum question

At the exact reference spectrum the [cycle calculation](EQUAL_PARTICIPATION.md) expresses the four triple phases as a−b+c, a+b+c, a+b−c, a−b−c (letters here denote cycle angles). Equal shares within a partition mean corresponding complementary triple cosines agree. Pairing on 01|23 requires b=0 or a=c=0. The other partitions similarly require a=0 or c=0, respectively, or only that single angle nonzero. The spectrum equations force equality if a=0 or c=0, and exclude solutions with only a or only c nonzero. Hence any unequal solution pairs on 01|23. The [unique unequal profile proof and two existence witnesses](SHARED_ISO.md) now exhaust the unequal case. The reference realizes the equal case. This classifies shares, not all strengths or configurations.

## Removal controls

In the unrestricted coefficient-ray family, all six distances and the spectrum permit [four distinct shares](EQUAL_PARTICIPATION.md). Even at fixed common k, arbitrary small independent changes in the six distances can break pairing. Each difference of two complementary triple determinants is a real trigonometric polynomial of the phases and is not identically zero. To see this, duplicate one of the compared columns at a third index, keeping the three remaining distinct columns independent. Exactly one of the two minors vanishes. The finite union of the six zero sets has empty interior. Thus arbitrarily nearby phases can give four distinct shares. This control releases the edge equalities and does not retain the spectrum.

[Source checkpoint](https://github.com/proteinfoldingengine/WetLabEngine/commit/5b2a4941e58325dbeb5beb46f9e59b80ddbd4b54). Next isolate which repeated edge relations are necessary by releasing just one match while retaining the spectrum. No physical maintenance or initiation follows here.
