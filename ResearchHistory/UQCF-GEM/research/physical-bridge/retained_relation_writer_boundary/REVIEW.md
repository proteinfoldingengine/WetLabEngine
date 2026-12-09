# Independent in-session review: retained relation and writer selection

Date: 2026-12-09, America/Phoenix.

**Assessment: PASS within the stated mathematical and implementation scope.** This review was performed by a separate agent in the same research session. It is not external peer review, a completed inherited-stack CI audit, or certification of a native physical mechanism.

Scientific source: `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`. Prospective contract: `113c46cbbcebfb1c08e29708586948f1cf8dbf22`.

## 1. Inspected evidence

I read the contract, complete primary replay, numerical result structure and recorded cases, theorem, result report, source audit, independent exact verifier, exact results, and exact execution log. I checked the local identities of both imported source modules against the reported Git blob and SHA-256 values. I reviewed the mathematics independently of the numerical counts.

This reviewer did not rerun or expand the numerical campaign. The primary author executed the frozen six-state and 48-conjugation domain. A separate verification agent reconstructed all six states with SymPy and solved exact commutant and bicommutant systems without production imports. The first exact scientific execution passed; the subsequent Python -O refusal is an expected negative control, not a failed scientific result.

The distinction between numerical evidence and proof is maintained. Finite conjugation checks establish implementation consistency on the frozen domain; the theorem supplies the general covariance and algebra statements.

## 2. Global phase and the symmetry boundary

The proof correctly treats a selected unitary as a channel, so unitary representatives differing by a global phase are equivalent. For a connected input stabilizer, the relation G_t U G_t†=chi(t)U gives chi(t)^d=1 by determinants. Continuity and chi(0)=1 force chi(t)=1. This is sufficient to conclude commutation with the connected stabilizer without assuming continuity of the selector as a function of its data.

The discrete sign alone would be insufficient: a block swap transforms to its negative and represents the same channel. The primary and exact controls explicitly check this exception and its failure under a quarter-sector phase. For dephased H and the block-diagonal inherited events, the complete relative-phase group fixes every input. The resulting obstruction to a mass-changing deterministic covariant unitary channel is valid.

The result is properly limited to the unitary-selector class. The covariant reset channel has an explicit trace-preserving Kraus representation and positive Choi matrix; it prevents promotion of this result to a general prohibition on CPTP evolution, stochastic operations, or all interaction.

For the coherent states, S fixes H and Q but changes the archived writer's -1/3 entry to +1/3. A fixed positive diagonal entry excludes repair by a global phase. The normalized Choi infidelity is approximately 0.3139952146. Thus the exact archived channel cannot be selected covariantly from those reduced inputs. The code also records that the conjugated writers give the same scalar mass on these inputs, correctly separating exact channel selection from the smaller response objective.

## 3. Full tuple versus algebra supplied as a set

The same S changes the individually specified event P1. Therefore the reduced-data obstruction cannot be used against the complete tuple (H,P0,P1).

For the coherent fixtures, the event commutant has form lambda I_R direct-sum Y_A. Invertible F and the equation lambda F=FY_A force a scalar joint commutant. The conclusion C*(H,P0,P1)=M4 follows in finite dimension.

Both report and theorem correctly preserve two limits. A full algebra contains many operations and does not choose the archived writer. Also, treating the density matrix as an algebraic generator does not make it a physically controllable Hamiltonian or a source of instructions.

The normalizer distinction is explicit and necessary. S normalizes the event algebra N as a set despite changing P1. A scalar pointwise commutant for named generators is not a statement that the algebra-set normalizer is scalar. The theorem does not silently replace one available-data specification with the other.

## 4. Minimum scalar requirement and broader algebraic criterion

For formal covariant unitary-valued functions of (H,Q), F=0 prevents sector-mass change. For F nonzero, the mathematical family exp(theta[Q,H]) has derivative 2||F||_HS^2 at zero. The sign and factor in the derivative are correct: [Q,H] is anti-Hermitian, and -Tr([Q,H]^2)=||[Q,H]||_HS^2=2||F||_HS^2.

This establishes the restricted mathematical possibility boundary without demanding full M4. The report explicitly declines to adopt that family as an inherited law. Its strength, direction, realization and invocation remain unprovided; a density-matrix-dependent update is generally nonlinear and is not automatically a single-copy quantum channel.

For the broader connection question, the cyclic space K=span{D^k ran F†} is the correct object. The commutant equations force a common scalar on R direct-sum K and leave the commutant of D on K-perp. Taking the bicommutant gives exactly M(R direct-sum K) direct-sum C*(D restricted to K-perp). The proof covers degeneracies and explains why rank F alone is insufficient.

The isolated rank-one control and the spreading rank-one control have the same F rank and the same nonzero formal scalar derivative, but algebra dimensions 10 and 16. They therefore test both distinctions: a rank-one relation can suffice for full algebra when D spreads it, and full algebra is unnecessary for a scalar response. These are explicitly supplied positive diagnostic states, not claimed native histories or outputs of the handoff source family.

## 5. Numerical and independent exact evidence

The primary replay obtains Q from the original event loss-span routine, constructs the coherent inputs through the original handoff isometries, and uses the original local writer. Both imported source blobs match their pinned identities. The actual byte verifier rejects modified source bytes; optimized Python is refused before assertion-based gates can be disabled.

The algebra evidence contains complete source-generated bases and closure residuals, rather than final counts alone. The smallest displayed basis singular value is about 1.49e-4, well above the 1e-10 rank tolerance. The maximum closure residual is about 3.28e-15. The slight negative coherent-state eigenvalue near -1.1e-17 is roundoff; the independent exact spectrum is {0,0,1/5,4/5}.

The exact verifier uses consistently row-major matrix-unit linear systems for commutants, verifies each returned basis member, checks linear independence, and takes a second commutant for the generated algebra. This is algorithmically independent of the production word-span construction.

| Fixture | Dimension K | Algebra / commutant dimensions | Formal derivative |
| --- | ---: | --- | ---: |
| Coherent H1 | 2 | 16 / 1 | 71/450 |
| Coherent H2 | 2 | 16 / 1 | 53/450 |
| Dephased H1 and H2 | 0 | 6 / 3 | 0 |
| Isolated rank-one control | 1 | 10 / 2 | 1/128 |
| Spreading rank-one control | 2 | 16 / 1 | 1/128 |

All 48 registered common-conjugation cases retain the predicted dimensions and scalar derivative. Maximum derivative covariance error is 2.64e-16; maximum reset covariance error is 4.43e-16. These are bounded implementation checks, not independent physical evidence.

The exact polar pairings and support-projector extraction are consistent with the source constructions. They determine relations in the current mathematical state description, not a physical state-to-control interface.

## 6. Source and parsimony assessment

The inspected local writer takes no live-state or event-tuple argument. Its fixed M0 is represented elsewhere by a particular ordered qutrit projector product, but that is a different event family from the four-dimensional tuple used here. Its polar factor V0 follows from M0 and should not be counted as an independent free assumption. The global writer still receives its target block and is called explicitly.

The audit preserves that source boundary. It does not create an unnoticed connection from F, its polar factor, or the event-derived subspaces into native writer selection or launch. The absence finding is scoped to the inspected modules and callers.

| Parsimony checkpoint | Review assessment |
| --- | --- |
| Necessity | Improved within the stated class: full history, an invertible relation, and full matrix algebra are not all necessary for the one-scalar mathematical possibility. No globally minimal physical model is proved. |
| Emergence | The retained coherent state and specified inherited events determine a pairing and connected algebra without a new register in these fixtures. Their physical availability as controls is not established. |
| Sufficiency | The formal existence and obstruction results pass. Selection of a coupling and its physical invocation remain unprovided. |

## 7. Review clarification and remaining limits

I flagged one interpretation issue rather than a failed calculation: every frozen active block D is positive definite, so the verifier's F ker D=0 checks are vacuous on this six-state set. The general statement is supported by the theorem's positive-semidefinite quadratic-form proof. The final RESULT.md now explicitly makes that distinction. No numerical rerun or campaign expansion was required.

No remaining code or proof defect was identified that changes the bounded conclusions. The corrected LaTeX expression in the scalar-orbit argument and the final verification-status/source-audit wording were inspected before hashing.

The present work does not prove a native interaction, physical timing, a new field, an actual state-programming operation, or a universal no-interaction law. It does not establish that the inherited event tuple has a physical origin, that an unknown state is available as a classical matrix, or that algebra membership grants control. Those limits are explicit in the final report.

**Final review status:** PASS for the scoped source audit, proofs, six-state exact verification and 48-case numerical consistency checks. Native bridge **NOT_DERIVED**; physical result **Not claimed**; scientific_breakthrough=false.

## 8. Inspected file identities

SHA-256 values below identify the reviewed bytes. This review file itself is covered by the publication artifact manifest.

| File | SHA-256 |
| --- | --- |
| `CONTRACT.md` | `7535ff0800f732af84aadc307e232e9630271fbe816da21ecf6c363088cfa669` |
| `replay.py` | `29a1da3f9e269e5e0bc52f71ff75a658f53a7b0fc128e94f1a8b9f765a853f9d` |
| `results.json` | `c3579019677b6e4cf6c92b5be45e7ba9b69053570b47a3d04cd779a2122c42da` |
| `THEOREM.md` | `adf10f771aa3b82d59d4a93738f05db75c595b98743adb158353776442140eb0` |
| `RESULT.md` | `31bd3c9a5314854b5cf3109f2f5b9e1d02d26ae00440d61bf6895abb4dcf4445` |
| `SOURCE_AUDIT.md` | `b4083b13ab32a775c63170c838b1e9eac27fd0fddc860326f1584d75db13723a` |
| `verify_exact.py` | `44f9e545e7e595e53a0a11d98b3395b42b3cde5b55f86cbfc58030ea13191336` |
| `exact_results.json` | `68b09ba201ef65cefd126b0f35e7db55b94cdec6eac33664ea49c57df6a74588` |
| `exact_execution.log` | `267113c5e3052d31ed7587917152817894cd3b97eb0ab465bb2399b4fdafcb4f` |
| Pinned source `defect_handoff.py` | `146578f7c8e536ba0d634ea1914c82f4c40c6ac2aa0196a73cfcf42ad91a93c6` |
| Pinned source `event_commutant_handoff.py` | `6fa1c7832c4ef88286bf3b9c4d0529beac5a426099dc2ebf622d62d2814a7f62` |
