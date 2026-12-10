# Prospective holdings-only neighborhood test

Unnumbered Path-A construction on research commit 5edb7634cfe9b094bf46f88c616f27b13ee6a26e. No scientific execution of this fixture has preceded this protocol. The positive candidate and its logic were designed by hand. This tests identifiability inside the v16.53 input class. It does not posit a physical growth law.

## Inputs and prediction

Supply only thirteen named sites and their unordered memberships. Names track physical sites across arms. Assign R all labels 0 through 8. Assign A={0,1,2,3,4,8}, B={0,1,5,6,7,8}, C={2,4,5,7}, D={3,6}. Six other sites have {1,2}, {2,3}, {3,4}, {1,5}, {5,6}, {6,7}. X has {0,1}. Only Y varies: {8,2} or {8,5}. Use {8} as the ambiguity control. There is no parent list, distance, or address for X in the reconstruction. Check the historically admitted arities 0,2,3,4 and ancestor containment. In both principal arms all site supports are distinct, so strict containment is valid there; explicitly verify distinctness in controls, too.

Prediction: the root and four upper parents are forced, six sites can attach only one way after root saturation, Y selects a branch directly and X must attach to the other. The unordered tree should be unique in each main arm. The two candidate parents and X have unchanged holdings. Exactly one of A,B should be able to discard label 0 at that site under the original v16.26 rule; this address should reverse across arms. Check the full receiver paths using the unmodified v16.53 normalizer, ranks measured from each recovered tree and the historical full-path verifier. Report any actual local edits, their presentation dependence and any failures. Whether a particular subsequent write or payload is forced is exploratory, separate from the parent prediction.

## Controls and verification

Reconstruct without a declared root via admissible parent assignments. Independently enumerate rooted shapes compatible with memberships or use a differently implemented exhaustive parent enumeration. Check alternative completions for Y={8}, relax the four-child cap while retaining ancestor containment, and permute presentation. Hold the site and label orders common between paired executions. Begin with a fixed order; scope additional orders explicitly, including reversed labels. Reordering siblings is a convention for replay, never input to topology uniqueness. Record positive and negative outcomes. The family is constructed; do not infer historical occurrence, local communications, a dimension of space, a native tree builder, or independent acceptance.
