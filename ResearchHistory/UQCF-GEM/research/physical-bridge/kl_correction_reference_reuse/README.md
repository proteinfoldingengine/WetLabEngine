# When must a correction record affect the next interaction?

15 December 2026 · Finite results, external review pending · Physical bridge NOT_DERIVED

**Finding.** A reversible correction can leave the same visible chart whether a repair occurred or the chart was already intact. If the already-correct subspace stays invariant and these cases fill every available state behind that chart, reuse of the same unitary without a reset must distinguish the two cases through its visible action. It can leave the identity of the repaired leaf completely inaccessible to the chart. Spare capacity can remove that second-use distinction.

The word “reference” here means that the same operation acts observably differently on two records with identical visible chart data because of a retained distinction. It does not imply an absolute orientation, a time coordinate, or a rule requiring another application.

## 1. What preservation guarantees on its own

The [prior twelve-square calculation](https://github.com/proteinfoldingengine/WetLabEngine/blob/f06688114cd8e61ea3d52503d8a069b723710a20/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_and_reference/README.md) gave an expanded family of d = 4¹² orthogonal input histories with one corrected chart pattern. Suppose a proposed physical implementation is a linear isometry on the history space, starts with a common blank auxiliary state and leaves the chart in a fixed pure state F. Its action on any orthonormal input basis has the form

    |hᵢ,blank⟩ → |F⟩|eᵢ⟩,      ⟨eⱼ|eᵢ⟩ = δᵢⱼ.

This follows from purity and preservation of inner products. Superpositions transfer with all relative amplitudes to the auxiliary space. The final chart and auxiliary can be in a product state even then. If an untouched reference was initially entangled with the input, its entanglement transfers to the auxiliary. An initially separate third system need never become correlated. This is the pure-output case of [Braunstein and Pati, Physical Review Letters 98, 080502 (2007)](https://doi.org/10.1103/PhysRevLett.98.080502).

A common unitary rotation of the eᵢ changes none of these conditions. Thus preservation fixes a distinguishable code but leaves its alignment with a later operation free. Equal visible statistics alone would give a weaker premise. The pure-output factorization cannot be inferred just from agreement on selected measurements.

## 2. A reference forced by reuse at full capacity

Let B be the subspace displaying F. Let L inside B be the already-correct states that stay in L under a closed unitary U, with U L = L. L can be zero. Write K = B minus L in the orthogonal sense, with dimension r. Let A be a d-dimensional space of damaged inputs orthogonal to B, all carried into B by U. Write S = U A.

**Theorem.** S lies in K. On a second use without reset, U S is orthogonal both to S and to L. Consequently at most r−d independent output directions remain available inside the corrected chart for the images of S. For a uniform ensemble over an orthonormal basis of S,

    mean probability of keeping F ≤ min(1,(r−d)/d).

Indeed U preserves the orthogonality of A and S, so U A is orthogonal to U S. It also preserves orthogonality to the invariant L. The projection of U S back into B has rank at most r−d and singular values at most one. This proves the bound. It is sharp by sending as many orthogonal vectors as fit into the spare slots and the rest into A, then completing the unitary.

When r = d, S fills K. For every allowed extension of the correction, the visible retention effect on B is exactly

    P_B U† P_B U P_B = P_L.

Thus already-correct inputs stay and corrected inputs must leave F on reuse. No auxiliary measurement, label decoder or exit destination is specified in this conclusion. The first application, visible subspace, capacity and reuse are assumptions. If L is empty, exit is forced but this particular comparison with an untouched state is unavailable.

**Repeated uses.** If the whole input code retains F for m successive uses, then U A through Uᵐ A are mutually orthogonal in K. For j < k, cancel Uʲ in the inner product and use A perpendicular to B. Therefore r ≥ md. When r = md the last stage must leave B next, while earlier stages remain. This is a possible internal record of stage even without an assigned clock. It is conditional on repeated applications. [Finite checks](reuse.py) exhaust the permutation extensions for dimensions two and three with r from d to 3d. [Results](reuse.txt).

For d = 2²⁴ the previous lower bound of 24 qubits applies to the corrected alternatives. An additional distinct unchanged state with the same displayed chart requires at least 2²⁴ + 1 dimensions there. Keeping all histories corrected through two uses requires 2²⁵ available dimensions in addition to any invariant L. The chart calculation gives no upper bound or evidence of saturation.

## 3. Exact two-leaf test

Use the [archived isometry and reflection](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L35-L73) at u = 0, v = 1. There are two leaves x and y, with holder symbols 1 for A, 2 for B, and 3 for both. The chart AA means (1,1). The auxiliary tags are blank, x and y. Three of the nine ready inputs obey

| Ready chart | Visible first output | Tag | Probability of AA on reuse |
|---|---|---|---:|
| (1,1) | AA | blank | 1 |
| (3,1) | AA | x | 0 |
| (1,3) | AA | y | 0 |

These three outputs exhaust the AA space. The last column follows for every unitary extension in that space. In particular this conclusion does not require that the extension be its own inverse.

**Control.** Add a second tag pair transforming under leaf swaps exactly as x and y. Extend the original reflection by identity on the spare slots. After it, exchange the four blank singly duplicated charts with the four new same-holder tagged states. This composition is one fixed unitary used throughout. It agrees on all nine initial columns and respects both holder and leaf exchanges. All three AA cases now stay AA on the second use. The previously damaged inputs return on the third use. [Capacity script](saturation.py) · [Output](saturation.txt).

### Which event occurred can remain hidden

Two extensions on the same 27-dimensional space use identical first-use columns and both exchange symmetries. The archived reflection returns the initial input on reuse. Another extension sends the two corrected AA alternatives on reuse to

    (|3,1⟩ + |1,3⟩)/√2 ⊗ |x⟩   or   (|3,1⟩ + |1,3⟩)/√2 ⊗ |y⟩.

This is implemented by a swap of orthogonal subspaces after the reflection, with the matching partner construction for BB. The images of the nine blank inputs are unaffected. The chart trace distance between the two histories drops from one in the first extension to zero in the second. All superpositions of this pair give the same chart marginal in the second extension. Both histories still leave AA with certainty.

**Stronger symmetry check.** Four of the nine blank chart inputs are terminal and fixed. Five damaged inputs must fit into eight terminal states with nonblank tags. Only three such dimensions remain free. Hence on reuse, the uniform mean probability of leaving the entire terminal sector is at least 2/5. Under the two commuting swaps, the damaged dimensions in sign sectors (++,+−,−+,−−) are (2,1,1,1). The eight nonblank terminal dimensions split as (2,2,2,2). The invariant sector has no spare slot, so every fully symmetric damaged input must exit the terminal sector on reuse. The [extension test](repeat.py) achieves exactly 2/5 by mapping one direction of each nontrivial sign sector to the spare line and returning the invariant sector to damaged inputs. [Output](repeat.txt). The average concerns five input states, separate from the AA test.

### A later opportunity can be forced without naming a leaf

The [original atomic predicate](https://github.com/proteinfoldingengine/WetLabEngine/blob/a8aaadeb234c4b0b23a97a28dc784b6e9cfe9ca5/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L20-L27) admits at least one withdrawal exactly when the chart is nonterminal in this two-leaf model. The script checks that equivalence on all nine charts. Use the corresponding diagonal projector as a diagnostic. It asks whether *any* legal withdrawal is available, with no selection of a particular actor or leaf.

The invariant damaged subspace is spanned by the doubly duplicated input and the normalized sum of the four singly duplicated inputs. Every singly duplicated basis input has squared projection 1/4 onto it. The projector onto legal-move availability respects both swaps, so other sign sectors cannot cancel this contribution. The resulting bounds hold for every symmetry-preserving unitary extension of the same nine first-use columns. They are attained simultaneously by the minimum-mean-exit example.

| Input class | Availability after correction | Lower bound on availability after reuse |
|---|---:|---:|
| Already terminal, blank fixed | 0 | 0, exactly |
| One duplicated leaf | 0 | 1/4 |
| Both leaves duplicated | 0 | 1 |

The probabilities refer to a chart-basis test. They do not predict that a participant performs a withdrawal. Leaving AA and reaching a nonterminal state are different events.

**Control on the stationary blank.** Equality of the visible channel alone is insufficient. Rotate the blank and the symmetric tag (x+y)/√2 after the archived reflection, with squared cosine 1/3. This retains both exchanges and every reduced first-use chart matrix element. The probabilities of staying AA on reuse are then 1/3 for all three listed AA-producing basis alternatives. This comparison does not imply equality on superpositions. A second example rotates that plane by a quarter-turn after the minimum-mean-exit extension. For all five damaged inputs the legal-move probability on reuse becomes zero. Neither control fixes the blank on already-correct inputs. [Scripts and checks](saturation.py) · [Results](saturation.txt).

**What remains forced at dimension three.** Even without fixing the blank, suppose three orthogonal ready inputs (unchanged AA and the two duplicated alternatives) all give pure visible AA. They span a space P that maps onto the full three-dimensional AA space Q. Thus U† P_Q U = P_P where the subscripts name the projected subspaces. Restricted to Q the retention effect projects onto the single blank AA direction, because the other two input charts are orthogonal to AA. On P, retention after two uses therefore tests exactly one coherent direction, U† applied to the blank AA state. The stationary blank aligns that direction with the unchanged input. Without it, the three named probabilities can agree while some superpositions remain perfectly distinguishable by reuse.

### A fixed receiver can lose access even at unchanged capacity

Keep the archived reflection as a later decoder. Before it, rotate x and y coherently by exp(iθX), leaving the blank alone. Both exchanges and the outputs of the induced chart channel on all 81 input matrix units agree with the unrotated case. For the two corrected AA alternatives, the later probabilities for the diagonal predicate “A can withdraw x” are cos²θ and sin²θ. At θ = π/4 every chart-basis probability agrees. The alternatives remain orthogonal. Matching the inverse to the actual rotation recovers the distinction. [Test](response.py) · [Results](response.txt).

All these calculations use the supplied [quantum chart representation](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/REVERSIBLE.md). Only the first-use descendants are subject to its archived withdrawal requirement. Leaving a terminal chart can restore a membership. The stock deletion-only primitive alone cannot realize that reverse action. No second use or physical completion has been derived.

## 4. A record an existing chart operation can actually use

In the [expanded twelve-square family](https://github.com/proteinfoldingengine/WetLabEngine/blob/f06688114cd8e61ea3d52503d8a069b723710a20/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_and_reference/README.md), the 36 corrective actor–leaf pairs identify all twelve original corners. For each leaf, the corner missing from its three corrective actors is the initiating one. This requires retaining the corrective phase separately and matching the addresses. The union of initial and corrective pairs without phase information contains every corner and loses that distinction.

We tested a smaller record from the [archived withdrawal operation](https://github.com/proteinfoldingengine/WetLabEngine/blob/f06688114cd8e61ea3d52503d8a069b723710a20/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L20-L27). Vary the initial missing corner for leaf 41 between charts 0 and 111. Fix the initial missing corner for leaf 454 at 111. Save chart 0's row from its withdrawal of leaf 454. Subsequently test whether chart 49 can withdraw 41 with that saved row as its only other cover member.

| Order of correction | Seed 0 | Seed 111 |
|---|---|---|
| 454 before 41 | Rejected | Accepted, count falls from 200 to 199 |
| 41 before 454 | Rejected | Rejected |

All 121 final rows agree in all four runs. The live terminal chart 0 rejects in every case. The complete corrective logs still identify the inputs. This shows how an existing operation can use a specific retained distinction, while equal storage of the full history does not guarantee access through this selected row. A caller supplies the order, storage, later pair and query. This is a classical record replay. The code does not implement coherent quantum storage or autonomously deliver the receipt. [Script](receipt_log.py) · [Output](receipt_log.txt).

## 5. What would close the remaining gap?

Test whether the inherited operation can admit the retained record as an input again under its own rules, with no reset, new caller or replacement of deletion-only dynamics by a supplied inverse. The finite theorem predicts a visible distinction when that interface is closed and filled. A model permitting only withdrawals would have to explain where the extra record space comes from or why the next use is inadmissible.

## Verification

Run from this directory in Bash with Python 3.12 and NumPy 2.3.5. The archived code is verified against [blob pins](pins.json) before execution. The chart replay uses the sibling [correction inputs](https://github.com/proteinfoldingengine/WetLabEngine/blob/f06688114cd8e61ea3d52503d8a069b723710a20/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_and_reference/envdata.py) and initialization checks. All five scripts can run offline.

```bash
set -eo pipefail
for t in response repeat saturation reuse receipt_log
do
  python3 "$t.py" | diff - "$t.txt"
done
```
