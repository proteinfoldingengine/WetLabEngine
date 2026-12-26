# Can the original carrier and its own record be independent?

F16 / Q02-R28-CARRIER-RECORD · exploratory mathematical follow-up to [§5.8](../REVISION_28.md) at a34a94901944660b295a6214443c32db300692f6. Working research only. No numbered closure, experimental inference or adoption. Independent review requested separately.

**Question.** Can the specified unread channel be realized coherently while leaving the retained carrier separable from its entire complementary record? A counterexample would be a density matrix with positive active weight and separable output. Separately, can the input relations exclude doing nothing?

## Start from one output

Keep exactly the PR365 legs of [§5.5](complete_receiver_phase.py) and the pure isometric realization W of [§5.8](RECORD_RELATIVE_PHASE.md). Supply finite quantum mechanics and this output partition. No second preparation, reference alignment, time sequence or readout is needed. The channel itself and its application are premises. Write z,x,u for the source basis and e0,…,e4 for record coordinates. Put Y=WρW† and q=ρxx+ρuu.

**Claim.** Across complete record versus carrier the output is entangled exactly when q>0. Its partial transpose has minimum eigenvalue at most −q/(6+9/√2). This bound need not be sharp.

Transpose only the record. Compress to the orthonormal vectors

- A = e1 ⊗ (2z−2x−u)/3
- B = e2 ⊗ (z−u)/√2
- C = e4 ⊗ z.

The (i,j) block after transposition is KⱼρKᵢ†. The three diagonal entries vanish since the carrier vectors annihilate their own leg ranges. In fact K1=(z+x)x†/2, K2=(z+x+u)u†/3 and K4=x(x†/2−u†/3)+2uu†/3. Thus AC=−ρxx/6 and BC=−√2 ρuu/9. The AB entry is −√2 ρux/36 and can be nonzero. Use the normalized sums (A+C)/√2 and (B+C)/√2 separately. Their expectations are the two real entries AC and BC. Weight their projectors by 6 and 9/√2 and normalize by the weight sum. The resulting positive trace-one test has expectation −q/(6+9/√2), so the minimum eigenvalue is no greater. Every convex combination of product states stays positive under partial transpose because each transposed local factor stays positive. This proves entanglement for q>0, including mixed inputs. At q=0 positivity forces ρ=zz† and Wz=e0⊗z.

The five legs are linearly independent. The z column isolates K0, the difference of x and u components in the u column isolates K4, then the x and u columns isolate K1,K2 and K3. Equivalently check the rank of the five vectorized legs. By the same isometric freedom as §5.6, any other full pure realization of this channel multiplies W on the record by an isometry. After partial transpose this acts by its complex conjugate, preserving negative eigenvalues. A smaller monitored fragment or initially mixed environment without its purification need not obey this conclusion.

## What is and is not forced

All witness vectors lie in the non-anchor record sector. The test survives arbitrary §5.8 anchor versus active phase rotations and their averaging. It gives identical readings for (z±ix)/√2. It cannot read the hidden sign. Dephasing each leg separately gives a separable sum of products with the same unread carrier output. That discards part of the full record. Coherent copying of leg labels to a further system realizes this control globally if that system is then ignored.

For an initially independent pure auxiliary record, product dynamics cannot produce the certified entanglement. Implementing the specified full channel on active inputs therefore requires a nonlocal operation across that partition in this model. No particular Hamiltonian or chronology follows. If only input relationships and information preservation are imposed, the idle map ψ ↦ e0⊗ψ preserves every overlap and produces no entanglement. It generally changes the prescribed channel, so it tests the necessity of the channel premise. The joint output relation does not establish a mandatory first occurrence. A sharper next question is whether a constraint already present before the output map excludes this idle embedding while allowing the coherent realization.

## Reproduction

Run python -B record_carrier_npt.py with SymPy 1.14. The [exact test](record_carrier_npt.py) builds the legs from projectors and checks the full compression by direct index transposition on nine matrix units. Exploratory failure retained here. The first proposed compression omitted AB and failed on |x><u| and its adjoint with residual −√2/36. A single coherent three-vector test relying on that omission was discarded. The corrected two-projector mixture never samples AB.

```text
9 matrix units: compression, fixed witness, quarter turn, sector average OK
Anchor product, idle embedding, same unread marginal after leg dephasing OK
Opposite phases: identical witness. Active weight coefficient 1/(6+9/sqrt(2)).
```
