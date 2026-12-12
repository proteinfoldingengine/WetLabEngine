# Original enclosing caller: internal reference selection versus loss-driven selection

**Status:** GPT-only exploratory source execution. Native bridge NOT_DERIVED. No Gemini, independent review, CI, physical experiment or merge.

Continues [PR317](https://github.com/proteinfoldingengine/WetLabEngine/pull/317) and the historical V1653_TERNARY_JOINT_READ result. Addresses Aaron's direction to remove supplied premises rather than repeat conditional readouts.

## Source and execution

The complete original v16.53 producer.py (blob 0501a1b32c0a660646ff95ecbb8a37a8f2e04b80), cover.py (7680cbacb22eac984f5377ad0b679e95b4632785) and feasibility.py (9e995e21c9a477034a2fd4be615e28a2551b0bf9) from f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8 were executed, unchanged, after exact Git-blob checks. Unlike PR317, this is the full original producer module. Read-only sys.setprofile records actual call/return states; traced and untraced paths agree. Audit checks root and carrier coverage, nested support, primitive edits, target profile unit band, final profile and actual re-entry count. It does not claim execution of the original independent verifier. The initial fixture, tree, profile, palette order and outer normalization invocation remain supplied.

## Exact preservation statement

Original normalize_four calls each child, derives a root path, executes lift_root_path, adopts its returned state and calls each child again. In a completed lifted root step, an addition affects only the immediate child-root membership. A deletion of a root membership with no proper-descendant use also affects only that root. Otherwise clear_role copies the entire old role's proper-descendant footprint onto an unused spare and deletes the old footprint before removing the old root membership. This exchanges a nonzero column and a zero column in the restricted proper-descendant incidence table. Therefore the multiset of nonzero restricted columns is invariant under every completed root edit. Every overlap count between any two proper descendants is invariant. Temporary copy/delete intermediate frames need not obey that invariant, but the original lift does not call the nested normalizer in those intermediate frames.

This is internal anonymous structure on fixed proper-descendant sites; it does NOT assert preservation of relations to exterior sites, the same named label at each site, or physical observable access. Ordered local palettes may change. It rules out the intervening root lift as a producer of a newly unique internal overlap by cardinality reduction at the second call.

## Executed bounded domain

Enclose the PR317 ternary subtree T=(leaf,(leaf,(leaf,leaf)),leaf) as the first child of OUT=(T,leaf,leaf,leaf). Outer target 1,2,3; nested target (2,1,2); minimum palette width and one larger; all three original initial permutations, both compact and inflated modes, all common palette orders. Retain every completed normalization and refusal.

- 276 attempts, 276 completions, zero stock refusals.
- 4,212 completed root boundaries including initial boundaries; all preserve the proper-subtree signature and its immediate-child overlap triple.
- 5,100 lift frames including boundaries; 780 transient frames have a different anonymous signature, with no nested call at those transients.
- 108 receiver clearances; 96 complete lifts change named proper-descendant roles.
- 126 first-call versus second-call input overlap triples differ. Zero differ between the first call's completed output and the second call's input. Thus the observed differences are already produced within the first nested normalizer, not by the enclosing lift.

## Direct embedded PR317 control: causal direction

Embed the identical common prestate [63,87,129] into the nested receiver, with three singleton exterior-support patterns yielding outer ranks 1,2,3. Run the full original caller under all six orders (18 additional complete normalizations, separate from the 276 census).

The first nested source/receiver pair overlaps in two labels, 0 and 1. In every run the original first anchor scan picks whichever of 0 or 1 is earliest in the supplied order. The first actual primitive then deletes the other label at the source leaf. These are exactly the PR317 losses after mapping local positions back to global labels. The overlap triple changes (2,0,0) -> (1,0,0). By the end of the first call the triple is (1,0,1); second-call input is identical in all 18. The original caller thus chooses the reference **before** the source loss; the source loss enacts the prior priority choice. No external restart is needed, but the native selection premise is not removed.

This is a stronger causal-direction rejection than simply starting at a poststate. The genuine full caller has the correct continuation but the wrong origin of reference selection for the proposed law. The original fixed six-vertex active/quiet and provenance collision are not replaced by this embedded fixture; their prior failures remain. No new quantum quiet test.

## Reproduction and disposition

Run python audit.py with the three pinned stock modules beside it. Executed audit blob e4313be406afe4162e839a159721926c0fc6445a, full stdout result blob 643523a705e454572548960f0adad9074fc137bf. summary.json transcribes actual counts. The remaining unsupported step is a source occurrence that determines the consequential relation before the existing operation chooses it, on a continuing original object. Avoid further tests of a caller whose selection precedes its loss; seek a different inherited mechanism or state the missing operational premise. No new dispatcher, future endpoint, arbitrary remote read or compulsory progress. Native bridge NOT_DERIVED; complete_native_example_qualified=false.
