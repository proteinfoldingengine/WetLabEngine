# Can the same later outcomes erase an earlier distinction?

**Genesis Pin · Research note on §153 · January 1, 2027**  
Exploratory mathematical analysis by ChatGPT for Aaron Spradlin. This extension has not been independently reviewed. It makes no claim of priority.

## What changed when we revisited the archive

The [V222 simulator](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/retained_atlas_capacity_law_proof.py) originally tested when a network could recover from accumulated damage. In the [§151 replay](https://github.com/proteinfoldingengine/WetLabEngine/tree/2b419475feb11c8d273abb1ea5a7f0c6160843bd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_v222_151), omitting one early memory write changed which route won in four of eight fixed calibration cases within 260 iterations. The other four showed no route difference within that window. The simulated network already had a memory register and a routing objective.

The [earlier quantum model](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) offers a different test. Its state carries information about preceding outcomes. [Section 153](https://github.com/proteinfoldingengine/WetLabEngine/blob/79434645d4222c3c088f623bc4a1988f51b49b1b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/CONTINUATION.md) showed that two histories ending on the same face predict different destinations. Here we ask how long that difference can survive if the subsequent outcomes match exactly.

## The same later outcomes reveal a difference in face 3

Consider histories A = (1, 0) and B = (2, 0). Each has probability 5/96 from the maximally mixed state. Both end on face 0 with the same state eigenvalues. Initially, face 3 is equally likely under either history. Now condition both histories on the same further outcomes, in order.

| Further outcomes observed in both | Probability of face 3 next, A | Probability of face 3 next, B | Gap across all next outcomes |
|---|---:|---:|---:|
| None | 14.17% | 14.17% | 20.00 points |
| 1 | 12.70% | 7.11% | 12.05 points |
| 1, 3 | 37.50% | 37.50% | 11.67 points |
| 1, 3, 2 | 7.45% | 32.04% | 24.59 points |

The last column is 100 times the total variation distance, half the sum of the absolute differences between the four probabilities. It equals the largest difference in probability for any set of next outcomes. In the last row, face 3 alone attains that gap. Its two probabilities are exactly $245/3288$ and $869/2712$. The probability of changing face on the next application remains $5/8$ throughout.

**How common is this?** The example was selected after examining the continuations. No continuation of length one or two increases the gap above its initial 20 points. Of the 64 ordered continuations of length three, exactly four do so, namely (1,3,2), (2,3,1), (3,1,2) and (3,2,1). Their combined conditional probability under either starting history is $137/17280$, about 0.793%. Counting sequences alone would overstate how often this happens. This compares conditional predictions after observing the same sequence in each case. It does not measure the probability of two independent runs coinciding.

## Why every finite common continuation retains some predictive difference

Start at $\rho=I/3$. Let $n_i$ be the four unit vectors obtained by dividing $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ by $\sqrt{3}$. Write $P_i=I-n_i n_i^\mathsf{T}$ and let $H_i$ be the plane perpendicular to $n_i$. The inherited instrument assigns probability $p_j=(3/8)\operatorname{tr}(P_j\rho)$ to face $j$ and updates the state on that outcome to $P_j\rho P_j/\operatorname{tr}(P_j\rho)$. Every state here is real and symmetric.

**1. A shared outcome cannot merge two distinct states on the same current plane.** For $i\ne j$, the kernel of $P_j$ is the line through $n_j$. This line intersects $H_i$ only at zero because $n_i^\mathsf{T}n_j=-1/3$. Thus the restriction $L=P_j|_{H_i}$ is invertible from $H_i$ onto $H_j$. A repeat uses the identity on $H_i$. Each update sends the plane state $R$ to $LRL^\mathsf{T}$ divided by its trace. If two such outputs were equal, applying the inverse would make their inputs proportional. Both inputs have trace one, so they would already be equal. Induction preserves distinctness and rank two for every finite common continuation. The two starting states are distinct by their different §153 probabilities for face 1.

**2. The next probabilities detect any such difference.** On the current plane $H_i$, put $v_j=P_i n_j$ for the three other faces. The three symmetric matrices $v_jv_j^\mathsf{T}$ have a Gram matrix under the trace inner product with diagonal $64/81$ and off-diagonal $16/81$. Indeed $v_j^\mathsf{T}v_j=8/9$ and $v_j^\mathsf{T}v_k=-4/9$ for distinct $j,k\ne i$. The Gram eigenvalues are $96/81,48/81,48/81$, all positive. The matrices therefore span the three-dimensional space of real symmetric matrices on the plane. Since $p_j=(3/8)(1-v_j^\mathsf{T}Rv_j)$, equal next probabilities would force equal plane states. This argument uses the real states generated by the given initial state and projectors.

**Consequence.** These histories give different next-outcome distributions after every finite common continuation, including sequences in which the face changes at every step. No fixed number of recent face labels suffices to predict the exact distribution for all histories. The present quantum state itself suffices. A nonzero difference may be arbitrarily small. For example, alternating 3 and 0 contracts one direction on plane 0 by a factor of $1/9$ per pair and leaves the common line fixed. Both full-rank plane states then approach the same line after normalization.

## Interpretation and verification

For every nonempty history, the last face has probability $3/8$ of repeating and its repeat leaves the state unchanged. The three remaining probabilities sum to $5/8$. The calculation separates which destination is likely from whether the instrument is applied. Conditioning on a rare sequence can increase a predictive gap. This gives no evidence of increased distinguishability on average, automatic initiation, or a physical clock. The classical intervention in §151 and the conditional comparison here are different kinds of evidence.

The companion Python script uses integer matrices $Q_j=3P_j$ and exact fractions. It checks all 87,381 common continuations of lengths zero through eight, verifies the probabilities and rank conditions, and sums the probability of the four three-outcome cases. The all-length claim follows from the argument above. Run the script with Python 3.9 or later using its default settings. No third-party packages are required.

[Original shared research entry for §§151–153](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8286611741) · [Original §153 verification](https://github.com/proteinfoldingengine/WetLabEngine/tree/0ece56eec9d5641aa604dd1f297d7a6af545b753/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/native_tetra153)

