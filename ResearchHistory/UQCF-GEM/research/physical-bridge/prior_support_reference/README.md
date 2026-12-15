# Prior-support reference: a minimum-resource benchmark for strict opening detection

December 14, 2026. Aaron-approved continuation of the Genesis Pin relational-accessibility investigation. Conditional derivation and executed local NumPy replay; independent review pending. Native physical bridge NOT_DERIVED.

## Scope and source

Follow [event-derived direction](https://github.com/proteinfoldingengine/WetLabEngine/tree/25a94427ad2bc2c66bf23ade709a0dfce1eba017/ResearchHistory/UQCF-GEM/research/physical-bridge/event_derived_direction), [focused address obstruction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7719413159) and [fixed processor no-go](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7719433111). Pinned original [weak-ray rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/weak_ray.py), blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65, and [paired source](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py), blob 22344bc87078f992bade8ed5ead9e297a0d144b9.

Let rho be an unknown normalized full-rank state on a two-dimensional support S in C^3. Let P denote its support projector and Q=|q><q| denote a ray of the original weak instrument at strength eta=1/2, K_q=(I+Q)/sqrt(2). The unnormalized native posterior tau=K_q rho K_q† has ray density d=tr(tau). The quiet cases have q in S or perpendicular to S. For a generic opening q has components in both S and S-perp. This study tests an exact zero-false-positive support-change witness, not universal preservation of all quiet carrier states or exact execution of the adaptive exchange. Prior reference systems, their shared Hilbert-space identification, custody, measurement and invocation are supplied. No prior orientation, selected exchange direction, carrier tomography or future target is supplied to the witness.

## 1. One independent prior copy cannot detect every opening with zero false positives

Even grant classical q and an untouched prior copy of rho, alongside its posterior. For fixed q, every rank-two plane containing q and the plane q-perp is quiet. K_q is invertible and preserves each quiet plane. For full-rank rho on any such plane S, the product rho tensor tau is full rank on S tensor S.

A positive event effect giving zero probability on every quiet product must annihilate every S tensor S. Choose a basis q,a,b. The three quiet planes span(q,a), span(q,b), and span(a,b) already cover all nine product basis vectors in C^3 tensor C^3. Thus the effect is zero. The same conclusion holds for arbitrary fixed preprocessing and independent ancilla by pulling the event effect back to the input; it also holds with the native token available because for fixed q the token is a common state. This is a lower bound for the one-independent-copy interface, not for an arbitrary correlated single-register program.

## 2. Two prior reference factors suffice with a fixed invariant effect

Grant two copies of the same rank-two prior and the posterior. On their three qutrit factors define A as the projector onto the totally antisymmetric subspace wedge^3(C^3), a one-dimensional line. It can be specified by the alternating sum of factor permutations, so the operator does not require a particular coordinate orientation. It commutes with U tensor U tensor U for every common U(3) rotation.

Write the nonzero eigenvalues of rho as lambda1,lambda2. For an orthonormal basis a,b of S and a normal n, only the antisymmetric components containing both prior directions and the normal contribute. Direct contraction gives

    tr[A (rho tensor rho tensor tau)] = (lambda1 lambda2/3) tr[(I-P) tau].

Furthermore,

    tr[(I-P) tau] = (1/2)(1-tr(PQ)) tr(rho Q).

These are unnormalized event weights per native ray density. Divide by d to obtain conditional probabilities. The effect is exactly zero on all quiet cases and strictly positive for every generic opening of every full-rank rank-two prior. No independently oriented phase reference, classical q, support reconstruction or selected target is required to define the comparison. An untouched reference history is needed; if both references are moved into the same new support as the posterior, the effect is again zero.

For a comparison that is fixed across all q and has no supplied q-dependent program, A is also the largest positive effect universally dark on quiet products of this two-copy form. Each two-plane occurs as a quiet support for some q; an effect with universal quietness must annihilate S tensor S tensor S for every S. A vector orthogonal to all these subspaces defines a trilinear alternating form (it vanishes whenever two arguments coincide, and polarization gives antisymmetry). Hence the only possible support is wedge^3(C^3). Since an effect is bounded above by identity, it is <= A. This optimality does not claim optimality with a classical q-dependent effect, restricted quiet family, or differently encoded reference.

## 3. The minimal useful relational property, not necessarily copies

The fixed comparison gives an exact compression identity:

    (P tensor P tensor I) A (P tensor P tensor I)
       = (1/3) |a wedge b><a wedge b| tensor (I-P),

where a wedge b=(a tensor b - b tensor a)/sqrt(2). This follows by projecting the normalized three-factor alternating vector onto its terms with the first two factors in S; their squared norm is 1/3.

Therefore the two reference factors need not be independently prepared copies or store two complete prior states. Any correlated reference R supported on S tensor S works in product with tau if its antisymmetric weight w=tr[|a wedge b><a wedge b| R] is positive:

    tr[A (R tensor tau)] = w tr[(I-P)tau]/3.

For arbitrary joint correlations of the references and posterior, the compression identity still holds, but positivity requires nonzero JOINT weight on the antisymmetric reference line and the new carrier direction; nonzero marginal weights alone do not suffice. Identical pure reference rays have w=0. Two independent mixed copies have w=lambda1 lambda2. A pure antisymmetric reference has w=1, without encoding the prior's eigenvalue weights. This identifies a candidate history resource for the next source audit, not a method for cloning an unknown state or deriving an actual record delivery.

## 4. Archived focused benchmark

Use the prior from paired.py on S=span(x,u), rho=[[9,-sqrt(12)],[-sqrt(12),5]]/14 in that basis. Use the inherited focused q=(z+x)/sqrt(2). Then det_+(rho)=33/196, native density d=55/56, and unnormalized outside-old-support weight=9/112. The conditional outside weight is 9/110.

- One prior copy, universal exact quietness: no nonzero witness.
- Two independent prior copies: conditional A hit = 99/21560 = 0.004591836734693878.
- A pure antisymmetric prior reference pair: conditional A hit = 3/110 = 0.02727272727272727.

These are support-opening detection probabilities, not the carrier-gain probability of the earlier reflection. Both quiet and active arms undergo the same fixed comparison if invoked. An output event may be rare despite a genuine opening. No claim that these prior references are present or that the three-factor comparison is called in the archived runner.

## 5. Reproduction and next target

Run python replay.py (NumPy). Locally executed 1,367 checks, maximum residual 4.443059973708341e-16. Includes 80 complex common frames, 240 generic/quiet weak events, 240 correlated reference controls, 80 full-operator compression checks, a full-rank one-copy quiet mixture and the focused exact fractions. Git blob of executed script c75da8fee979bf33826c0870de5d46ee2bd4debd. Source equations reconstructed; no unchanged runtime import or experimental observation.

Next audit whether a provenance-bearing earlier occurrence supplies two reference factors in the old support with nonzero antisymmetric weight and coherent custody (or an equivalent operational encoding), rather than granting independent copies. Establish whether their correlation with the actual carrier yields nonzero joint weight on the new direction and whether an inherited operation consumes it. The witness detects opening, does not uniquely select the archived exchange line, and does not establish that the comparison physically occurs. Common frame, participant identification and invocation remain distinct. Native bridge NOT_DERIVED; no claim of geometry, physical time, or a new law.
