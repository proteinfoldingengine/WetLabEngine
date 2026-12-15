# Reversible redistribution and the cause of activation

Run OPENBLAS_NUM_THREADS=1 python redistribution.py. The script imports the corrected [raw relational replay](relational.md), which executes the pinned [stock module](stock/paired.py). The comparison retains the token before the stock transfer helper traces it out. It reconstructs the full unitary from the same archived exchange line. The earlier carrier is retained. The input is conditional on the resolved focus, so the reversibility result begins after selection.

## What necessarily changes under contact

Use coordinate order z,x,u and write the token in the orthonormal operator basis |row><column| identified by the archived op map. T is the token, B the pointer and C the earlier carrier. At q=(z+x)/√2 the normalized input is a product across T versus BC. The addressed stock reflection exchanges exactly two labels on TB, with C untouched:

    (T=|z><x|, B=u) ↔ (T=|u><x|, B=z).

Call the reflection R and its projector G=(I−R)/2. The first label has probability 2/33 and C=z. The second is empty. The three-factor differing-axis reflection agrees on this reached input support. For either, exp(−iφG) transfers (2/33)sin²(φ/2) to z. No state-dependent generator fit enters this replay. Only φ=π is the stock full reflection. Other phases test the same direction.

There is a stronger consequence than population transfer. Index token matrix units in row-major order from 0. In the incident state the T=1 and T=3 amplitudes are both 1/√3, and the B=u,C=z probability is 2/11. The cross entry between (1,u,z) and (3,u,z) is therefore 2/33. The contact moves a fraction of its amplitude to (7,z,z) while (3,u,z) is unchanged. After partial transpose on T, the principal minor on (3,z,z) and (7,u,z) has zero second diagonal and determinant

    −(2/33)² sin²(φ/2).

It is negative for every phase except multiples of 2π. A separable state would have positive partial transpose because transposition preserves positivity of each local product factor. Thus any such nontrivial contact entangles T with BC, even without a tuned stopping point. This does not force contact. It is a different partition from TB versus C in the stationary-marginal test. A local TB unitary cannot increase entanglement across TB versus C.

## Accounting at the full reflection

R is an involutive basis permutation. It preserves all global distinguishabilities, including with an untouched reference. It preserves the spectrum and the multiset of diagonal probabilities. In this stated basis it therefore preserves C_rel(Y)=S(diag Y)−S(Y), in bits. The correlated part is the joint value minus the two marginal values, equivalently the mutual information removed by local dephasing. The allocation is basis dependent. Global reversibility is basis independent.

| Coherence in bits | Before | After |
|---|---:|---:|
| Token T | 2.049012 | 1.726072 |
| Pointer and earlier carrier BC together | 1.822049 | 1.681807 |
| Correlated part across T and BC | 0 | 0.463181 |
| Total | 3.871061 | 3.871061 |

The global entropy stays 0.542501 bits. Negativity across T versus BC rises from zero to 0.254320. Applying the full reflection again restores the input. No conservation of this basis-dependent coherence is assumed at intermediate phases, during resolution, or after discarding the token.

## Controls and scope

Full dephasing at input in the same basis preserves the z gain 2/33 but yields no entanglement at the full reflection. The four negativities for keeping coherence on both groups, T alone, BC alone, and neither are 0.254320, 0.077954, 0.064962 and zero. These are diagnostic input changes. At intermediate phases a partial exchange need not be a permutation.

Replacing TB and C by their product leaves the addressed stock gain unchanged. For the differing-axis rule the same replacement reduces the gain from 2/33 to 16/363. This difference persists on fully diagonal inputs. Thus the previously reported focused population advantage can be carried by classical correlations. It cannot by itself certify a quantum trigger. The entanglement witness separates the quantum consequence from that population signal.

Identity also conserves the full information and coherence. The actual archived contact still takes a selected line and a call. The earlier carrier removes the per-history address in the proposed three-factor rule only within the focused family. Neither construction derives its own invocation. Next require a source-generated contact that discriminates coherent and diagonal controls on an accessible downstream outcome without a newly inserted measurement.
