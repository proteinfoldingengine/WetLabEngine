# A sharp trace-distance bound from one source condition

Use [the setting of the four-state test](README.md). The input and retained system are qubits. The complement can have any finite dimension. Write b=b(S)>0. A density matrix q satisfies Tr(q Φρ)≤c for every ρ in S, with 0≤c<b≤1/2. The upper bound on b follows by testing I/2.

## 1. Compress the source test

Take a unit eigenvector e for the larger eigenvalue of q. Write q=(1−r)I/2+r[e], where [e]=|e⟩⟨e| and 0<r≤1 because c<1/2. Then Tr([e]Φρ)≤1/2+(c−1/2)/r≤c for each tested input. Define

    K₀=(⟨e|⊗I)V,    K₁=(⟨e⊥|⊗I)V,   F=K₀†K₀,   K₁†K₁=I−F.

F is positive and Tr(Fρ)≤c on S. If t=Tr F>0, F/t is a valid density matrix, so b≤c/t. Including t=0 gives t≤c/b<1. In particular the reduced source channel is nonunital, since Tr([e]Φ(I/2))=t/2. The condition was imposed on A only.

## 2. Bound every complementary contrast

For ρ≠σ, diagonalize ρ−σ=D(ρ,σ) Z where Z=diag(1,−1) in its eigenbasis. Write F in that basis with off-diagonal entry z. Let Lⱼ=‖Kⱼ Z Kⱼ†‖₁. For a pair of columns u,v of K, the Hermitian matrix uu†−vv† has at most two nonzero eigenvalues. Their product, with a zero appended if needed, is −det(K†K), and their sum is ‖u‖²−‖v‖². This gives

    L₀²=t²−4|z|²,    L₁²=(2−t)²−4|z|².
    L₁²−L₀²=4(1−t),   L₁+L₀≤2.

Thus L₁−L₀≥2(1−t). Since Ψ(Z)=K₀ Z K₀†+K₁ Z K₁†, reverse triangle implies

    D(Ψρ,Ψσ) ≥ (1−t) D(ρ,σ) ≥ (1−c/b) D(ρ,σ).

Identical inputs satisfy the inequality trivially. This is a bound on the unconditioned complement, with no access to the outcome on A. Taking c=b(ΦS) proves the claim when c<b. Otherwise the universal lower bound used here is zero.

## 3. Sharpness for any finite input family

A minimizing reference q₀ exists by compactness. Put F=(c/b)q₀, with eigenvalues f₀,f₁ in some basis. On that input basis take the two orthonormal output vectors

    √f₀ |00⟩ + √(1−f₀) |11⟩,
    √f₁ |01⟩ + √(1−f₁) |10⟩.

They extend to a unitary with a pure blank. The test [0] has worst overlap c. On the two basis inputs the complementary trace distance is 1−f₀−f₁=1−c/b. The bound in §2 excludes any strictly smaller achieved source optimum. Thus b(ΦS)=c. The pair witnessing sharpness need not lie in S. For c≥b use idle to attain a zero ratio among maps satisfying the threshold.

For the tetrahedron take F=cI. Given an edge i,j, the Hermitian unitary W=√3(Pᵢ+Pⱼ−I) reverses Pᵢ−Pⱼ by conjugation. Using √c I and √(1−c) W as the two rows of V gives the required test and equality on this edge. The [verifier](verify.py) tests all six edges at three thresholds. A single map guarantees the bound on all pairs, while the equality maps may differ.

## 4. Removing the numerical level

For a qubit family with Bloch vector hull C, let d be its Euclidean distance from the origin. Then b=(1−d)/2. For any reference Bloch vector of length at most one, the overlap at the nearest hull point is at least (1−d)/2. The maximum over the family dominates that convex average. For d>0 the unit vector opposite the nearest point attains the bound by the supporting plane inequality for a nearest point. When d=0 the maximally mixed reference suffices.

Consequently an initial family whose hull contains I/2 and a retained family whose hull excludes it give D(Ψρ,Ψσ)≥d_out D(ρ,σ)>0 on all distinct pairs. The distance may approach zero. For the tetrahedron any three already omit the center. This tests the joint requirement without a numerical threshold. It still prescribes a property of the retained family.
