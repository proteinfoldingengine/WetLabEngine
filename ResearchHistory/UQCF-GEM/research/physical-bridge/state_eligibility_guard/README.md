# State-only participation guard: exact no-go and optimal heralded frontier

December 13, 2026. Continuation of Aaron's approved first-record exclusion objective, previous evidence 7b2da4f56985a142cb833be9e7b706a5900a5ae4, and thread entries 7681445354 / 7681454836. Author research; native bridge NOT_DERIVED.

## Scope and source

Inspect event_commutant_handoff.py at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, blob 69d7dda4c9807cb82458e47257eb152f951479e3. Its global_writer accepts an explicit target. This experiment uses its equations, independently reconstructed in NumPy, not a byte-verified import or native caller. Consider two record blocks plus the active sector (dimension 6). Let E embed the active qubit, H=W0 E after a first write into block 0, T=W1 H after a subsequent write into block 1. W0 and W1 are the original target-dependent writer matrices. The fixed desired first target and next target are supplied for the diagnostic; no target-selection rule inferred.

The original 4x4 local writer has active-to-record block M=[[1/2,-1/3],[0,2/3]] and active-to-active block D=Q sqrt(P), where Q=M(M†M)^(-1/2)=[[7,-2],[2,7]]/sqrt(53), P=I-M†M. Thus E†H=D and H†T=G=I-P+P D. The pre- and post-write code subspaces have zero intersection (M is invertible), but are nonorthogonal. No history register, phase index or state-dependent choice of a map is granted.

## 1. Exact deterministic guard obstruction

For isometric embeddings E,H and desired output embeddings A,B, one fixed CPTP map can implement E rho E† -> A rho A† and H rho H† -> B rho B† for ALL logical states rho iff E†H=c A†B for a scalar |c|<=1. To see necessity, Stinespring gives V E psi=A psi tensor e and V H psi=B psi tensor f with fixed environment states e,f; purity and linearity on logical superpositions enforce independence of the logical input. Isometry of V yields the cross-Gram identity, c=<e|f>. For sufficiency choose those environment vectors, use equality of the combined Gram matrices to define an isometry on the joint span, then extend into a sufficiently large output environment. This is an application of standard quantum state transformation Gram conditions, not a novelty claim (Chefles, Jozsa, Winter, arXiv:quant-ph/0307227).

(a) Fresh-write/used-idle requires A=B=H. It demands D=c I, impossible since the singular values of D are unequal.

(b) Fresh-write/used-next-target requires A=H,B=T. It demands D=c(I-P+P D). Since the eigenvalues of P are strictly less than 1, I-cP is invertible for |c|<=1. Hence D=c(I-cP)^(-1)(I-P) would be a function of Hermitian P, in particular normal. But the actual D is not normal: D†D=P and DD†=Q P Q† differ because P has distinct eigenvalues and the nontrivial real rotation Q does not commute with P. Therefore neither exact routing contract is a deterministic quantum channel on the represented joint state, even with an arbitrary fixed ancillary state and discarded environment. This does not prohibit approximate routing, heralded routing, additional occurrence-correlated physical systems, or a different interaction law.

## 2. Optimal error-free heralded guard

Put X=[E H] and Y=X^+; X has full column rank. Let p_f,p_o be state-independent successful probabilities of two distinct error-free outcomes, each preserving the corresponding unknown logical qubit (including any reference) and sending it into the desired output embedding. Each successful fresh Kraus kills H, and each successful occupied Kraus kills E. Their aggregate effect on coefficient space is diag(p_f I,p_o I), so trace nonincrease requires
  Gram(X)-diag(p_f I,p_o I) >= 0,
equivalently
  (1-p_f)(1-p_o)>=||D||^2,  0<=p_f,p_o<=1.
Sufficiency: use successful Kraus sqrt(p_f) A Y_first and sqrt(p_o) B Y_last. Complete them with the positive square root of the remaining effect. The complement of span(X) can be assigned to failure. This realizes the entire tradeoff with no false successes and exact output qubit on success. Inconclusive outcomes need not preserve the state. The same minimum-probability bound applies if both success probabilities are at least p uniformly.

The two squared singular values of M are l±=(29±sqrt(265))/72. Thus ||D||=sqrt(1-l_minus)=0.907368146191835. One-sided maximal guaranteed success l_minus=0.17668304727639297; equal two-sided maximal success 1-||D||=0.09263185380816508. The POVM complements of the other code support give the same one-sided worst-case bound; a filter makes success uniform while preserving the logical state. The authored instrument, its result readout and invocation are supplied, not native.

## 3. Required independent provenance marker

Suppose an additional independent pure marker has state f0 on the fresh code and f1 on the used code, independent of the unknown logical state. Then the input cross Gram becomes <f0|f1>D. The same CPTP condition demands <f0|f1>D=c G (or c I for idle). The nonproportionality above forces <f0|f1>=0. Orthogonal markers suffice for this single-call routing by the controlled W0/W1 operation. This does not create, update or protect the marker. For mixed markers, the same necessary orthogonal-support result follows by decomposing into pure components: desired pure output for every logical pure input requires exact action for every vector in each supported marker code. Nonorthogonal support supplies a pair contradicting the pure-marker condition. The conclusion is about an independent marker, not every possible correlated encoding or change of physical law.

For pure markers with overlap magnitude alpha the same heralded Gram argument gives symmetric p_max(alpha)=1-alpha||D||, and asymmetric tradeoff (1-p_f)(1-p_o)>=alpha^2 ||D||^2. At alpha=0 the input codes are orthogonal and controlled deterministic routing is possible; at alpha=1 the state-only bounds return. The marker is an explicit resource in this test. No physical postulate about an intrinsic classical record is being assumed or derived.

## 4. Evidence and next test

Executed audit.py with NumPy, seed 20261213. 2107 comparison assertions, 256 random complex logical/reference tests, maximum residual 1.9984014443252818e-15, six marker overlaps, eleven asymmetric frontier controls. Two final executions produced byte-identical JSON. Audit SHA256 a75cf9c333c74eaae96f0eaba404d3f262eac19d03245a5c3f5698812a532a85; result SHA256 efb5584bad2b733db0cee09e8a92f03e4ebb652a0cdb05c724ccc657526c34b8. Initial positive-control construction used a one-dimensional Kronecker operand and failed with an 8x8 versus 4x4 Gram shape mismatch; changed that assembly to explicit vertical stacking before the successful final runs. No numerical results taken from failed run. Analytic no-go is independent of numerical tolerances. Reconstructs pinned matrices; not original runtime import, end-to-end native chain, independent review or CI.

Next target: search whether an inherited occurrence already generates an orthogonal provenance-bearing physical sector independent of the logical state, then test whether an existing interaction consumes that sector before target selection and preserves the relevant exclusion. A supplied tag, flag update, measurement decision or scheduler does not count. Compare actual first-write/used states, marker-blind control, coherent recontact, and legitimate quiet histories. Native bridge NOT_DERIVED; no thesis revision, merge, new PR or Gemini retry. Independent review remains pending.
