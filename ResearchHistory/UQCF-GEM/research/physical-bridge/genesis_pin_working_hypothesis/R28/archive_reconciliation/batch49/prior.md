# When a prediction is cheaper than a record

The old simulations asked successively stronger questions. Can a reduced description predict the observed data? Can a physical channel keep just that information? Can one copy of its output deliver the correct event? A single example separates the last two tasks. The prediction can be decoded exactly from ensemble averages while every possible binary measurement on one encoded copy incurs a worst-case probability error of at least **one quarter**.

## What was recovered

| Original source | Historical finding | Fresh check in [prior.py](prior.py) |
| --- | --- | --- |
| [3212 · Retained motion](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.17-retained-motion/README.md) | A fixed readout closes under 17 of 96 supplied motion and mask choices. | Reconstructed all 96 from the block supports and added a two-level phase control. |
| [3214 · Invariant completion](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.18-invariant-completion/README.md) | Of 79 failures, 41 need a partial enlargement and 38 need the full algebra. | Recomputed the minimum block sizes under forward and inverse conjugation. |
| [3216 · Linear prediction](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.19-linear-prediction/README.md) | Dropping the product requirement reduces the dimension in 92 of 112 cases. | Recomputed single-motion spectral ranks and used a finite collection of motion words for the joint lower bound. |
| [3220 · Physical predictor](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.20-physical-predictor/docs/REPORT.md) | The minimum worst-case direct Pauli expectation error is 1/2 when four-body parity is erased. | Summed all 256 character columns and verified every gain of the attaining channel exactly. |
| [3221 · Single-copy readout](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/README.md) | Reconstruct joint masses before conditioning. The reported largest naive error is 0.1440793. | Recalculated all 320 conditional comparisons, two full-rank witnesses and three finite-copy errors. |

Run `OPENBLAS_NUM_THREADS=1 python prior.py` with Python 3.10 or later and NumPy. Compare the result with [prior.json](prior.json). The code reconstructs the matrices from the [frozen generators and initial state](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/baseline/baseline/baseline/baseline/baseline/baseline/baseline/vendor/v1513.py), [adaptive controller](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/baseline/baseline/baseline/baseline/baseline/baseline/baseline/adaptive.py), [basis convention](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/baseline/baseline/baseline/baseline/baseline/recoverability.py) and [prefix comparison](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.21-record-readout/record_readout.py). It includes no archive imports. The original reports describe separate offline inspectors, video and larger verification suites. This reconstruction does not certify those assets, rerun those suites or establish the status of their original publication workflows.

## Where the distinction first appears

Write E for deletion of off-block coherences and C for the supplied unitary conjugation. Prediction from the retained state is exact precisely when E C = E C E. Taking adjoints shows that inverse conjugation must preserve the retained algebra, since inclusion in the same finite dimension is equality. Transporting the observation blocks with the unitary always gives a different identity, E′ C = C E. Actual deletion before the motion changes what is available.

For a two-level check take the equal plus and minus superpositions. A Hadamard rotation followed by a fixed diagonal readout gives trace distance one. Inserting diagonal deletion before rotation leaves distance zero. Reading a larger algebra after deletion cannot restore the lost difference. This is a small reconstruction of the mechanism, separate from the archive’s four-qubit illustration.

The starting algebra contains every diagonal matrix unit. A nonzero entry of any allowed operator can therefore be isolated by left and right diagonal projectors. Multiplication forces all connected entries into the same block. Iterating those forced merges for the motions and their inverses gives the smallest invariant algebra for the resolved supports. The numerical support test rejects magnitudes strictly between 10⁻¹² and 10⁻⁹. It does not prove exact zeros for subthreshold terms.

## Which parity disappears?

With all four labels pinched, the distinct dimensions are as follows. Counts include identity.

| Motion family | Linear prediction | Invariant algebra |
| --- | ---: | ---: |
| Supplied initial motion | 126 | 256 |
| A1 or A2 separately | 44 | 128 |
| B1 or either B2 separately | 40 | 64 |
| All six together | 255 | 256 |

For each single motion, group the adjoint eigenvalues and sum the ranks of the projected matrix units within each group. This gives the cyclic span because interpolation in the adjoint separates the distinct eigenvalues. Complexifying the Hermitian span preserves its dimension count. The code rejects singular values strictly between 10⁻¹¹ and 10⁻⁸.

All six motions commute with Γ = Y⊗Y⊗Y⊗Y. In the completed label basis, the diagonal seed is perpendicular to Γ. Its conjugates therefore span at most 255 dimensions. The script obtains numerical rank 255 using the diagonal seed along 100 fixed word prefixes. Every other mask contains that seed. Testing the projection of Γ onto each masked algebra identifies exactly two exceptions, `0000` and `0001`. Both probe parity and reach 256. The other fourteen remain at 255. These are numerical ranks for the frozen operations. Neither the number of coordinates nor the number of blocks measures physical memory in qubits.

The orthogonal projection removing Γ sends a product of four positive Y eigenstates to a matrix with minimum eigenvalue −1/16. A linear predictor need not be a physical channel. Exact direct preservation of every remaining Pauli on all inputs would also fix all single-site X and Z operators. As fixed unitaries of a unital completely positive adjoint they belong to its multiplicative domain, so their products are fixed too. Those products generate the full algebra.

## The two minimax statements use different freedoms

**Choose the channel, keep the Pauli measurements.** For a same-carrier channel Φ set t = Tr[Γ Φ(Γ)]/16. Expanding its Kraus operators in the Pauli basis gives nonnegative weights q(E) summing to one, the summed squared expansion coefficients. The diagonal gain on P is the weighted mean of its commutation signs with E. The total commuting weight for Γ is c = (1+t)/2.

Sum those signs over the 126 Paulis commuting with Γ other than I and Γ. An error I or Γ contributes 126, each other commuting error contributes −2, and each anticommuting error contributes zero. Thus the average gain over those observables is

    [128(q(I) + q(Γ)) − 2c] / 126 ≤ c.

Some observable has gain at most c. Its worst-input absolute expectation error is at least 1−c, by pairing its adjoint error with that Pauli and dividing the trace by 16. Erasing Γ sets t to zero. The half-error bound is attained by applying identity with probability 1/2 and each of the 128 anticommuting Pauli errors with probability 1/256. All 254 visible traceless gains equal 1/2. Doubling an ensemble mean then recovers the target expectation, with a sampling cost.

**Fix that channel, choose any binary measurement.** For the first A1 effect F of rank eight, the inputs F/8 and (I−F)/8 give ideal probabilities one and zero. Their encoded outputs are (2F+I)/32 and (3I−2F)/32, at trace distance 1/2. Hence every effect has a probability gap at most 1/2 and incurs at least 1/4 error on one input. Measuring F yields p/2+1/4 for every original probability p, attaining that worst-case error. The witnesses have minimum eigenvalue 1/32. All finite tensor powers stay full rank, even though the optimal equal-prior error for this commuting pair falls from 1/4 on one copy to about 0.01730 on fifteen. This does not bound every rank-one event by 1/4. A deterministic full history can lose 15/32 of its raw probability.

## Why a local rescaling fails

For a nonempty prefix with effect trace r, recover its mass by p = 2q−r/16. A first measured Z observable anticommutes with parity, so either outcome projector sandwiches Γ to zero. All subsequent branches inherit that cancellation. Apply the mass correction to both child and parent before dividing, with a positive resolved denominator. For schedule B1, A1, A2, B2 and record assignment 0001, the last conditional is 0.7821137. Directly applying twice the encoded conditional minus one half gives 0.6380344. Correcting the joint masses recovers 0.7821137.

The distinction matters to Genesis Pin. A rule for estimating data across copies cannot by itself supply an event on one copy. The next test asks what must survive if either of two complete branch outputs might be required. The carrier, available operations, readout and schedule are supplied throughout. No cause for a particular event follows.
