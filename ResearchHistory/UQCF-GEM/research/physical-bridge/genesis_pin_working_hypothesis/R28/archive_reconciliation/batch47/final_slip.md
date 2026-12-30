# What if only the final record slips?

**Recovery deduction from rows 2937, 3000 and 3146.** For any number of aligned earlier records, a single adverse 120° slip at the last write can make the two alternatives indistinguishable to a reader without a shared basis. Stable classical label equality retains a signal under its own calibration assumptions.

## The comparison

Use the quiet x input, n ≥ 2 stopped writes with no mixer, and the sector where all n tags lie in {1,3,4}. Assume all but the final write are aligned. Define A = (|1⟩ − |3⟩)/√2 and B = (|1⟩ + |4⟩)/√2. On this sector x writes (A⊗z + B⊗x)/√2, while z has no occupied output. Thus the final z and x columns each have mass 2⁻ⁿ per initial x. Conditioned on the respective alternative, the n records are

    settled      B ⊗ … ⊗ B ⊗ dA
    continued    B ⊗ … ⊗ B ⊗ dB.

Here d is the final diagonal phase change. The records alone are available. The priors given occupancy are equal. All n records undergo the same unknown unitary on the three occupied modes, and the relative phase φ between tags 4 and 1 at the final write satisfies |φ| ≤ δ ≤ π. Earlier slips would change the hypothesis.

## Best guaranteed accuracy

Let Y be the final ray and r = |⟨B,Y⟩|². Averaging any decision over common rotations cannot lower its worst-case balanced accuracy. Under that average, given the rotated earlier ray b, the mean final projector is rP + (1−r)(I−P)/2 where P projects onto b. The mean k-fold tensor power of P is the symmetric projector Sₖ divided by its rank mₖ = (k+1)(k+2)/2, by unitary invariance on the irreducible symmetric space and unit trace. The averaged state is therefore

    (r − a) Sₙ/mₙ + a (Sₙ₋₁ ⊗ I)/mₙ₋₁,     a = (1−r)/2.

These two projectors are nested. The state is uniform on each of the two orthogonal parts, with weight (n−1)(1−r)/n outside Sₙ. Testing that part extracts the whole difference. For settlement r = 1/4. For continuation r = cos²(φ/2). The minimax balanced accuracy is

    1/2 + (n−1)/(2n) max{0, 3/4 − sin²(δ/2)}.

At δ ≥ 120° the adversary can choose 120° and both averaged states coincide. Guessing then attains the bound. A *known* fixed slip larger than 120° can reverse the preferred decision. A bound that includes 120° is essential to the minimax statement.

At any δ > 0 an allowed nonzero slip gives the continued average positive weight on both parts, ruling out any positive settlement certificate with zero false positives across all frames and slips. At δ = 0 the best such certificate has mass 2⁻ⁿ · 3(n−1)/(4n) per initial input. More aligned writes improve conditional accuracy but decrease this yield, which peaks at 3/32 for n = 2. These statements concern the occupied sector alone.

## A different calibration

Grant stable label equality across the n resolved writes, allowing a common unknown renaming. The first n−1 symbols are independent fair draws from {1,4} under either alternative. The last symbol is independently fair on {1,3} for settlement and {1,4} for continuation. The optimal balanced rule says settled when the final label is new. If only one earlier symbol appeared, this event has probabilities 3/4 and 1/2. If both appeared, it has probabilities 1/2 and zero. Every possible repeat has equal or lower likelihood under settlement, since the unseen renaming leaves the two earlier symbol identities equiprobable. With one-symbol prefix probability 2^(2−n), the optimal balanced accuracy is 3/4 − 2^(−n−1).

For three writes this gives 11/16, even when an unknown-frame coherent comparator can guarantee only 1/2. Requiring three distinct symbols instead gives the error-free occupied certificate of row 3000, with mass 1/32 per original x. The label reader is granted a stable correspondence that arbitrary common unitary uncertainty does not supply.

Run `python -B final_slip.py` for exact enumeration of the carrier columns, symmetric projections and equality-pattern decisions for n = 2 through 10. These controls concern an imposed final slip and scheduled writes. They do not derive a drift law or a physical trigger.
