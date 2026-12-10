# Source audit: archived representation versus supplied response

## Inspected source

All source references use immutable scientific SHA 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, under ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/.

- record_dilation.py, blob 2b722dc944b0c36361265fcdc6e37bc2d841067b: coordinate_plane_instrument(), isometry_from_kraus(), record_projectors(), dephase_pointer(), and pointer read helpers.
- MINIMAL_RECORD_DILATION.md: especially sections 3, 6, 7 and 9–10 on the record complement, capacity, preservation, and remaining physical-access premises.
- atomic_actualization.py and ATOMIC_ACTUALIZATION.md: previously inspected face-path comparison; projector and strength remain arguments of that helper.
- Prior thread entries 7571354119 and 7571743390 supply the known capacity comparisons that this audit independently verifies.

The production replay imports only record_dilation.py. Its source gate validates the complete Git blob before import. The independent verifier imports no archived or production scientific code.

## What the source actually provides

coordinate_plane_instrument returns K_i=(I-|i><i|)/sqrt(2).
isometry_from_kraus stacks the three matrices, giving pointer-first V=sum_i |i> tensor K_i in the actual array ordering. The source docstring writes the factors in the opposite order; this audit uses and verifies the implemented stacking order.

The isometry's range has rank three in the nine-dimensional joint representation. Resolving its pointer on unbiased input yields the rank-six quiet mixture. These are distinct archived interfaces, not interchangeable names for one preparation.

record_projectors identifies the classical pointer labels. dephase_pointer returns a reduced matrix with off-diagonal entries set to zero. It returns no addressable purifying environment, clean auxiliary state, or operation that consumes such an output.

MINIMAL_RECORD_DILATION explicitly states that a mathematical dilation's form and minimum dimension do not establish the physical existence or accessibility of the enlarged algebra.

## What this audit constructs

The projectors E,Q,S,T are computed from the supplied instrument and branch correspondence. Their linear-algebraic form is determined by that data.

U_c and U_w are supplied closed comparison operations. Their cyclic orientation is disclosed. Neither is an archived receiver law.

The directed partial isometry J maps each match to an equal superposition of allowed carrier coordinates while retaining the pointer. It can be written using the swapped archived isometry and the matching embedding, but that algebraic composition is not an existing call path. The open channel, its strength g, ancillary blank and joint rotation are constructed controls.

The ancillary output records whether repair occurred in the chosen dilation. It is not a copied preparation identifier or an inferred new fundamental object. Its availability and renewal are unproved.

## Bounds on conclusions

This audit makes no exhaustive repository search claim. It does not establish an archived source connection that creates a physical clean resource, supplies the joint directed map, chooses g>0 or activates it.

The general no-go applies only to its stated unital, closed-unitary, carrier-only, stable-source, or independent full-rank ancillary classes. Explicit nonunital and pure-blank controls reject a universal impossibility claim.

No time variable, optical data, decay-rate fit or physical clock enters the tests. All probabilities are per application of specified operations.
