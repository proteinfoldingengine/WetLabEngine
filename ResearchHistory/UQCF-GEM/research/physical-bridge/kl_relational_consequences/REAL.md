# A relational bit that survives every archived real correction

This calculation first restricts the law to the exact [archived real family](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L35-L78). It then changes one assumption at a time. All observations use a single application. Access to coherent preparations and measurements is supplied.

## The surviving distinction

Use ket notation. Let c = 3 denote a duplicate, and put

    s = (c1 + c2 + 1c + 2c)/2,       d = cc,
    A = (11 + 22)/√2,                B = (12 + 21)/√2,
    q = (x + y)/√2.

In the archived lift write m = v and n = −u. Direct substitution gives

    Vs = (m A + n B) q,      Vd = (−n A + m B) q.

Because m,n are real with m²+n² = 1, the two orthogonal superpositions are mapped as follows.

    (s ± i d)/√2  →  (m ∓ i n) (A ± i B) q /√2.

Only an overall phase depends on the coefficients. Both outputs have identical single-leaf states I/2, identical tag q and probability 1/4 on each terminal. Nevertheless the orthogonal chart states can be distinguished perfectly by a **single fixed measurement across the entire real family**.

Let X,Y,Z be the Pauli matrices in the singleton basis. The observables P = Y ⊗ Z and Q = Z ⊗ Y each send A to iB and B to −iA. The two chart outputs have eigenvalues +1 and −1 under either observable. Measuring Y on one leaf and Z on the other and comparing the signs suffices. Swapping leaves exchanges the two tests, and flipping both holder names changes neither product. A physical source of the phase standard and a means of comparing outcomes would still be needed.

## Why it survives

The real family has a stronger restriction than its two discrete symmetries. Start with m = 1,n = 0. On the x tag rotate the chart by mI − inP. On the y tag rotate by mI − inQ. Leave the blank sector alone. Substituting the columns of the [three-tag map](INVARIANTS.md) gives precisely the archived lift. P and Q commute, square to I and multiply to F = X ⊗ X, the simultaneous holder exchange. Thus both rotations preserve all four joint eigenspace probabilities. This decomposition is an identity of maps and presumes no sequence of physical operations.

With J embedding the four terminals into the nine inputs, the pullbacks of P and Q are especially simple. Substitution at m = 1,n = 0 suffices for all real angles.

    V†(P ⊗ I)V = J P J† + K,      V†(Q ⊗ I)V = J Q J† + K,
    K = i (|d⟩⟨s| − |s⟩⟨d|).

The commutation argument is for the joint output measurements. Compression to the nine input dimensions need not preserve products of operators.

## Exact classification of fixed readers within the real family

The real vector space of fixed terminal Hermitian observables for the six archived coefficient pairs, and for the full circle of real pairs, is **span{I,F,P,Q}**. For the two balanced archived choices alone it is **span{I,F,P,Q,D}**, with D the difference between the projectors onto (11−22)/√2 and (12−21)/√2. The two balanced choices give the same D pullback, J D J†.

Here is a proof of necessity. Use terminal order 11,12,21,22. If O has a fixed pullback, comparing m = n and m = −n on each single-duplicate source forces all four one-leaf-flip entries of O to have zero real part. Write the upper-triangle entries at positions (1,2), (1,3), (2,4), (3,4) as ia, ib, ig, ih with real a,b,g,h. Comparing the c1,c2 input matrix element between those choices forces a+h = 0. Comparing 1c,2c forces b+g = 0. Therefore the one-flip part is a linear combination of P and Q, which can be subtracted.

Write the remaining diagonal as r₁,r₂,r₃,r₄ and the two upper corners as z = O(11,22), w = O(12,21). Comparing each single-duplicate source against cc, the only varying term is proportional to mn. Its coefficients give

    r₁+z = r₂+w = r₃+conj(w) = r₄+conj(z).

Consequently z,w are real and this part lies in span{I,F,D}. Conversely D vanishes on the nonterminal input block after compression at balance. The cc image is holder-even. Each single-duplicate chart with a fixed nonblank tag has equal same and split weights in its holder-odd projection, as does its flipped partner, so their diagonal and mutual D entries vanish. Other cross terms have orthogonal tags. This proves the balanced classification. Comparing the two archived axes (m,n) = (1,0),(0,−1) additionally forces all rᵢ equal by the four single-duplicate diagonals. Only I and F remain after the subtraction, proving the full classification.

## Two controls with the same ordinary probabilities as the balanced maps

**Complex resolution amplitudes.** In the [legal three-tag family](INVARIANTS.md) take m = 1/√2 and n = i/√2. The inputs (s ± i d)/√2 now give iB and A respectively, with the same tag. Both P and Q have zero expectation on both states. The ordinary probability of cover 1 is now zero versus one. The distinction remains available to the chart as a whole.

In fact the whole two-dimensional code is recoverable from the chart in every complex three-tag implementation with the two stock symmetries and fixed terminal blanks. Both s,d are invariant under both exchanges. Their images are holder-even, hence supported on A,B which are both leaf-even. By orthogonality to the four terminal blanks they can only use the one even nonblank tag q. Thus their two orthonormal images span the chart code times q. Its orientation is free. Arbitrary complex unit vectors (m,n) for the first column and an arbitrary phase multiplying the conjugate orthogonal second column in the three-tag construction realize all two-by-two unitaries. The phase can be read with a suitably matched observable, but no one fixed observable on this code distinguishes that pair for all orientations.

**Four independent flags.** In the [independent correction](https://github.com/proteinfoldingengine/WetLabEngine/blob/454e029478437924b4d94fa3b51a681722e5d3a9/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_reciprocal_influence/LEAVES.md), use h = (1+2)/√2 and give each single-duplicate record an irrelevant minus sign. Then Vs = −hh q and Vd = hh w where w is the extra double-removal tag. The chart is identical for both phase inputs. The tag states (−q ± i w)/√2 are orthogonal. This transfers the entire code to the tag. All 81 ordinary chart probabilities and global distinguishability agree with the balanced comparisons.

[Proof checks](real.py) · [Recorded output](real.txt). The script needs [invariants.py](invariants.py) in the same directory. It verifies the inherited inputs, joint rotations, phase outputs, partial traces, 16-dimensional real-linear rank tests and both controls.
