# One collective scalar excludes every sibling swap in the specified rank-three fiber
**F16/Q02-R28-SIBLING-CUBIC-SYMMETRY · conditional exact theorem · unreviewed.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/74a2e8967cd62a009ed284eefd2bfc6d2f8a6026/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/sibling_cubic_symmetry/SCOPE.md). Parent 86b8dc5d626ff028180d32c4cf988d6a4b1bec6b; [351] proof e8512294be511d5d00de68b7b4fff9608d131812, review 8125297030; [350] c66c64a9bf332a4b2694cf2f451123309c32b41d. Scope disclosed the derived-looking exploratory algebra and initial trace expansion before executable verification. 

## Statement
Supply normalized finite complex pure rays with the complete squared-overlap W table: ha=4/5, hy=1/2, ay=2/5, bz=1/9, other six edges 1/3, unit diagonals; occupied rank 3. Its weighted automorphism fixes h,a,y and swaps b,z. Let G be any Gram representative. Tr(G³) is invariant under diagonal rephasing, relabeling, and conjugation. All realizations admitting a *unitary or antiunitary* sibling swap have cubic trace in the exact four-point set

    {176/5,184/5,8072/225−(3/5)√(8/15),8072/225+(3/5)√(8/15)}.

Every value is attained. No unitary swap is possible in this rank-three fiber; all four values arise from antiunitary swaps. Hence 184/5 is the sharp maximum. The original [350] rank-three example has Tr(G³)=194/5, exactly 2 above the maximum, so W, rank 3 and this **additional invariant** jointly exclude every symmetric completion of this type, not just the two original examples. The scalar is a collective rather than pair-magnitude datum. Since Tr(G)=5 and Tr(G²)=Σ W_ij are fixed, at rank three the cubic fixes the remaining elementary symmetric coefficient (Newton identities), hence all three nonzero Gram eigenvalues. This is a mathematical Gram spectrum; an actual physical ensemble and its preservation are NOT derived. 

## 1. No unitary swap at occupied rank three
Choose independently rephased representatives with each overlap with h positive real, possible since all root edges nonzero. A lift fixing the ray h can be multiplied by a common phase to fix h itself. Whether unitary or antiunitary, overlap with h then fixes every remaining representative phase upon transport; thus it fixes a,y exactly and sends b to z exactly.
If a unitary fixes a spanning h,a,y triple, it is identity on the occupied space, impossible since W_bz=1/9. Otherwise h,a are independent and h,a,y span rank two; choose coordinates h=e0, a=(2,1,0)/√5, y=(1,d,0)/√2, |d|=1. The ay weight gives |2+d|²=4, Re d=−1/4, Im d=±√15/4. The unitary fixes the anchor plane; the perpendicular occupied line gets a phase. Swapping b,z exactly twice forces that phase −1, since b,z distinct and the perpendicular component nonzero. Their common plane projection has squared norm n, so their overlap is 2n−1 and |2n−1|=1/3 gives n=1/3 or 2/3. At n=1/3, all projection is along h and W_ab=4/15≠1/3. At n=2/3, write b=(1,u,w)/√3 with |u|=1. |2+u|²=5 forces u=±i. Then |1+conj(d)u|²=2 would force Im d=0, contradiction. This exhausts anchor ranks since h,a independent. 

## 2. Antiunitary swaps: exact reduction and attainability
In root-positive gauge a swapping antiunitary fixes h,a,y exactly, making their pair overlaps real. [351] anchor determinant −7/10±4/5 forces positive sign and rank 3. In real coordinates h=(1,0,0), a=(2,1,0)/√5, y=(1,0,1)/√2, the antiunitary is common conjugation (fixes three independent real vectors). Necessarily b=(1,u,v)/√3, z=conj(b), |u|²+|v|²=2. Write t=|u|²−1, u=−t/4+i a0, v=t/2+i b0. This follows from |2+u|²=5, |1+v|²=2. Thus a0²=1+t−t²/16, b0²=1−t−t²/4. The mutual condition is 

    |1+u²+v²|²=1,
    (−1+5t²/8)² + t²(−a0/2+b0)² = 1.

For t=0, a0,b0∈{−1,+1}, all four sign choices valid. For t≠0, expansion gives a0 b0=−3t/4+t²/8. Squared consistency is exactly
    (1+t−t²/16)(1−t−t²/4)−(−3t/4+t²/8)²=1−15t²/8=0.
Hence t=±√(8/15). Both a0²,b0² positive at each root; choose a0=±√(1+t−t²/16), b0=(−3t/4+t²/8)/a0. The unsquared equation and all W hold, giving two choices each. All eight gauge-fixed witnesses have rank three, modulo possible equivalences; no count of gauge-independent classes asserted. 

## 3. Exact cubic trace
Let V collect the five normalized columns and S=VV†, so Tr(G³)=Tr(S³). For nonzero t, using the unsquared relation, the real frame operator is
    S = [[89/30, 2/5−t/6, 1/2+t/3],
         [2/5−t/6, 13/15+2t/3, −t/2],
         [1/2+t/3, −t/2, 7/6−2t/3]].
Direct expansion Tr(S³)=1498/45 + 3t/5 + 97t²/20. With t²=8/15 this equals 8072/225+3t/5. For t=0, the same diagonal and first-row off-diagonal entries apply, but S_12=(2/3)a0 b0; the two cubic values are 184/5 for equal signs and 176/5 for opposite signs. Both nonzero-t values lie strictly between 176/5 and 184/5 (exact comparisons; sqrt(8/15)<1 and rational arithmetic); sharp maximum is 184/5. Original [350] has b=(1,i,i)/√3, z=(1,−i,i)/√3, Tr(G³)=194/5, confirms the distinct-sibling witness. No symmetric rank-three completion with original spectrum can exist. 

## 4. Controls, premise ledger, limitations
The verifier checks all 8 exact mirror witnesses, unsquared mutual equation via W, nonzero anchor determinant, conjugation swap, gauge and permutation invariance, two dependent-anchor plane d values and both ±i conditions, original asymmetric witness, cubic gap, and a rank-removal control: all-positive real rank-five Gram +√W admits exact swap, and its cubic exceeds 184/5. The latter falsifies extending the rank-three *upper bound* without rank, not a target-matching counterexample for 194/5 at higher rank. Releasing the cubic datum restores a rank-three mirror, W and rank unchanged. Identity leaves every ray, W, Gram and cubic unchanged; forced distinction is not a forced occurrence. No supplied external observer, change, readout, receiver, time, dynamical law or Hamiltonian. Static finite QM, exact W and rank 3 supplied; the additional scalar constraint may be used only as an independently justified premise, not assumed from global information preservation generally. Thus the intrinsic distinction is conditional on an extra invariant; a covariant comparison can separate siblings but no physically executed selection is established. Strongest next test: derive the additional invariant or an equivalent restriction from an accepted actual quantum relation independently, or find a symmetric exact same-W target-matching higher-rank completion to test rank necessity.

Execution: prospective scope 74a2e8967cd62a009ed284eefd2bfc6d2f8a6026; verifier freeze b077b35c891ccdc0f640ed170790bf735ba371b8; first exact representation equality failed after W check (not a scientific rejection), preserved FIRST_RUN.txt; fix 39d39f082c1cbc9e855e5df30b20f4193e0e5d31 uses exact simplified Gram residual with unchanged cases. Two author runs on inspected corrected verifier byte-identical. Independent review pending, no empirical or numbered closure.

Corrected verifier SHA256 3e6d2f3263c389c4519b3fa64a569758b44194f0bc1cb2dc0e8cbd147df55ad4; replay 338 bytes, SHA256 c2621664d34ea9166dc672fc0cba8e756cc748bcdef98afaca946da788339357.
