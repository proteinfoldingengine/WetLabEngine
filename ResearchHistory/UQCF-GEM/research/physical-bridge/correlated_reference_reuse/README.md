# Reusable correlated reference under repeated focused weak occurrences

December 14, 2026 (America/Phoenix). Aaron's requested investigation: can an occurrence establish a usable relational reference without consuming the relationship requiring it? Conditional positive result for the shared-coordinate focused family; native bridge NOT_DERIVED.

## Source and assumptions

Use the actual raw pre-transport pair in [single_occurrence_reference/upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py) and the [fixed relational reflection](https://github.com/proteinfoldingengine/WetLabEngine/blob/3340334c0fea01a95add11ef1908417e234a1865/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/relational.md). The latter is an authored three-factor operation, not a discovered native caller. Use common coordinate chart i,j,d, n=(i+j+d)/sqrt(3), earlier carrier C, weak-updated pointer B, token T. The initial B,C columns are i tensor n and j tensor d. The actual raw coefficient matrix from the normalized compression of I-|chi><chi|, chi=(sqrt(3),sqrt(2),sqrt(6))/sqrt(11), is C0=[[9,-sqrt(12)],[-sqrt(12),5]]/14. The off-diagonal of the reduced B is then -2/14. The relational.md source description lists a different off-diagonal (-6); this should be corrected for the raw source. Its columnwise operator identity is independent of the density on the columns. The present replay uses C0 derived in correlated_support_address and pinned upstream, and does not claim reproduction of that other mixed-state marginal calculation.

For each selected ray q in span(i,d), K=(I+P_q)/sqrt(2), and the pinned normalized weak token v_q=op((2P_q-I/3)/sqrt(3)). The shared record/operator coordinate identification, the coordinate-family restriction, the occurrence, coherent C custody, the new token emission and joint contact are supplied. The source originally traces the factors for its outputs. No claim of deriving these from information alone or of a generic all-ray result.

## 1. Exact reference preservation and reuse on an invariant family

For each chart axis k define the original exchange line g_k=(op(|a><k|) tensor b - op(|b><k|) tensor a)/sqrt(2), where a,b are the remaining axes. Let G_k=|g_k><g_k| on T,B. The fixed joint projector and reflection are

    H=sum_k G_k tensor (I_C-P_k),
    R=I-2H.

Define L=span(i,d) on B and the five-dimensional subspace

    M=(L tensor span(n)) + (C^3_B tensor span(d)).

This contains the actual two-column prior. For every q in L, let W_q=v_q tensor K_q tensor I_C. On the first summand of M the token has off-diagonal matrix units only between i,d, and B lies in L after K_q. All G_k annihilate this summand. On the second summand, C=d, G_d is suppressed by its carrier control and G_j has zero token amplitude. Thus

    R W_q|_M = [(I_TB-2G_i) tensor I_C] W_q|_M.

The same equality holds for exp(-i phi H) versus exp(-i phi G_i) tensor I_C because the projectors act identically on W_q M and commute. No read of C or conditional choice of pulse based on a measured label is needed. It holds on coherent superpositions and with external references. Since the addressed operation acts only on T,B, the entire reduced state of C is unchanged by the contact, not just its coordinate populations. The same is true of C with any untouched reference system. Correlations between C and B,T can change; this is not universal catalytic preservation of the joint state.

Furthermore R W_q M is contained in T tensor M. The first summand keeps B in L; the second retains C=d. Hence tracing out T after the exchange leaves B,C supported in M. By induction the same fixed contact works for arbitrarily many supplied selected weak occurrences with rays in L, even with different rays in that plane at each occurrence. The original C is reused, with no independent copies or replacement of C, and no need to retain the previous token. This is a restricted-family coherent reuse theorem, not universal programmable implementation on arbitrary states or unknown frames. The conditional weak update itself can steer C; the proof of exact C preservation concerns each exchange, not necessarily the normalized entire weak-plus-exchange sequence.

## 2. The active resource still diminishes

Let t=|<i|q>|^2, and let m_j be the unnormalized B population along j before the weak event, carried only with C=d in M. The weak branch scales this population by 1/2. The fresh token has squared amplitude 4t(1-t)/3 on op(|d><i|) and zero on op(|j><i|). The addressed full reflection swaps the populated component into B=d, leaving no reverse incoming amplitude. After tracing the token,

    m_j(next)= (1/2)(1-4t(1-t)/3) m_j,
    extra d population versus no exchange = (2/3)t(1-t) m_j.

These are unnormalized weights for a selected ray density, not unconditional event probabilities. For a supplied equal-amplitude focus t=1/2, the j mass decreases by a factor 1/3 per selected event. Conditional gain at each step is the extra unnormalized d mass divided by the cumulative ray density. The effect fades along this tested sequence even though the reference survives each exchange. There is no demonstration that the relation undergoing transformation is unchanged, or that the occurrence creates a fresh active resource. A reference can persist while the capacity of the active branch is depleted.

Original focused example (same ray supplied at each step; all output token states traced after exchange):
step 1, incremental conditional d gain 0.06060606060606052;
step 2, 0.013227513227513197;
step 3, 0.0023767082590612;
step 4, 0.00040363676727313736.
Cumulative densities may exceed one because these are densities of continuous selected outcomes, not discrete probabilities. This is not an all-Haar-outcome renewal claim.

## 3. Reproduction and next target

Run OPENBLAS_NUM_THREADS=1 python replay.py with NumPy. Reconstructed equations, not unchanged stock import. Tested six coordinate permutations, eight complex focused rays per permutation, four successive uses per ray, exact amplitude identity on M, reference marginal preservation at each contact, output support invariance and the population recurrence. 866 checks; max residual 1.9987843588842664e-15. The analytic invariant-subspace argument establishes the extension to varying rays within L, whereas the replay repeats the same selected ray within each test.

Next investigate whether the original history generates the active branch again or changes the reference in a way that enables an additional distinct interaction, without independently supplying fresh contact, direction, or state. Distinguish reference reuse, response-resource depletion, conditional weak steering and actual renewal. Seek a native caller of the three-factor contact before the source reductions. Physical initiation, choice of interaction, universal frame-covariant access and renewal remain NOT_DERIVED. No thesis promotion or merge.
