# Batch 54 · Does a source need an exact location?

[Source records](sources.json) · [Independent calculation](orbits.py) · [Output](orbits.txt)

This public review packet concerns seven unmatched texts, rows 3263–3269. Rows 3261 and 3262 are indexed context. See the [independent review](GROK_REVIEW.md) for the final scope. Evidence counts attach to texts, not to separate discoveries.

## Why the earlier work changed course

The v15.45 relation between the balanced field and its face coefficient follows by substitution. Row 3263 therefore asks where an input could originate independently of the geometry. On a supplied faithful tripartite state, let D be log ρABC + log ρB − log ρAB − log ρBC, extended by identities. Take ρ = (I+r Z⊗Z⊗Z)/8, |r|<1. Tracing out any site removes the product. All one- and two-site states stay maximally mixed, but D = log(I+r Z⊗Z⊗Z) changes from zero to nonzero between r=0 and r=1/2. Even Tr D = 4 log(1−r²) changes. The global spectra differ. Opposite signs of r are related by a local bit flip. These diagonal examples require neither entanglement nor a physical source interpretation.

Row 3269 reports the frame and location tests. Averaging independent local unitaries sends a Hermitian operator to its normalized trace times identity, so an invariant real-linear operator-only map into a trivial frame representation only sees the trace. Even an available scalar does not locate a source. If translations fix the input and act transitively on consistently oriented square faces, every equivariant boundary output is zero. A supplied face and nonzero scalar yield a nonzero boundary. Neither the scalar nor the face is thereby derived.

## What the execution receipts establish

* 3265 and 3264 · Evidence preflight checked ten pinned records. No complete witness packet was submitted. File integrity cannot establish semantic sufficiency.
* 3267 · The six-qubit thermal example supplies a joint state. Its derivation from primitive records was missing. The trace stopped at provenance.
* 3266 · A separate search of five declared artifacts found no derived joint record there. It cannot establish absence elsewhere.
* 3268 · Stage C reports two node-to-site assignments compatible with the same frozen constraints and no earned equivalence between them. Representation nonuniqueness is relative to that contract. No source value was computed. A missing derivation is different from a zero measurement.

The coordinator checked all nine Git blob identities against the inventory. With CPython 3.13.5 in [the original exploratory directory](https://github.com/proteinfoldingengine/WetLabEngine/tree/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.46-primitive-joint-source-admissibility/exploratory), proof_checks.py passed 195 assertions and reproduced SHA-256 f686af1a062a92ff64c0de115ae522da17272bf4ec1c182c367e6ea8d3d9fe11. All eight test_typing_probe tests passed. typing_probe.py reproduced 1204e72298c01bef99c4b8aff24939abbac189d2098b65189ba64a04939a196b. Python 3.12.16 changed only the runtime field of the first JSON. A subsequent coordinator check ran the 63 top-level unit tests and 8 exploratory typing tests under CPython 3.13.5. All 71 passed. The four stage outputs matched byte for byte. These are local reproductions, separate from the archived CI claims.

### Reproducing the staged checks

Use v15.46 from the inventory cutoff 7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0 in a temporary tree. Stage A requires the exact input blobs in docs/INPUT_TYPE_INVENTORY.json. The project README at the cutoff has changed. For this replay the coordinator used ResearchHistory/UQCF-GEM/README.md (blob e841c87f43982f811643e0a1bbaaa1996210a26f) and Tmp/TOE/UQCF_Quantum_Compatibility_Lab/uqcf_quantum_lab.py from the inventory head 20650af8d9583383925efc570026666b47d12788. Preserve paths relative to the root. The earlier gate rejects the changed README as expected. The study root below means the v15.46 study directory.

Run python3.13 -m unittest discover at that root and python3.13 -m unittest test_typing_probe inside exploratory. Run [replay.py](replay.py) via standard input at the study root with assertions enabled and compare [the four hashes](replay.txt). Matching a receipt validates the recorded calculation under its stated contract. It cannot supply a missing physical identification.

## Recovery extension · How much location information suffices?

Use real face coefficients on the connected periodic square grid. Let B be the oriented face boundary. For a possible input x let H be the translations that fix x. Suppose H has q orbits on faces. On the translation orbit of x, possible equivariant boundary values at x form a space of **dimension q−1**.

Indeed, any value at x is fixed by H. Conversely if b is fixed, prescribe the value at gx to be gb. This is well-defined because any two choices of g differ by an element of the stabilizer. For a fixed boundary b=Bc, average c over H. The boundary remains b and the averaged coefficients are constant on each orbit. That coefficient space has dimension q. The kernel consists exactly of constants because zero boundary forces equality across each neighboring pair, and the grid is connected. Subtract one dimension. This proof does not require the source rule to be linear. It allows arbitrary equivariant assignments on a single orbit, without extra continuity, locality or dynamical constraints.

A row label leaves L−1 directions. On an even grid a label that distinguishes only alternating columns leaves one. With z(x,y)=(−1)^x the boundary Bz is nonzero, and a one-column translation reverses it. Yet the signed operator C from Batch 53 kills z because (I+X)z=0. Here C acts on the face coefficients, not on the edge boundary. Since it kills constants, C also defines a map Bc → Cc on the boundary space. The only permitted direction in this example is invisible to that map. This observation does not posit a new physical coupling. The comparison uses the same coefficient coordinates.

On odd sides translation by two columns generates all column shifts, removing the exception. Outside the boundary target a uniform horizontal circulation is translation invariant and nonzero. The zero assignment remains allowed in every case. A supplied partial location can permit a signal without forcing it.

Run python orbits.py with SymPy. Columns are side, translation generators by case, number of face orbits and dimension of fixed boundaries. The script checks dimensions using the oriented edge matrices on sides 5 through 8 and tests the even-grid exception.

## Grouped review request

Read rows 3263–3269. Separate direct scoped support, context and incomplete records. Distinguish historical receipts from actual reruns. Challenge the orbit argument, quotient map, parity example and permission versus necessity. Give a rejecting control and corrections. No physical or native source claim.

## Coordinator control added after submission · What does the verifier check?

The archived Stage C witness exhibits two different length-five permutations. The contract records a dimension-preservation requirement by name. In [a separate local control](check_size.py) the same archived verifier also accepted pairs of internally consistent permutations of lengths two and six under the same contract. Run via standard input from the v15.46 study directory. The test varies both lists together. It does not change the historical result file.

This does not refute the formal freedom to assign labels. It limits the meaning of the receipt. The checker tests that the two lists have equal length, are distinct permutations and carry matching declarations. It does not independently derive a physical carrier dimension or verify it against the earlier six-qubit example. The formal ambiguity and the earlier thermal example must remain separate.
