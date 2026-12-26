# How far can a mixed auxiliary weaken the consequence?

F16/Q02-R28-COLLECTIVE-IDLE · supplement for working §4.19.2. The [17/40 control](CONTROLS.md) leaves the original 1/3 question unresolved. This follow-up identifies the sharp boundary for a centered input family, including the tetrahedron. It was developed after the first packet.

## Scope

Keep the [common retained test](README.md) with 0 ≤ c < b = b(S), but replace the pure blank by a fixed, possibly mixed auxiliary on B. A common unitary acts on the qubit and that auxiliary. All of B is available. No additional system purifying its initial state is required. Appending a fixed state, applying the unitary and allowing recovery by the inverse and partial trace preserve the global information. The proof works more generally for a quantum channel from a qubit to AB carrying orthogonal pure inputs to states with orthogonal supports.

Write Φ and Ψ for the two marginal channels. For **every** pair of qubit inputs the guarantee is

    D(Ψρ,Ψσ) ≥ max(0, 1 − (1+√2)c/(2b)) D(ρ,σ).

For b = 1/2 this is sharp for any selected pair, allowing the unitary and blank to vary. At c = 1/3 the minimum ratio is (2−√2)/3, about 19.53%. At c = √2−1 and above, a pair can disappear from B while idle still fails below 1/2. Losing one pair does not mean that B is constant. No sharpness is claimed for b < 1/2 here.

## Proof

Use the larger eigenvector of the witness on A as in the [isometric proof](PROOF.md). The pullback F of its rank-one projector is now given by the adjoint of Φ. The same normalization gives Tr F ≤ c/b. Write x = Tr F/2. For distinct ρ,σ the contrast is D(ρ,σ) times the difference of two orthogonal rank-one states. Work with these eigenstates, denoted + and −.

In the retained test basis factor their two joint outputs into columns, with the first row block corresponding to the rank-one test. Orthogonal supports imply

    τ₊ = [A₀; A₁][A₀; A₁]†,   τ₋ = [B₀; B₁][B₀; B₁]†,
    A₀†B₀ = −A₁†B₁.

Set Rⱼ = AⱼAⱼ† and Sⱼ = BⱼBⱼ†. The two receiver states are R₀+R₁ and S₀+S₁. The mean traces of the two blocks are x and 1−x because the average input is I/2. By rectangular polar decomposition the two blocks have the same root fidelity f = ‖Aⱼ†Bⱼ‖₁ = ‖√Rⱼ √Sⱼ‖₁. Multiplication by the polar partial isometries on the occupied supports preserves the nonzero singular values.

For any two positive matrices with mean trace m and root fidelity f,

    m − f ≤ ‖R−S‖₁/2 ≤ √(m²−f²).

For the upper estimate vectorize square roots with a relative unitary chosen by singular value decomposition so their inner product is f. The difference of the two rank-one outer products has half trace norm √(m²−f²), by its trace and two-dimensional determinant. Partial trace cannot increase this norm. For the lower estimate take R invertible and T = R^(−1/2)(√R S √R)^(1/2)R^(−1/2). In an eigenbasis of T the diagonal entries obey sᵢ = tᵢ²rᵢ since S = TRT. Hence ∑√(rᵢsᵢ) = Tr(RT) = f. The trace norm dominates the absolute diagonal sum, and |rᵢ−sᵢ| ≥ rᵢ+sᵢ−2√(rᵢsᵢ). Add εI to R and pass to the limit for singular matrices.

Apply the lower estimate to block 1 and the upper to block 0. Reverse triangle gives a receiver distance at least

    1 − x − f − √(x²−f²) ≥ 1 − (1+√2)x.

The last step is Cauchy–Schwarz. Insert x ≤ c/(2b), use nonnegativity, and restore the original contrast factor. No outcome on A is used.

## Exact boundary and attainment

Set u = √2−1, v = √(1−u²). Start with qutrit probabilities (1,u,0)/(1+u). As in the earlier control, for i equal to 0 or 1 set s = (−1)ⁱ and use the orthonormal images

    |i,0⟩ ↦ (|00⟩ + s(v|11⟩+u|02⟩))/√2,
    |i,1⟩ ↦ (|10⟩ − s|12⟩)/√2.

Complete the unitary and include the independent unbiased flag controlling input Z in B. Both bits give the same qutrit diagonal (1/2,(1−u)/2,u/2), with opposite off-diagonal contributions canceling within each flag. Their flag distributions agree. The retained test probability is (1+u²)/(2(1+u)) = u. The flag average removes all off-diagonal input dependence on A, making its output diag(u,1−u) for every preparation.

For 0 ≤ c ≤ u take a direct sum on B. Give this six-dimensional sector weight c/u. Give a two-dimensional sector with a pure blank weight 1−c/u, swap the input into it and leave A in |1⟩. A single block unitary realizes both actions. The retained state is diag(c,1−c) and B has distance 1−c/u on the two basis states. For c ≥ u use the first sector alone to pass the ceiling with zero distance. A common input rotation sends the eigenstates of any selected contrast to the basis states, leaving the retained test unchanged. This proves separate attainment for every edge when b = 1/2.

The [verifier](mixed.py) constructs the full 16-dimensional unitary and evaluates the channel on a spanning set at three ceilings. [Transcript](MIXED.txt). Run python3 -B mixed.py with assertions enabled and SymPy.

## What is still supplied

The single source requirement, retained qubit, access to all of B and actual application are still assumptions. The theorem does not require a pure blank. Merely excluding the center is insufficient to ensure survival of every pair under this broader assumption, as the boundary example shows. If the purification is available too, the isometric bound applies to that larger system.
