# Fixed coherent consumer: exact full joint response without a writer-phase parameter

December 11, 2026 (Arizona). Retrospective bounded diagnostic, stacked on draft PR278 at 9b03fb0d0760eb13126cebf3476a18739bf5ebe1. No prospective registration, external acceptance, Actions run or physical activation claimed. Native binding remains NOT_DERIVED.

## 1. The full response admits a phase-independent fixed channel

Use original record-first V|j>=r_j tensor |j>, r_j=sum_(i!=j)|i>/sqrt(2), with the given qutrit record/carrier split and corresponding coordinate rays. Pin: 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, record_dilation.py blob 2b722dc944b0c36361265fcdc6e37bc2d841067b and atomic_actualization.py blob 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c. Let Q be the six-coordinate exclusion domain. For each i let F_i project onto the two orientations of the unordered pair excluding i. Let R_i=Q(|i><i| tensor I)Q, the two orientations with record i. Both families partition Q into three orthogonal rank-two projections. Write F(X)=sum_i F_i X F_i and R(X)=sum_i R_i X R_i.

Allow ANY diagonal unitary D on the record, and ANY logical density H (not just the compensated phases of PR278). Put V_D=(D tensor I)V, S_D=V_D V_D*, Y_D=V_D H V_D*. The complete supplied sharp guard G_D(X)=S_D X S_D+(I-S_D) X(I-S_D). On Q it is the equal mixture of identity and conjugation by J_D=2S_D-Q.

**Exact identity:**

J_D F(Y_D) J_D = R(Y_D),
G_D(F(Y_D)) = (F(Y_D)+R(Y_D))/2 = C(Y_D).

Proof: for a fixed carrier j, J=2VV*-Q swaps the two allowed record coordinates; the D-conjugated J_D makes the corresponding phase-transported swap. F retains the diagonal entries H_jj/2 and, for distinct carriers j,k, the exchanged record entry (k,j) to (j,k), of value H_jk D_k conjugate(D_j)/2. J_D carries it to the entry (l,j) to (l,k), where l is the third label, with coefficient H_jk |D_l|²/2=H_jk/2. This is exactly the same-record entry retained by R. Both sides have the same diagonal; all other entries vanish. Thus the identity holds on every logical matrix unit and hence all H. The full joint output agrees, not only a selected readout or carrier marginal. The carrier is (H+3 diag H)/4. This is a special qutrit geometry identity; no general dimension claim.

C is a fixed CPTP map on Q, Kraus operators F_i/sqrt(2), R_i/sqrt(2); it uses no numerical writer phase, H estimate, tomography or writer-specific guard selection. Its Q-domain Schur coefficient matrix has eigenvalues 2, 3/2 (twice), 1/2 (twice), 0, hence Choi rank five. This is the rank of this particular map on arbitrary Q inputs, not a proven minimal Genesis Pin resource.

## 2. Direct same-object continuation from the calibrated coherent record

Use the coherent accepted isometry W=sum_i F_i tensor |i> from PR278, W*W=Q. It describes matching the two original coordinate-plane instruments while retaining all matching alternatives coherently. Raw acceptance probability is 1/4; the remaining 3/4 are not erased from the experiment's accounting. On L_D=W Y_D W*, define fixed Kraus operators A_i=F_i W*/sqrt(2), B_i=R_i W*/sqrt(2). Their effects sum to WW*, identity on the six-dimensional encoded domain, and their outputs stay in Q. Thus the normalized accepted object admits a deterministic fixed same-object CPTP continuation, reproducing G_D(F(Y_D)) in full, without a writer phase parameter. Extend to the full 27-dimensional input if desired by mapping the orthogonal complement of WW* to Q/6; the exact checker includes 126 explicit complementary Kraus matrices. That completion is arbitrary, not an inherited physical rule.

The formula W* is a mathematical decoding convenience: the six A_i,B_i directly implement the requested output without first returning a full recovered Y_D or reconstructing history. The retained state and the fixed partition/encoding relation are the resources. This differs from PR273's universal exact programming of a sharp guard on an independent arbitrary probe: here the target is a specified continuation on the SAME previously prepared state, and the output contract is the coarse matched guard response, not the full family of guards on unrelated inputs. It does not reproduce the individually resolved matching-event response of PR278.

A full history is not necessary for this one declared response: distinct D with H=I/3 give distinct intact writer states but the same C(Y_D)=Q/6. No minimal information bound or new physical axiom claimed.

## 3. Refusals and controls

(a) **Calibrated access remains essential.** PR278 comments 7612797146 and 7614065659 distinguish an untracked relative pointer offset from passive re-description. In the compensated two-sign family H_+=I/3+(E_ab+E_ba)/6, H_-=D H_+ D* with D_a=-1, the coherent encoded minus state becomes exactly the plus state after the relative pointer sign (1 on a, -1 elsewhere). Both required full target matrices differ, with difference spectrum +1/12,-1/12, seven zeros. No fixed channel on that collided input can meet both. Their trace distance is 1/12, so worst-case trace-distance error is at least 1/24; the midpoint attains it for this pair. The midpoint is (F(Y_+)+Q/6)/2, NOT F(Y_+). On the receiver plus read the gap is 1/12 and minimax absolute error 1/24. No contradiction to earlier offset no-go: fixed calibrated W is supplied and must be physically bound to the live object. Transporting all bases together is harmless.

(b) **Probe-only processing is insufficient.** A pointer-only success effect followed by discarding the pointer scales every entry within one F_i block by the same diagonal coefficient of the effect. The full C target instead preserves both orientation populations but halves their exchange coherence. For the supplied nonzero-coherence arm, even positive state-dependent success probability cannot satisfy both requirements with a pointer-only effect and no system operation. Unconditional trace-preserving pointer-only processing leaves the system marginal unchanged. A joint action or an active system correction is needed; this construction supplies it. No physical activation follows.

(c) **Quiet family and event resolution.** The e=0 coarse matched state remains Q/6 under the requested guard response. However C does not preserve all intact writer states: for a pure writer basis ray it generates T_D=Q-S_D weight 1/2. It must not replace G_D acting directly on the intact quiet family. The original guard itself still fixes that family. Coarse coherent matching is not simultaneously a definite classical matching label. The accepted operation, supplied joint decoder, equal Kraus weights and all branch handling remain explicit. Neither a probability read nor a fixed map specifies when it occurs.

## 4. Original source execution and remaining obligation

Fetched the pinned originals record_dilation.py and atomic_actualization.py, verified both Git blob SHA-1s from exact local bytes and executed unchanged original coordinate_plane_instrument, isometry_from_kraus, record_projectors, instrument_channel, minimal_face_path and apply_branch in replay_original.py. The comparison uses the original guard as reference and the original channel evaluator on a supplied partition Kraus tuple after a supplied W* decoding. This is actual execution of original helpers, NOT an inherited caller constructing the continuation. The original instrument_channel initializes with zeros_like(rho), so do not claim it directly supports the 27-to-9 rectangular Kraus tuple; replay uses apply_branch(W*,live) then the 9D channel. The exact proof supplies a valid full CPTP extension separately.

Source inspection: phase_sync_resource.py blob 4e131351eec248d34eacc06775b7a7dd5cb8c64c provides Bargmann invariants, supplied holonomies and defects; carrier_succession.py blob cb16883e459987cd47a10f3f36f1d896e5f70883 provides spectral pinch(v,x) with supplied operator and state. Neither inspected routine supplies the actual W-bound decoder or its call. The latest PR274 comment 7616807862 reports opposite accepted losses at identical mapped boundaries in the original M8 staging path but no live compulsory repair at the same cap. This reinforces the distinction between a conditional valid response and its actual native activation. No new M8 replay or independent certification of agent comments claimed here.

**Next obligation:** find an inherited producer that retains the calibrated coherent W relation and an original caller that constructs/adopts the two-partition response from that retained object without the audit harness supplying the connection. The writer-specific guard reference is no longer necessary for this declared same-object response; the partition/encoding access, physical initiation, actual occurrence and output adoption are unresolved. Search for a live consumer rather than another mathematical constructor. Native binding NOT_DERIVED.

## 5. Reproduction

Python + SymPy 1.14.0: python check.py. Numerical original-function replay requires NumPy and exact pinned copies of record_dilation.py and atomic_actualization.py next to replay_original.py (links: https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization). Script checks both source hashes before any scientific calls.

Observed:
- PASS 818 exact assertions; 144 writer matrix units; 36 encoded matrix units; 6 sign collision orientations; full output trace distance 1/12; minimax 1/24.
- PASS 2 source hashes; 290 numerical matrix comparisons; max abs error 2.22e-16; original functions, supplied composition.

An initial checker run failed on an incorrect hypothesized equality of the sign-target midpoint with F(Y_+). Replacing that equality with the derived midpoint (F(Y_+)+Q/6)/2 resolved the failure; no domain or target was changed. Subsequent additional rank and probe-only refusal checks passed. Exact checker covers 16 independent fourth-root record-phase presentations and all nine logical units, not every possible D numerically; generality follows from the analytical identity. No external or same-lineage independent review claimed. 
