# What does global quantum preservation protect?

Genesis Pin · 15 December 2026 · For independent review · Physical bridge NOT_DERIVED

**Global preservation guarantees that the old information can be recovered with sufficient joint access. It gives no general guarantee that a particular existing operation will still respond to it.** The inherited chart rules do constrain the changes. A support rule can even force the same consequence for every possible departure while leaving the departure itself optional.

## One operation transfers an old distinction out of the chart

In the [archived two-leaf model](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L14-L78), digit 1 means held by A, 2 by B and 3 by both. Cover one means a single holder has both leaves. The auxiliary is called the tag.

Take the existing real correction at u = 1, v = 0, with the usual blank. No extra writer, reverse invocation or final-state-dependent choice is involved.

| Input chart | Original cover | Output chart | Final cover | Tag |
|---|---:|---|---:|---|
| 21 | 2 | 21 | 2 | blank |
| 31 | 1 | 21 | 2 | −x |
| 23 | 1 | 21 | 2 | −y |

The signs are amplitudes. All three chart outputs are identical. The three tag vectors are orthogonal. Even an arbitrary superposition transfers with its relative phases intact. For **every** coefficient choice in the archived real family there is a two-dimensional code with the same complete loss of chart visibility. [Proof and optional internal reader](COVER.md)

For an isometry V, the old effect A can always be tested globally by $VAV^\dagger$ on the image. By contrast, keeping a particular chart measurement O requires $V^\dagger(O\otimes I)V=A$ on the relevant inputs. This is an additional equation. The distinction is standard in the [Heisenberg approach to observable correction](https://arxiv.org/abs/quant-ph/0608071). It does not presume that an actual participant can implement the transported measurement.

## Which consequences can and cannot change?

| What is held fixed | What follows in the model | Evidence |
|---|---|---|
| All individual leaf channels and every ordinary chart probability | Two allowable implementations still give deterministically opposite values of the same joint observable on input 33. | [Readers](READERS.md) |
| The old auxiliary channel including coherence with a common blank reference | A set of its cross terms fixes the full old isometry up to unused extra space, even if storage grows. | [Reconstruction](READERS.md) |
| Archived real family | A relative phase invisible at either leaf survives on the chart under every real choice. A legal complex correction moves it to the ordinary cover. Independent flags can move it entirely into the tag. | [Phase test](REAL.md) |
| Both exchanges, arbitrary legal complex amplitudes, holder exchange acting trivially on tags | Only identity and simultaneous holder exchange span the universal chart observables. With fixed balanced probabilities one additional expectation survives. | [General proof](INVARIANTS.md) · [Balanced proof](BALANCED.md) |
| The same exchanges with a tag that can carry the holder sign | Even holder parity can leave the chart. Joint parity is conserved by covariance. | [Fixed permutation example](INVARIANTS.md) |
| Actual chart withdrawal support | Each local cover number is nondecreasing, and its net increase counts the true triggers at that parent. | [Path theorem](PATH.md) |

The two-leaf tests involve supplied quantum representations and specified accessible subsystems. A leaf register records which holders contain one leaf. It is distinct from a physical holder. No need for a conscious observer is assumed.

## A chart consequence that needs no new quantum measurement

Use the tree with root 0, children 1 and 2, and grandchildren 3 under 1 and 4 under 2. The holder rows are {0,1,2}, {0,1,3}, {0,2,4}. The first row alone covers the root's children. The only legal first moves drop 1 or 2 from that row. Either destroys its ability to cover both. Every strict descendant has cover two.

For any output supported on this chart and its legal descendants, with any amplitudes or auxiliary dimension,

$$
\Pr(h=2)=1-\Pr(\text{original chart}).
$$

No final destination, initial withdrawal choice or assumption of continued operation is needed. A zero probability of departure still satisfies the equation. Requiring cover preservation here would **freeze the chart**. On a different input, the [two-route example](PATH.md) forces the same increase at completion via different parents and different endpoints.

We reran the inherited routines on 3,522 small input charts. Of 3,416 admitting a withdrawal, 20 force a cover increase on every first move and 295 on every complete route. These are exhaustive counts within the stated enumeration, not physical frequencies.

## Why the number of record states cannot select the consequence

For two holders and n leaves, exact retention of the initial cover requires and permits $2^n$ tag dimensions, or n flag bits. At this minimum the same flags can also implement a law that changes every damaged cover-one input to cover two. Preserving cover would force perfect influence between any pair of leaves. An independent law with the same capacity loses the original cover with worst-case probability $1-2^{1-n}$. [General theorem](STAR.md)

A separate independence question improves on the [three-leaf discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7755845089). With holder-invariant tags and the stock holder symmetry, independent single-leaf responses require exactly $2^n$ dimensions for all n. Without those conditions the thresholds at two, three and four leaves remain 4, 8 and 16, but six leaves admit a [63-tag counterexample](NOSWAP.md) with independent local responses. It uses correlations and selected subsets. It does not preserve full leaf-permutation symmetry. This rules out a universal exact count from global distinguishability alone.

## Implication and open test

The [previous result](https://github.com/proteinfoldingengine/WetLabEngine/blob/9c34efe24a9e73f24a2350cf1bbd0fc8bf0e76ff/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_expanding_access/README.md) required preservation of a chosen cover **contrast**. The old cover **value** on each input is a different requirement. Neither follows automatically. The [shared-thread check](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7756638014) also separates preserving a specified channel from preserving the joint state information.

The most direct operational test is to find whether an unchanged inherited consumer must take the local trigger or cover change as an input on *every* permitted branch. The calculation determines an outcome conditional on departure. Whether a departure occurs and whether a participant receives the distinction remain open. No identification of these model tags with the retained P1 research object is assumed.

## Reproduce

Run from this directory with Python 3.12 and NumPy 2.3.5, keeping the sibling source folders on this commit.

~~~bash
python3 verify.py
~~~

[Verifier](verify.py) checks four inherited Git blob IDs, runs the eight scripts offline and compares output bytes. Analytical proofs establish universal statements. Numerical and exact finite controls test the constructions.

| Calculation | Source | Output |
|---|---|---|
| Old cover and one fixed law | [cover.py](cover.py) | [cover.txt](cover.txt) |
| Local equivalence and record reconstruction | [readers.py](readers.py) | [readers.txt](readers.txt) |
| Observable space and signed tags | [invariants.py](invariants.py) | [invariants.txt](invariants.txt) |
| Real amplitudes and phase controls | [real.py](real.py) | [real.txt](real.txt) |
| Two-holder stars | [star.py](star.py) | [star.txt](star.txt) |
| Six leaves, no exchange imposed | [noswap.py](noswap.py) | [noswap.txt](noswap.txt) |
| Six leaves, tag labels exchanged | [permuted.py](permuted.py) | [permuted.txt](permuted.txt) |
| Native withdrawals and endpoint counts | [path.py](path.py) | [path.txt](path.txt) |
