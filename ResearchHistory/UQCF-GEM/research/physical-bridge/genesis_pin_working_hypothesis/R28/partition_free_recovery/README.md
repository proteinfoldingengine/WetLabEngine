# Which qubits are indispensable if the parts are unknown?

Working R28 §5.10.14.8 · [195] · F16/Q02-R28-PARTITION-FREE-RECOVERY · 29 December 2026

**Answer for this family.** The same state, ordered global operators and two fixed records allow the smallest group that reveals both answers to have any size from four through eight, even if every reduction through four sites must agree in corresponding coordinates. The four-site conclusion in [§5.10.14.7](https://github.com/proteinfoldingengine/WetLabEngine/blob/8c399a616b4a648732a1235906eab97c2a0f038c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/without_blank/README.md) depends on the elementary sites.

## What is kept fixed?

Work in finite complex quantum mechanics. To make identification easier, grant two qubit records R,T with fixed algebras and fixed Z axes. Their common exterior has dimension 256. On it let P be the ordered triple

    P = (X1234, Z1234, Z5678).

Here X1256, for example, means Pauli X on sites 1,2,5,6 and identity elsewhere. The notation initially uses a reference factorization to specify the example. The input consists of operators, with their support labels erased. Set

    g(P) = (P1 Z_R, P2 Z_T, P3),
    τ = (I+g1)(I+g2)(I+g3)/1024.

These three generators are commuting Hermitian involutions. Their seven nonidentity products have trace zero. Thus τ is the normalized projector onto a 128-dimensional space. The two record bits are uniform and classical in the displayed axes. A site description is a family of eight commuting copies of M2 generating the full exterior algebra. A group recovers both answers exactly if their four conditional states on the group have disjoint supports. All comparisons below are changes of tensor coordinates of this very same state. No physical operation is postulated.

## Two inequivalent answers with exactly the same operators

Compare P with Q = (X1256, X3478, Z5678). For either exterior triple every sign choice in the simultaneous spectrum occurs with multiplicity 32. Indeed the joint sign projector is the product of the three signed factors (I ± Pi)/2 or (I ± Qi)/2. Only its identity term has nonzero trace. Match bases of corresponding sign spaces to obtain one exterior unitary U satisfying U Qi U† = Pi for all three i. Extend it by identity on R,T. The alternative factors are U M2(j) U†. In these coordinates the fixed operators read Q. This preserves more than global eigenvalues.

An explicit change of basis, read right to left, is

    U = (CX1→3 CX2→4)(H3 H4)(CX1→5 CX1→6 CX3→7 CX3→8).

The right block reduces the first two X strings to X12 and X34. Control Z factors for Z5678 cancel in pairs. The middle block sends X34 to Z34, and the left block gives P. The exact test verifies the signs on every basis vector.

A reduction on J is the sum of all stabilizer words supported in J divided by 2^|J|. If the subgroup has binary dimension d(J), its entropy is |J|−d(J) bits, by the projector calculation above. For an exterior set S, the dimension of the image of the supported subgroup on SRT under projection onto its two record labels is d(SRT)−d(S). This equals I(RT:S). Each independent record label gives a readable parity of the two answers. Indeed the exterior Pauli representatives commute and the conditional projector on S depends only on those signs. Distinct readable signs give orthogonal conditional supports and assignments with identical signs give equal conditional states. With r independent signs the optimal joint success probability is 2^(r−2).

In P and Q every product has support equal to the union of its factors' supports. Writing [C⊆S] for an indicator, the two information functions in bits are

    P    2 [1234⊆S]
    Q    [1256⊆S] + [3478⊆S].

For P, removing any one of 1234 leaves zero bits even when all other exterior sites are present. For Q, losing any exterior site destroys perfect joint recovery. Four sites can reveal one bit at best. In both descriptions the only nonidentity word of weight at most four is Z5678. Thus all 386 reductions on at most four sites, counting the empty set, agree under the coordinate correspondence. The minimal nonuniform supports have pairwise intersection sizes {4,0,0} versus {0,2,2}. Neither local changes of basis, permutation, nor a symmetry of the supplied data carrying the factors together can change the joint recovery minimum. The two patterns are inequivalent even up to these freedoms.

## Sharp range when reductions through four are matched

Keep X1234 and Z5678 as first and third exterior strings. The following five choices for the second string give every possible minimum in this comparison class.

| Second string | B sites in the string / after multiplying by Z5678 | Minimum joint recovery size |
| --- | --- | --- |
| Z1234 | 0 / 4 | 4 |
| Z1 Z2 X3 Z5 | 1 / 3 | 5 |
| Z1 Z2 X5 X6 | 2 / 4 | 6 |
| X1 X5 X6 Z7 | 3 / 3 | 7 |
| X5678 | 4 / 4 | 8 |

In every row the exterior strings commute, have independent binary Pauli labels, and hence admit the same simultaneous identification as above. Direct multiplication gives weight at least five for every nonidentity full word except Z5678. For two independent signs one must have representatives for both the R-only and T-only labels, since the image is then the full two-bit space. For R alone one needs 1234, even after multiplying by the third generator. For T alone one needs at least the smaller B count in the table. Taking 1234 and the B sites of the second string attains the bound. This argument allows cancellations in products.

In **any** compatible description matching the reductions through four, at most three exterior sites together with R have maximally mixed joint state. They cannot identify R. The whole exterior always recovers both by the original commuting observables. These facts bound the minimum between four and eight without presuming Pauli sites for arbitrary competitors. The lower bound uses the marginal condition. If it is dropped, even (Z1,Z2,Z3) gives equivalent global operators with two sites sufficient.

## Why no particular four-qubit algebra is intrinsic

Even if one only asks for a concrete exterior factor, a relabelling-independent answer must be preserved as a set by every symmetry that fixes the input. Take a simultaneous exterior eigenbasis. All diagonal phases in that basis are symmetries. If an invariant unital factor F isomorphic to M16 contained a matrix M with off-diagonal entry Mij ≠ 0, average D M D† multiplied by the scalar conjugate(di) dj over independent diagonal cube roots of unity. Orthogonality of these characters isolates Mij |i⟩⟨j| in F. This has rank one, whereas every nonzero rank in M16 acting unitally on dimension 256 is a multiple of 16. Thus F would be diagonal, contradicting noncommutativity. Selecting an unordered set of four sites would select its generated factor as well. This symmetry argument addresses literal selection. The inequivalent patterns above also address uniqueness up to symmetry.

## What additional information suffices?

This is a conditional diagnostic using **labelled** sites. Keep H(full)=7 and H(RT)=2 and the same classical records. Put A=1234 and B=5678. In the reference description H(A)=H(AR)=H(AT)=4, H(B)=3, and H((A minus i)RT)=5 for every i in A. Strong subadditivity gives H(ART) ≤ H(AR)+H(AT)−H(A)=4. Subadditivity with B gives the reverse inequality. Equality implies a product across ART and B. Thus I(RT:A)=2, which for the classical pair means perfect joint recovery. Each (A minus i)RT is maximally mixed. Even with B added there is zero information after that loss. These entropies suffice. Order five is sharp for the hierarchy of labelled marginal data by the four-site counterexample. This does not count the fewest scalar constraints or infer an underlying partition.

For a stability check, keep the two global and record entropies exact and allow errors up to ε bits in each of those eight local entropies. Then H(ART) ≤ 4+3ε, I(ART:B) ≤ 4ε and I(RT:A) ≥ 2−4ε. For V=A minus i, I(RT:V) ≤ ε and I(RT:B | V) ≤ I(ART:B) by the chain rule. Hence I(RT:VB) ≤ 5ε. The bounds separate for ε < 2/9. This is an information gap. Exact recovery is claimed only for the exact data.

## Audit and limits

[Scope](SCOPE.md) · [Supplement](SUPPLEMENT.md) · [Exact checks](verify.py) · [Output](REPLAY.txt) · [Failed control and correction](CONTROL_FAILURE.txt)

Run `python3 -I verify.py` with Python 3.10 or newer and assertions on. Python 3.12.16 produced the same output twice. The check reconstructs all 1,024 reductions in each of six descriptions, independently computes entropies by binary elimination on omitted sites, checks all 256 exterior groups per description, and tests the explicit basis correspondence for P and Q. The certificate hash covers the ordered rows regenerated in memory. The symmetry and entropy arguments are analytic. The five-row extension and symmetry and stability observations followed the first scope. This is an analytical companion, with no numbered stage or empirical claim.

The example rules out a universal inference from these data. It leaves open whether other already specified, noncommuting relationships can distinguish a factor without inserting support labels. It supplies no time, transformation, measurement event, prior access or physical initiation. The same stationary state works throughout.
