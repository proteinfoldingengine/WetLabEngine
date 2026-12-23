# How much can every resolved output miss?

**New deduction from the archived receiver.** Two couplings can give exactly the same probabilities and the same conditional states for each of the five labels on every input, yet produce orthogonal states just before that read. The remaining freedom for a general channel is exactly one complex number in the closed unit disk. A particular order of operations exposes it.

## What “the same” requires

Use the original loss pointer and carrier, both three dimensional, in that order. The carrier basis is z, x, u. Let P₀, P₁ and P₂ project perpendicular to z, (z+x)/√2 and (z+x+u)/√3. Write G = I ⊗ P₀ and Q = I − G. The receiver has five legs Bⱼ = I ⊗ Kⱼ. With H = P₂P₁P₀ they are

    K₀ = I − P₀                     K₁ = (I − P₁)P₀
    K₂ = (I − P₂)P₁P₀               K₃ = (I − P₀)H         K₄ = P₀H.

Take the calibrated coupling U as the comparison. A competing channel Φ takes the same two systems to the same two systems. Demand equality of subnormalized joint outputs after resolving label j, for every input ρ,

    Bⱼ Φ(ρ) Bⱼ† = Bⱼ UρU† Bⱼ†.

This includes all label frequencies and all surviving correlations with any untouched reference. A finite list of preparations or equality of effects alone would give a weaker test. No additional output of Φ is available to later readers.

## Two resolved branches suffice

Suppose equality holds for labels 0 and 4. Write Lₐ for Kraus operators of Φ. Each comparison map has a single nonzero Kraus operator BⱼU. Its Choi matrix is the rank-one outer product of that operator written as a vector. The sum of the corresponding positive outer products for BⱼLₐ can equal it only if each vector lies on the same line. Hence

    B₀Lₐ = αₐ B₀U          B₄Lₐ = βₐ B₄U          Σ |αₐ|² = Σ |βₐ|² = 1.

The first leg is Q. The last vanishes on Q and acts on G by the identity on the pointer times the carrier block

    M = [ 1/2   −1/3 ]
        [  0     2/3 ].

Its determinant is 1/3. Inverting that block gives GLₐ = βₐ GU. Adding the two components fixes Lₐ = (αₐQ + βₐG)U. Conversely, these operators preserve trace, and each of the four positive-index legs has BⱼG = Bⱼ and BⱼQ = 0. Thus **all five resolved maps agree**. Any continuation using only those resolved outputs, with the same downstream rules, will agree too.

Put σ = UρU†. The complete family is

    Φ(ρ) = QσQ + GσG + γ QσG + conjugate(γ) GσQ
    γ = Σ αₐ conjugate(βₐ).

Cauchy–Schwarz gives |γ| ≤ 1. Every value occurs with Kraus operators (Q + conjugate(γ)G)U and √(1−|γ|²) GU. The unit circle gives the unitary routes up to global phase. Interior points send a balanced pure superposition of the two sectors to a mixed state. All routes preserve any calibration whose output under U lies wholly in Q, including the original encoded inputs returned to z. Requiring the full coherent action on the failure domain, as in row 1840, removes the freedom because that domain includes the following witness.

## A reached witness and an order control

Keep the original preparation and first contact fixed. In the archived quiet_perp preparation, the first tag 3 has probability **5/688**. Conditional on it, the pointer is in sector 0 and the carrier is z. This can be checked directly. Before the weak update the two surviving modes are |1,n₂⟩ and |2,z⟩ with probabilities 9/14 and 5/14, where n₂ = (z+x+u)/√3. The pointer operator is (I + |q⟩⟨q|)/√2 with q = (z+u)/√2. Its total normalization weight is 43/56. The second mode alone feeds |0,z⟩ with normalized weight (5/14)(1/8)/(43/56) = 5/86. The other components go to carrier z under U and cannot produce tag 3. In sector 0, U sends z to (z−x)/√2 and K₃x = −z/2, giving the additional factor 1/8.

Compare the two possible next contacts U and (Q−G)U on this same tag-3 output. The pointer stays in sector 0 and the carriers are now (z−x)/√2 and (z+x)/√2. They are orthogonal. The following probabilities condition on the first tag 3. Each row is a separate experiment.

| Test | U | (Q−G)U |
| --- | ---: | ---: |
| Next gate P₀ directly | 1/2 | 1/2 |
| Read P₁ before resolving P₀ | 1 | 0 |
| Insert another U before P₀ | 1 | 0 |
| Resolve and pool Q and G, then insert U before P₀ | 1/2 | 1/2 |
| Read the coherent new record on (&#124;0⟩ + &#124;3⟩)/√2 | 9/16 | 1/16 |
| Dephase that record in its label basis before the same test | 5/16 | 5/16 |

The P₁ reading equals (1 + Re γ)/2. An additional U realizes that reading in sector 0 by the transported gate identity in row 3135. Its contrast of one is conditional, or **5/688** per original quiet_perp input if the other branches receive identical treatment. This second consecutive coupling before a read is a diagnostic insertion. The archived repeat interposes a read.

The new five-label record in the last two rows differs from the older three-sector pointer. For the coherent writer Σⱼ |j⟩ ⊗ Bⱼ the superposition test has amplitude operator (B₀ + B₃)/√2. The two contributions interfere with opposite signs. The joint writer preserves orthogonality, while that record-only test recovers part of the difference. A resolved or dephased label cannot perform this test. The coherent comparison fixes the original relative phases of the writer legs and a choice of readout.

## Scope and reproduction

Rows 1839 and 1840 compare responses after failure and reconstruct a particular coherent correction. Rows 2831 and 3135 show how an intervening coupling can expose a distinction hidden by a direct gate. The disk classification and the sign comparison above are retrospective deductions. They do not establish which contact occurs, why it occurs, or why a particular order or phase would be selected. The archived data alone do not certify the all-input premise for a physical implementation.

Run `python -B phase46.py` with SymPy. The [exact check](phase46.py) constructs the matrices from the archived formulas, including the raw covariance and weak update. It checks the inverse, branch factors, disk realization, weights and order controls. The rank-one argument supplies the universal necessity proof.
