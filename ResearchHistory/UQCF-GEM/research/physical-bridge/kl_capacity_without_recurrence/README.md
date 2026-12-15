# Can finite relational capacity force change?

15 December 2026 · Research note for independent review · Physical bridge NOT_DERIVED

**Answer in the tested models.** The finite chart fixes a withdrawal budget. The quantum correction fixes the dimension it uses on blank inputs. Neither fixes the total physical capacity behind those inputs. Exhaustion alone does not entail continued transformation. There is a sharper conditional requirement on a closed reversible law. If a finite law can carry information into a sector, it must also permit equally strong transfer out of that sector on some inputs.

This audit asks what follows from the allowed states and a single operator. It uses no repeated application, reset or clock in the arguments. Stationary means satisfying UρU† = ρ for the specified U. A statement about an operator or a stationary state does not establish that the operator is physically applied.

| Meaning of capacity | Exact statement | Consequence at the limit |
|---|---|---|
| Surplus holdings in the fixed chart | 23,232 at the intact atlas | At zero the atomic rule rejects every withdrawal. |
| Record directions used by the archived blank-input channel | Exactly three | More storage is compatible with the same chart outputs. |
| Conditional record behind the two-leaf AA chart | All three directions can be equally occupied in a stationary global state | Full conditional occupancy is compatible with stationarity. |
| Every possible tag input subject to withdrawal-only support | In finite dimension, reversibility forbids every strict withdrawal | This stronger premise rules out the correction itself. |

## 1. Exact exhaustion under the inherited rule

For each leaf l let h_l count its current holders. The [stock operation](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L20-L27) allows a withdrawal precisely when another holder remains, on a star with a common root. The [earlier admissibility result](https://github.com/proteinfoldingengine/WetLabEngine/blob/0f2ae6eb7e2d6b264e9ff11362ae2197468c7fb8/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/README.md#L5-L10) gives this criterion without choosing an interaction graph. Thus

    B = Σ_l (h_l − 1)

counts available excess incidences. Every allowed edit consumes one unit. B > 0 guarantees at least one possible edit. B = 0 permits none. No condition asserts that an allowed edit must execute.

In the [121-chart atlas](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/orbit_probe.py#L40-L50), the 968 leaves each start with 25 holders. After 12 supplied initial withdrawals and the 36 conditional corrections of the [prior experiment](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_and_reference/README.md), B is still 23,184. That stable endpoint did not exhaust the chart budget.

**Last-edit test.** Assign each leaf to its first holder in the [eleven-chart cover](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/pr169_replay.py#L10-L16). Give chart 1 an additional copy of leaf 1 alongside chart 0. This is a reachable test preparation with B = 1. The choice of preparation is supplied. The 109 root-only rows can be omitted when computing minimum covers because they contribute no unique leaf.

| Which chart drops leaf 1 | Minimum cover size | Trigger | Accepted withdrawals at endpoint |
|---|---|---|---:|
| 0 | 11 → 12 | True | 0 of 968 |
| 1 | 11 → 11 | False | 0 of 968 |

The same state gives both outcomes. A trigger records destruction of every former optimal cover. It does not authorize a further deletion. [Test and exact counts](capacity.py) · [Output](capacity.txt) · [General counting proof](CAPACITY.md)

## 2. The correction determines an occupied rank, not a physical ceiling

Use the [archived two-leaf protocol](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/REVERSIBLE_PROTOCOL.md) and [isometry](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L35-L73). Its quantum representation and blank auxiliary input are assumptions. For any isometry V of this channel, write

    V|i⟩ = Σ_c |c⟩|e_ci⟩.

The Gram matrix of the auxiliary vectors is fixed by the chart outputs on the input matrix units. In particular the (c,b) entry of the output on |i⟩⟨j| is ⟨e_bj|e_ci⟩. Its rank as a matrix indexed by (c,i) and (b,j) is exactly the dimension of their span. This is the usual Choi-rank characterization of the minimum pure-environment dimension. See [Watrous, The Theory of Quantum Information, section 2.2](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=89).

For the nine inputs, four columns contribute the blank, two contribute tag x, two tag y, and the last contributes (x+y)/√2. The nonzero eigenvalues of the normalized Gram matrix are 4/9, 3/9 and 2/9 for every normalized real coefficient pair in the archived family. The [replay](occupied.py) verifies the six original parameters. A 19-dimensional auxiliary realizes exactly the same visible output on all 81 matrix units as the three-dimensional auxiliary. This example adds unobserved directions. The [infinite construction](CLOSED.md) also shows that extra directions can participate in the law.

The [24-qubit bound](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_and_reference/README.md) concerns a different family with 4¹² histories and one common chart output. It establishes a minimum conditional capacity. Nothing here establishes a universal ceiling or that every available direction is occupied.

## 3. A stationary counterexample and its sharp limit

In the archived reflection at u = 0, v = 1, let b be chart AA with blank tag and c chart BB with blank tag. Write a₁ and a₂ for blank inputs (3,1) and (1,3), with 3 meaning both holders. Their corrected images s₁ and s₂ are AA with tags x and y. The [reflection formula](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L65-L78) fixes b and c and interchanges each aᵢ with sᵢ. No additional register is introduced.

The following orthonormal vectors are fixed by that same operator.

    (b+c)/√2,    (a₁+s₁)/√2,    (a₂+s₂)/√2.

Projecting these vectors onto the AA sector gives its entire three-dimensional basis divided by √2. Hence every coherent state of the three AA tags is represented within a globally stationary code, with AA weight 1/2. This is a subspace statement, with no measurement invoked to generate the state.

A second construction reaches the **largest possible AA weight with uniform conditional tags**. Take

    ρ = [ |b⟩⟨b| + Σ_i |aᵢ+sᵢ⟩⟨aᵢ+sᵢ| ] / 5.

This density operator is invariant. Its AA weight is 3/5 and the conditional tag state is I₃/3. Dropping the two cross terms within each pair gives the same result for an incoherent mixture. Thus coherence between the two sectors is unnecessary for this saturation example.

To prove optimality, let A be the two-dimensional damaged input subspace and S its corrected image. Stationarity implies that their probabilities agree. If AA has probability p and its conditional tags are uniform, S has weight 2p/3. A lies outside AA, so 1 ≥ p + 2p/3 and p ≤ 3/5. The bound applies to any unitary with those prescribed columns.

**Important limit.** A state entirely in the corrected nonblank sector cannot be stationary because its preimage is orthogonal to it. The state supported wholly on AA with uniform tags has trace distance 2/3 from its unitary image. A demand for both that support and stationarity would be inconsistent. The contradiction arises from the specified input-output relation. It supplies no rule for execution. [Stationary checks](occupied.txt)

## 4. What finite reversibility actually forces

Divide a finite closed space into a chart sector B and its orthogonal complement. Write K for the block of U from B to B, X for the block into B from outside, and Y for the block from B to outside. Unitarity gives

    XX† = I_B − KK†,     Y†Y = I_B − K†K.

The two right sides have the same spectrum. Every incoming singular value thus has an equal outgoing singular value. These are alternative matrix elements of a single operator. No time order is needed. In the stock reflection the terminal cut has five unit singular values in each direction, verified in [the output](occupied.txt).

The result demands **available reverse capacity**. It does not determine an occupied outgoing mode, select an interaction partner or force another operation. The [previous reuse theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/README.md) needed an additional invocation to read out the hidden distinction.

For a finite closed law that only allows deletions on every auxiliary input, every downward-closed chart sector has zero outgoing block. Its incoming block must also vanish. Applying this to every threshold on the number of holdings eliminates all strict withdrawals. The original reflection avoids this obstruction by allowing nonblank inputs to restore memberships. [Stronger symmetry obstruction and infinite example](CLOSED.md) · [Earlier discussion of the finite obstruction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7751512654)

## Implication for the research program

A direct next test is whether an inherited record operation actually supplies a reverse or redistribution channel together with the required transformation under holder exchange. Finite reversibility constrains the channel if a forward correction exists. It does not establish invocation or identify a physical time parameter.

## Reproduction

Use Python 3.12 with NumPy 2.3.5 and assertions enabled. [shared.py](shared.py) verifies the inherited files by Git blob ID. Scripts use sibling directories already present on this branch. From this directory run in Bash

```bash
set -eo pipefail
for test in capacity symmetry occupied infinite
do
  python3 "$test.py" | diff - "$test.txt"
done
```

All comparisons are offline. The sparse probes in infinite.py accompany the analytical proof and do not replace it.
