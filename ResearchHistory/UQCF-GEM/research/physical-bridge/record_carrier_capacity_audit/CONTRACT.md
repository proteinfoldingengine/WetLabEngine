# Carrier–record capacity audit: prospective contract

## Question and status

Test whether the archived record–carrier systems have enough capacity for a definite match to move the carrier out of the recorded coordinate while every specified quiet preparation stays quiet. Distinguish coherent and resolved records, preservation of the historical record, and the difference between remaining in the quiet sector and leaving the entire state unchanged.

This is a source-pinned mathematical audit, not a numbered-stage closure or a physical initiation claim. The work is authorized by Aaron's current request. All chosen comparison channels and their application remain supplied unless an existing producing/consuming operation is explicitly identified.

Publication and scientific source parent: 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, branch research/genesis-covariant-actualization. Source tree a139fe0e12b07689515659b948c8f28d9f6f2b50. This parent is the unchanged archived source used in prior tests; no claim of full integrated-stage or post-merge certification is made.

## Prior knowledge disclosed before execution

The shared-thread results 7571354119 and 7571743390 already state:
- the resolved unital balance r=2a and its carrier-only extension;
- the coherent stable-image bound that original-label loss is at least half carrier repair;
- a nine-dimensional coherent control which fixes the source image but changes the record;
- a three-level copied-label control and a smaller independent pure-qubit control;
- the full-rank ancillary bound r <= 2(M/m)a.

Those findings are known inputs to this audit, not fresh blind predictions. This audit will reproduce and independently verify them.

Paper analysis during contract preparation additionally identified the weak-quiet countercontrol U_w below, its failure to preserve the coherent source state and global pointer labels, and its second-use match probability 1/2. The global pointer-preservation obstruction under weak coherent quietness was also derived on paper. No new numerical scientific execution has occurred before this contract.

## Frozen mathematical objects

Use pointer-first H=C^3_R tensor C^3_C, dimension nine. Indices are 0,1,2 modulo three.

K_i=(I-|i><i|)/sqrt(2), V=sum_i |i> tensor K_i.
m_i=|i,i>; E=sum_i |m_i><m_i|; Q=I-E.
phi_i=(|i+1,i>+|i+2,i>)/sqrt(2).
t_i=(|i+1,i>-|i+2,i>)/sqrt(2).
S=VV†=sum_i |phi_i><phi_i|; T=Q-S=sum_i |t_i><t_i|.
psi_i=(|i,i+1>+|i,i+2>)/sqrt(2).
omega_i=(|i,i+1>-|i,i+2>)/sqrt(2).
R_i=|i><i| tensor I.

Coherent quiet family: V rho V† for every qutrit density rho, supported on S. Resolved quiet family: block-diagonal states with a definite or mixed recorded label i and carrier supported outside i. Its uniform faithful-on-Q member is Q/6, obtained by dephasing S/3 in the pointer basis. When a proof or control fixes all states supported on Q, state that stronger property.

Repair r_i = Tr[Q Phi(|m_i><m_i|)].
Historical-pointer loss d_i = 1-Tr[R_i Phi(|m_i><m_i|)].
Mean repair r=Tr[Q Phi(E/3)].
Mean quiet entry a=Tr[E Phi(Q/6)].

Three quiet requirements must not be conflated:
1. every quiet density matrix is unchanged;
2. the coherent uniform state S/3 is unchanged (equivalently USU†=S for unitary U);
3. only the initial coherent family remains in Q after one use, EUS=0.

Historical-pointer preservation is tested globally by commutation with each R_i, and separately on matched inputs. A positive control satisfying only the latter cannot be promoted to full provenance preservation.

## Primary analytical gates

A. Prove for all CPTP maps: 3r-6a = 3-Tr[E Phi(I)]. Deduce r=2a for unital maps and for carrier-only id tensor Psi even if Psi is nonunital. Exact quietness on Q/6 forbids repair on every matched basis input in these classes.

B. For closed unitary U with USU†=S prove d_i >= r_i/2, using T R_i T <= T/2. Thus perfect historical-label preservation forbids positive repair in the coherent stable-image case. Distinguish this from a ban on all channels.

C. If a unitary globally commutes with the pointer projectors and satisfies EUS=0, prove no repair, even under the weaker one-use quiet requirement.

D. Prove the two-Kraus open-dynamics countercontrol below fixes all Q-supported states and preserves the pointer while repairing matches. This rejects an overbroad all-CPTP impossibility.

E. Prove sufficiency of one independently prepared pure qubit for a joint closed-unitary realization, and minimal ancillary dimension two within this independent-ancilla class, since dimension one reduces to A.

F. For independent full-rank ancillary tau with extreme eigenvalues m>0 and M, prove r <= 2(M/m)a for every joint unitary. Exact quietness therefore forbids positive repair in this class, regardless of ancillary dimension. Do not apply the bound at m=0 or to initially correlated environments.

## Frozen constructive controls

1. Coherent stable-image closed control:
U_c=I-sum_i |m_i-t_(i+1)><m_i-t_(i+1)|.
Test unitary, U_c S=S, r_i=1, d_i=1/2, and a=1/2. Its cyclic pairing is supplied and need not respect every label permutation.

2. Weak one-use quiet control:
U_w=sum_i (|psi_i><m_i|+|omega_i><phi_i|+|m_i><t_i|).
Test unitary, E U_w S=0, U_w E U_w† supported in Q, r_i=1, d_i=0 on matched inputs, but U_w S U_w† != S and [U_w,R_i] !=0. Test second-use entry Tr[E U_w^2 (S/3) (U_w†)^2]=1/2. This control must be rejected as satisfying exact state preservation, global record preservation, or persistent quietness.

3. Open-channel control:
J=sum_i |psi_i><m_i|.
For g in {0,1/2,1}, use K0=Q+sqrt(1-g)E and K1=sqrt(g)J.
Verify TP, all-Q-state fixation, global pointer preservation, r=g, a=0, d_i=0; for g>0 verify nonunitality.

4. Independent qubit control:
A=J tensor |1><0|, M=A†A, N=AA†.
U_g=I+(sqrt(1-g)-1)(M+N)+sqrt(g)(A-A†).
For initial ancilla tau_p=diag(p,1-p), p in {1/2,3/4,9/10,1}, and g in {0,1/2,1}, test all twelve cases:
r=p*g, a=(1-p)*g/2, global pointer preservation.
For p=1 verify fixation of every quiet state with blank |0>, and reduced channel identity with control3.
For p<1,g>0 verify saturation r=2[p/(1-p)]a.
For p=1/2 confirm restored unital balance r=2a.
For p=1,g=1, apply the same unitary twice to each matched basis input with its original blank: verify the first use occupies ancilla |1> and the second returns to the matched carrier and blank |0>. No fresh blank or reset is inferred.

5. Covariance controls:
For all six simultaneous coordinate permutations, verify the J channel and U_g transform/commute as specified with the ancilla unchanged. Do not require the two deliberately oriented coherent controls to have full permutation symmetry.

## Source gates and finite scope

Production imports the original coordinate instrument and isometry constructor from exact source bytes. Pinned blobs:
record_dilation.py 2b722dc944b0c36361265fcdc6e37bc2d841067b;
relative_commutant.py f5854faba4e3405e93fed928995ecdb2806d20bc;
atomic_actualization.py 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c.
Only record_dilation.py is required computationally; the others and MINIMAL_RECORD_DILATION.md provide inspected source context.

The independent verifier must reconstruct E,Q,S,T and the channels directly with exact matrix units and radicals, without importing production constructors.

The finite numerical universe is exactly the three matched inputs; the defined projector/operator identities covering all quiet states; the twelve (p,g) ancillary cases; the three open-channel strengths; and six simultaneous permutations. No random search or extra parameter sweep. Float tolerance 2e-12; exact checks use symbolic equality. General claims require the stated proofs, not finite sampling.

Rejecting controls must catch: using the coherent S/3 in place of the resolved Q/6; falsely treating U_w as state-preserving or permanently quiet; calling the open channel unital; treating a full-rank mixed ancilla as a pure blank; corrupted source identity; and Python -O. Preserve actual gate failures and distinguish staging issues from scientific failures.

## Deliverables and stopping rule

Publish CONTRACT, proof/results/source audit, reproducible production and independent exact verifier, machine-readable outputs, execution logs, requirements, review and a checksum manifest in a draft PR and notify shared thread111. Check publication bytes.

Stop after the exact proofs, frozen domain, rejecting controls, independent scoped review and publication readback pass. Do not expand testing except to resolve a concrete failure. Keep any full inherited-stack GitHub CI, Actions/Gemini review, merge and post-merge closure that was not completed explicitly pending. No CLOSED/CERTIFIED label.

Success answers capacity and operational-resource questions within the named classes. It does not select a positive coupling strength, create a physical ancilla, derive an autonomous launch, or establish an emission rate.
