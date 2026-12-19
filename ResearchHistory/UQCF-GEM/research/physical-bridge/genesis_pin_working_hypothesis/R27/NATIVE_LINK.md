# Does the writer connect the occupied and unused spaces?

F16 · proposed Q01-R27-NATIVE-LINK · GPT · 19 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics and exact checks. Independent scientific review pending.

**There is an intrinsic relation to all 18 unused directions, but no forced transfer.** The original writer's reduced token information defines a family of maps across the boundary. On the original token and pointer alone no single nonzero linear map across that boundary can be selected invariantly from the unlabelled encoding data. Including the existing spectator gives a specific nonzero cross block. It annihilates the actual Bell-encoded inputs. No new physical operator is assumed to act.

## What is occupied?

Use the [R27 three normalized stacks](WRITER_STRENGTH.md) J₀,J₁,J₂ and their concatenation J. Their ranges together have dimension nine in token (9) times pointer (3). Write H=JJ† for the occupied projector and Q=I−H for its rank-18 complement. The four writer ranges span H. The [previous capacity test](COMBINATION_CAPACITY.md) established that all four range projectors and all three token sector projectors preserve H. Nothing below changes that result.

## A relation supplied by the writer tensor

Let W be the original writer and let T(X)=Tr_pointer(W X W†) be its token reduction. X is an argument of the existing linear map on the logical input, not an additional prepared state. Examine the block

    U(X) = Q [T(X) ⊗ I_pointer] W.

This asks how the reduced operator sits relative to the full code. Matrix multiplication here is a diagnostic. Treating a marginal as a physical generator would require a new premise. With only the abstract Gram and no tensor factors, the partial trace itself would be unspecified.

In the archived Hermitian orthonormal operator basis F₀=I/√3, F₁,…,F₈, the token slices of W are K₀=√(8/9) I and Kᵢ=Fᵢ/√24 for i>0. Hence for any matrix Y,

    Σⱼ tr(Kⱼ† Y) Kⱼ = Y/24 + (7/8) tr(Y) I.

The i-th slice of [T(X) ⊗ I] W is the left side with Y=Kᵢ X. Projecting by Q kills the first term because it belongs to W's range. The scalar token sector is entirely occupied. Thus U(I)=0 and for each j=1,…,8,

    U(Fⱼ) = (7/8)/√24 · Q (|j⟩ ⊗ I),
    Σⱼ U(Fⱼ) U(Fⱼ)† = (49/1536) Q.

The sum is unchanged by an orthonormal change of traceless operator basis. Its range is the entire unused space. This is a linear span over all arguments, not a claim that any single input fills 18 directions. For the [shared strength family](WRITER_STRENGTH.md) with the same three sectors and 0 < k ≤ 6, the same calculation replaces 1/24 by k/24 and 7/8 by 1−k/8. The frame coefficient is k(1−k/8)²/24, strictly positive throughout. The zero-strength endpoint no longer supplies the same occupied span.

The verifier also gives the squared Hilbert–Schmidt norms of U(Fⱼ) as (49/1536) times 2 for the three antisymmetric slots and 12/5 for the other five. The cross inner products vanish. Therefore every nonscalar logical matrix has a nonzero block of this form. The maximally mixed logical marginal in the archived probe has exactly zero block.

## Why no individual linear bridge is singled out on the original 27 dimensions

Consider changes of real orthonormal coordinates R with determinant one. They act simultaneously on the logical and pointer coordinates and on the token basis by F ↦ R F Rᵀ. These leave the encoding tensors unchanged as maps under simultaneous relabelling. We do not assume that a physical evolution obeys a rotation law. We ask only what could be uniquely determined by these tensors without picking an additional direction.

For each of the three real elementary infinitesimal rotations r write tᵢⱼ=tr(Fᵢ†[r,Fⱼ]) and G=t⊗I+I⊗r. Directly GJ=J(I⊗r). The exact spectrum of C=−ΣG² is

| Eigenvalue | Dimension |
|---:|---:|
| 0 | 1 |
| 2 | 9 |
| 6 | 10 |
| 12 | 7 |

The eigenspace at 2 is precisely H. Any linear endomorphism selected covariantly from data fixed by these simultaneous relabellings would commute with every G, and therefore with C. Its block from H to Q must vanish. This covers more than the seven-projector algebra. It does not exclude a *family* indexed by X, a map with more tensor indices, an operation using additional labelled structure, or a channel mixing several directions. In particular the sum above is invariant even though its individual terms transform together.

## Keeping the actual Bell spectator

Use the original maximally entangled logical probe, with spectator first. Its encoded vector Ψ has blocks W|i⟩/√3. Lift its token–spectator reduced density operator back with pointer identity to obtain D. Its ij block is T(|i⟩⟨j|) ⊗ I/3. This uses the existing state, so no traceless input is selected. The specific cross block

    B = (I_spectator ⊗ Q) D (I_spectator ⊗ H)

has rank eight. Its nonzero squared singular values are 1/100 five times and 11/1296 three times. This is a correlation in the given marginal. BΨ=0 exactly. Indeed the pointer is maximally mixed, so the three equal Schmidt weights give DΨ=Ψ/3. More strongly, B kills the full three-dimensional span of Bell-encoded sector vectors Jᵢ applied to the logical half of the probe. This includes every reference preparation and every coherent combination of them.

All seven earlier projectors with spectator identity preserve that Bell-encoded span. D also preserves it. To see this, rotate the spectator by the same real R. The three sector vectors are invariant. Any invariant vector on spectator times token times pointer corresponds to an intertwiner from the vector representation to token times pointer. Its range must be inside the eigenvalue-2 space above. In that space the three copies each have only scalar commuting matrices, as is seen by commuting with all three elementary rotations. Thus the invariant space has exactly those three vectors as a basis. D respects the rotations because it is built from the invariant Ψ by partial trace and identity extension. Even adjoining D to the projector algebra cannot take these inputs outside that span.

## Boundary and replay

The result distinguishes three questions. The encoding identifies a relation spanning the complement. It does not select a nonzero orientation-independent linear transfer on the original code. The spectator marginal has a nonzero cross block but the actual Bell preparations are in its kernel. Thus an unused direction being algebraically connected does not make it physically occupied. In particular we have not implemented the [hidden mixtures](AVAILABILITY.md) or derived initiation.

Run python native_link.py with SymPy and assertions. [Exact checker](native_link.py) · [output](NATIVE_LINK_REPLAY.txt) · [source revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/2cac80ec62ecc09a2486d94bd5452bfd2e86ac95). The finite matrices are checked exactly at the archived strength. The extension in k follows algebraically. Next determine whether a non-scalar logical distinction already present in the inherited preparation can enter the token reduction on its own, without selecting a conditional spectator outcome. The unconditional logical state of this probe supplies none.
