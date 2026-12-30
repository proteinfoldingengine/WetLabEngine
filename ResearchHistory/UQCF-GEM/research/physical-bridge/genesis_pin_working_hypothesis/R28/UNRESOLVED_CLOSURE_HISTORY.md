# Unresolved closure history certifies a silent-sector departure without a second preparation

**21 December 2026 · F16 / proposed Q02-R28-UNRESOLVED-CLOSURE-HISTORY · exact conditional theorem and source/caller limitation.** [Exact-check scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/e8fdfd39c236c6967de35744968cced4268ba86c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNRESOLVED_CLOSURE_HISTORY_SCOPE.md). [Ref219](https://github.com/proteinfoldingengine/WetLabEngine/blob/5609611a28e5ecd1cc46e1bc9b11d584914590dc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CLOSURE_SUCCESS_COMPARATOR.md) required a common map, precursor silence and a retest on a separately resolved closure image. Instead inspect the preexisting unresolved non-hit recurrence. No claim of novelty for Heisenberg duality, operator tomography or positivity.

## 1. Supplied model and actual call-site limits

Use standard finite QM on the archived qutrit carrier z,x,u; P0=I-[z], P1=I-[(z+x)/sqrt(2)], P2=I-[(z+x+u)/sqrt(3)], [v]=vv†. These projectors, stopped order and labels are supplied by the source. The five legs K0=I-P0, K1=(I-P1)P0, K2=(I-P2)P1P0, K3=(I-P0)P2P1P0, K4=P0P2P1P0 form a complete instrument. On x,u, C=K4†K4=[[1/4,-1/6],[-1/6,5/9]], G=K2†K2=[u]/3. Define the actual unnormalized not-G-hit CP map N(rho)=sum_{i != 2} Ki rho Ki†. Trace loss equals Tr(G rho); the full five-leg isometry W=sum_i |i>⊗Ki preserves the entire input, including references, when its outputs are globally retained. The unresolved mixture traces/ignores records, and exclusion of the G leg is supplied, not an inferred native action or new exchange.

[Archived receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), function first_hit_history, for sixteen iterations actually computes born=weights(still) (all five scalar masses), checks born[2], accumulates that value, and updates still=sum(act(k,still) for i,k in enumerate(legs) if i!=2). Thus born[4] is already calculated on each unnormalized still, not persisted, compared or independently consumed as a closure-only record. The program's actual history arguments are old(act(mixer,post)) for named supplied routes and unread outputs; it does not assert a history call on the raw paired success d=(x+u)/sqrt(2) from [joint.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/joint.py). Nor does it establish a physical no-hit operation. Its existing G-depth check uses N†(G)=4G/9; the following result uses only the C masses algebraically, but **still supplies the existing G-conditioned recurrence**. It is not a G-free instrument.

## 2. One existing type of scalar after the unresolved continuation

Let rho be any normalized positive old carrier, and c_j=Tr(C N^j(rho)), including all survivor weights rather than renormalizing. The pulled-back effects E_j=(N†)^j(C), with all z entries zero, are exactly:

    E0 = [[1/4,-1/6],[-1/6,5/9]]
    E1 = [[1/8,-7/72],[-7/72,113/324]]
    E2 = [[1/16,-23/432],[-23/432,1237/5832]]

For each silent rho (Tr G rho=0), positivity forces the entire u row and column zero. Hence c_1=rho_xx/8<=1/8. Every value in [0,1/8] is realized by a silent trace-one mixture q[x]+(1-q)[z] with c_1=q/8. Such a state can be the local marginal of a globally preserving isometric output, and a pure silent superposition realizes the same interval by a reversible unitary on d.

For d the successive exact values are (17/72,181/1296,1961/23328). The initial closure mass 17/72 does not exclude silence (<=1/4), but c_1=181/1296>1/8. **If this single unnormalized scalar is retained on an arbitrary hypothetical normalized output rho, its G response must be positive.** No common map across different preparations, precursor silence, resolved B-success branch or extra carrier is required. This replaces the virtual comparator with one existing type of history calculation; it does not derive equality or actual use of that value.

Sharp quantitative result: let t=rho_uu. Because rho_xx<=1-t and |rho_xu|<=sqrt(t(1-t)),

    c_1 <= (1-t)/8 + 113t/324 + (7/36)sqrt(t(1-t)).
    c_1 - 1/8 = 19/1296 = g   (for the archived d reading).

Set a=145/648, b=7/36. At 0<=t<361/73802, g-at>0 and

    (g-at)^2-b^2 t(1-t)=(2t-1)(73802t-361)/1679616>0.

This contradicts the inequality. Thus p_G=Tr(G rho)>=361/221406. Equality is attained at H=(271x−19u)/sqrt(73802), where rho=[H]. An explicit real unitary sends d to H, (x−u)/sqrt(2) to (19x+271u)/sqrt(73802), and z to z; it preserves global information. If J=3/55 is separately retained, the weighted lower bound is 361/4059110. Identity on d gives p_G=1/6. The reversible u,z swap sends d into the silent sector and produces c1=1/16, demonstrating that global preservation alone does not retain c1. Removing the history-equality premise admits that silent alternative. Removing the continuation (using only c0) admits a silent state with x-population 17/18 and c0=17/72. Arbitrary complex phases and z coherences are included in the positivity argument. No lower bound on actual occurrence follows from a possible equality.

## 3. The first three unnormalized C masses recover G exactly

Direct matrix comparison gives the operator identity

    G = (162/41)(E0 − 5 E1 + 6 E2).
    p_G = (162/41)(c0 − 5 c1 + 6 c2).

All complex density matrices obey this; the G probability is reconstructed from three closure-history masses on the same supplied unresolved recurrence, not from its numeric G outputs. Since the coefficient identity holds for operators, the linear rule also holds on subnormalized blocks (and scales with J), and is invariant under simultaneous basis change of state and instrument. It is not a new single positive readout, does not preserve a phase unavailable to E0,E1,E2, and does not eliminate the supplied no-hit leg selection or repeated calculations.

The first two masses are insufficient to determine G even at the original d values. In z,x,u order let

    D = [[−59/69,0,0],[0,32/69,1],[0,1,9/23]]
    rho_alt = [d] − D/10.

D has trace zero, Tr(E0 D)=Tr(E1 D)=0, and rho_alt is positive (positive z diagonal, positive x/u diagonals and 2×2 determinant). It gives c0=17/72, c1=181/1296, but p_G=53/345 rather than 1/6; c2=224039/2682720. This establishes minimality among the first consecutive prefixes for exact G reconstruction, not among all imaginable scalar linear combinations or sampling depths. Mere positivity certification already needs only the one c1 above threshold.

## 4. Reproducibility and next falsifier

[Verifier](verify_unresolved_closure_history.py) · [replay](UNRESOLVED_CLOSURE_HISTORY_REPLAY.json). Python 3.12.16, SymPy 1.14.0, assertion-enabled, 140 exact equality/inequality checks, two byte-identical 357-byte outputs SHA256 a7e8bac1d09855f48dac43a8fc064270a960aaee381907e43d96927b176931d6. Controls compare Heisenberg effects with direct Kraus computation, completeness/trace balance, first-hit law, silent interval, complex and mixed states, simultaneous complex basis permutation, reversible sharp and silent maps, two-reading ambiguity. No random sampling; author checks, not independent review.

**Classification:** conditional finite-QM exact bound and linear reconstruction; source audit discovers a preexisting calculation type that does not need a resolved B-success preparation, not an independent physical retention law. The original recurrence explicitly prescribes exclusion of leg 2 and its repetition, and the original first-hit receiver uses selected routes and G weights, not independently retained closure history. The next decisive test is an actual already-established occurrence in which the non-G continuation is internally supplied and its unnormalized C mass is forced or independently used; check source callers and counterexamples, not insert a repetition or retention assumption. Falsifiers: a PSD normalized output with c1=181/1296 but G<361/221406, failure of the operator reconstruction, or contradiction of the stated source audit. No empirical occurrence, native trigger, new adoption, or C3 work; independent review pending at freeze.
