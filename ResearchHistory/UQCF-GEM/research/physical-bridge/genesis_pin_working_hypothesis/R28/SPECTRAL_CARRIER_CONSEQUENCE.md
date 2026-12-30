# A single-state spectral relation enforces a carrier change in the inherited focus

F16 / Q02-R28-SPECTRAL-CARRIER-CONSEQUENCE · proposed conditional exact finite-dimensional QM, no independent review yet.
[Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/c5501883f93cdfb9fa43adfbafaf75e6d5c02d0a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SPECTRAL_CARRIER_CONSEQUENCE_SCOPE.md) · [original caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py) · [original derivation and source controls](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/README.md) · [original projectors](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py) · [exact verifier](verify_spectral_carrier_consequence.py) · [replay](SPECTRAL_CARRIER_CONSEQUENCE_REPLAY.txt).

## 1. Question and premises

Can the *individual* stored states of an existing conditional model force a distinction on the old carrier without a pair-discrimination or all-input recovery contract, without nominating its silent direction, and without choosing an extra quantum operation? Keep the archived pointer P and old carrier C tensor split (not derived). Compare the normalized selected joint state and its pointer marginal at the two stages actually constructed by the original caller: selected loss plane before the stipulated weak event and the selected focus q=(x+z)/sqrt(2) afterward. The call, strength, selection, prior and meaning of these stages are already supplied by that software, not inferred by this test. Analyze the original and altered mixed priors and settled control separately. Only the nonzero spectra of the two individual joint states and their pointer marginals will be needed for the central conclusion. No two-preparation discriminating effect, common channel across arbitrary inputs, joint recovery, pure output, fixed carrier dimension, or reference alignment is supplied for the bound.

## 2. General single-state spectral bounds

Let R be any density matrix on P tensor C, D=Tr_C R and F=Tr_P R. Let mu and d be the respective lists of eigenvalues of R and D, in decreasing order, padded with zeros to the same length. Write a=mu_1 and b=d_1. The carrier's basis-independent non-pure weight is j=1-lambda_max(F); this is the minimum over unit rays z of J_z=Tr[(I_P tensor (I_C-[z]))R]. This is a mathematical population outside the most occupied ray, not a rate, a physical response or a chosen direction.

For any ray z let B=(I_P tensor <z|) R (I_P tensor |z>) be the positive compression to that ray. It has trace 1-J_z. The other carrier diagonal blocks are positive, so B<=D. The min-max principle for Hermitian compression and operator order gives each decreasing eigenvalue beta_i(B)<=min(mu_i,d_i). Sum:

    J_z >= 1 - sum_i min(mu_i,d_i) = (1/2) sum_i |mu_i-d_i|.

Minimizing over z proves j >= TV(mu,d), a distance between two *spectra*, not between two quantum preparations. This bound needs no chosen ray. In particular for rank-two spectra it is |a-b|. An upper bound follows from R=a|psi><psi|+R_perp, with R_perp>=0 and trace 1-a (choose any unit top eigenvector including a degenerate case). The two marginals of |psi><psi| have the same largest eigenvalue k by Schmidt decomposition. Therefore both b and lambda_max(F) lie in [ak,ak+1-a] because each residual marginal is positive of norm at most its trace. Hence |b-lambda_max(F)|<=1-a and

    TV(mu,d) <= j <= min(1, 2-a-b).

This is not a general sharp upper bound; both bounds are sharp for the specific rank-two spectra below, even with a two-dimensional carrier. Approximate largest eigenvalues: the gap between a lower a-b at one stage and 2-a-b at another is reduced by at most the sum of the four absolute eigenvalue errors. The result is invariant to separate basis changes, coordinate permutations and unused dimensions. If a physical tensor split is not independently warranted the conclusion is relative to the supplied split. The entire mathematical claim is about simultaneous normalized densities; no dynamics premise.

For two rank-two spectra with a>=b, choose a two-by-two pointer eigenbasis and a two-by-two carrier basis z,x. Given a+b>=1, let

    v=sqrt(A)|1,z>+sqrt(a-A)|2,x>,
    w=sqrt(B)|2,z>+sqrt(1-a-B)|1,x>,
    A=(1-j+b-(1-a))/2, B=(1-j-b+(1-a))/2.

When A,B,a-A,1-a-B>=0, R=vv^dagger+ww^dagger has eigenvalues a,1-a because v,w are orthogonal, pointer diag(b,1-b), and carrier diag(1-j,j). At j=a-b and j=2-a-b these constraints hold for the archived altered case (both j<=1/2); the exact witnesses attain each endpoint. Rotate only the pointer to match any specified pointer density with that spectrum. These alternatives are independent static completions, not a proof they are generated by one common channel.

## 3. Exact source reconstruction

In the original selected pointer coordinates x,u, the normalized raw joint blocks are those of the two orthogonal vectors |x,t2>, |u,z> with t2=(z+x+u)/sqrt(3). Let B denote their two-by-two covariance. The pointer off-diagonal is multiplied by h=<z|t2>=1/sqrt(3). The original unwhitened coordinates and whitening in upstream.py give encoding*encoding^dagger=I-[n], n=(sqrt(3),sqrt(2),sqrt(6))/sqrt(11). Projecting to x,u and normalizing the maximally mixed original logical input therefore gives B0=[[9,-sqrt(12)],[-sqrt(12),5]]/14. The altered logical input is explicitly constructed by inverting the bottom two rows and dividing the target off-diagonal by h, giving B1=[[9,-6],[-6,5]]/14. Both are positive definite. The original preparation probability 7/11 and altered preparation probability 7/(15-4sqrt(3)) follow from the selected encoding's Gram matrix (same as the archived derivation). Settled case attaches z to both columns and uses B0.

The pinned original README and caller's weak selector give K_q=(I+[q])/sqrt(2) at strength 1/2. Focus q=(z+x)/sqrt(2). On x,u, K_q^dagger K_q is diag(5/4,1/2). The two output pointer columns are orthogonal and both have positive norm. Normalize with d_q=55/56 in all three cases. Thus at focus the joint covariance is diag(sqrt(5)/2,1/sqrt(2)) B diag(sqrt(5)/2,1/sqrt(2))/d_q, and the marginal pointer off-diagonal again has factor h (or 1 for settled). This gives both spectra, even though the actual output pointer is a three-dimensional vector space or has an additional fixed token; pure factors add only zeros. The verifier also independently constructs the complete 9x9 joint density and each 3x3 marginal and checks characteristic polynomials and all formulas. These are exact reconstructions of already present source expressions, not a newly invoked weak operation.

| Named source | Stage | joint largest a | pointer largest b |
|---|---|---|---|
| raw original | before | 11/14 | (7+2sqrt(2))/14 |
| raw original | focus | (55+sqrt(1705))/110 | (55+sqrt(1385))/110 |
| raw altered | before | (7+2sqrt(10))/14 | 11/14 |
| raw altered | focus | (55+sqrt(2665))/110 | (55+sqrt(1705))/110 |
| settled | before | 11/14 | 11/14 |
| settled | focus | (55+sqrt(1705))/110 | (55+sqrt(1705))/110 |

For the *altered* raw input the carrier j is bounded before the focus below by L=(2sqrt(10)-4)/14, and after the focus above by U=1-(sqrt(2665)+sqrt(1705))/110.

    j_before - j_focus >= L-U > 1/100.

The last inequality has an exact rational certificate: sqrt(10)>3.1622, sqrt(2665)>51.623, sqrt(1705)>41.291 (square the lower bounds). Substituting them gives L-U>103/9625>1/100. No eigenbasis, prior pair or response projector is required. The maximum carrier eigenvalue necessarily increases. If the carrier is the same Hilbert space, trace distance between any independently admissible before and focus carrier densities is at least L-U by the variational characterization of a top eigenvalue and the trace-distance effect bound. The explicit two-dimensional construction attains j_before=L and j_focus=U separately with their largest carrier eigenvectors aligned, so this sharp gap is attainable for *independent static completions* on the same output spaces. No common physical transformation or global information loss is asserted by that attainment. This is a spectral consequence of the existing source's two normalized joint/pointer spectrum pairs, not a new causal rule.

## 4. Controls and limits

- In the actual raw construction the carrier tag weights change from (9/14,5/14) to (9/11,2/11) for *both* priors. Its non-pure weight changes from (7-sqrt(19))/14 to (11-sqrt(73))/22, a decrease. The actual old-carrier P0 population increases from 3/7 to 6/11. These are different observables: an intrinsic increase in spectral concentration does not imply decreased active-plane population, nor identify a receiver direction. The first reading is literally computed by upstream.py via consumer.event_readings, and the change is recorded. The newly derived spectral bound is not computed or consumed there.
- For the original raw mixed input, the before and focus spectral ranges overlap. The construction in section 2 at j=1/4 produces both exact spectra with identical carrier diag(3/4,1/4) (and may match both full pointer marginals by rotation individually). Hence the original spectra alone do not force the carrier to change, although the actual raw model does change. Do not generalize the altered-prior certificate to the original prior.
- Settled model has the exact same selected pointer as the altered raw model at entry, yet a pure fixed carrier. It changes the joint spectrum. More generally D tensor [z] retains the entire pointer, but defeats the joint spectrum premise. Rank-one carrier is thus not excluded by the pointer alone. Identity/stationary configurations are admissible absent the two distinct source spectrum pairs. If all selected outcomes are ignored, the original local trace-preserving writer leaves the old-carrier marginal unchanged (partial trace). No unconditional or signaling consequence follows.
- The proof compares the normalized conditional states computed by the source. Source selection changes the spectrum; no claim that these conditional states are related by an isometry or preserve all global information themselves. The raw loss writer is isometric before selection; a coherent dilation retaining the omitted outcome records is the standard globally preserving description of the supplied selective event. No native interaction, event selection, endpoint or global retention mechanism is derived. The source computes both states with an explicitly supplied focus and selected outcome, not a laboratory occurrence or empirical validation. The original settled and altered preparation probabilities must remain distinct.
- The result concerns spectral relationship between a joint density and a marginal, not gravity, information destruction, or universal priority. No supplied comparator is renamed as an occurrence trigger. The next decisive test is whether an independently established physical occurrence warrants the joint/marginal spectrum constraints and consumes the derived carrier distinction (or an inherited operationally equivalent relation) without prescribing an additional readout or event. 

## 5. Reproducibility

109 deterministic symbolic checks with SymPy 1.14.0, two byte-identical replays (SHA256 31c303cc053836877ffd97ac54d0b86de91d4c92b087882d846a489f84068c83). The universal inequalities are analytic, not numerical experiments. Exact source reconstruction checked separately from the spectral proof, explicit stationary and sharp endpoint controls, complex frame covariance and pointer-only silent control; no inherited code executed, no new numerical campaign. Independent review pending.
