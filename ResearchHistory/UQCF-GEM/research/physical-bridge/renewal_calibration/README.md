# Which premises fix another coupling?

Use the actual nine-dimensional loss-pointer/old-carrier pair, the calibrated coupling U and the five stopped receiver legs. The read is supplied throughout. The alternatives below are fixed channels on the same pair at every call. They have no round index. The control parameter or relative phase in each alternative is supplied, not estimated. All probabilities quoted below are first-hit probabilities per initial preparation.

## An untested input direction becomes occupied

Let t=(x−u)/√2 in the carrier, D=P0⊗|t><t| on the pair, C=I−D. D has rank two. Before the first contact the selected loss pointer is paired with carrier rays n2 and n0, both perpendicular to t. Every pointer-only weak operation preserves that carrier span, including unresolved operations and complex diagnostic rays. D also annihilates the full encoded precursor and the three individual ray-calibration inputs (the remaining n1 calibration is in pointer sector 0). Thus all these inputs are supported in C. After one receiver call, the surviving unnormalized quiet_in_plane state has D weight 7/348. The following tests agree on the entire output for each of the specified initial states, including their coherences.

## What first-use data allow

Take the channel with Kraus operators U C, √p U D, √(1−p) D. This diagnostic continuation resolves the D split, then uses U with probability p on D and leaves that component alone otherwise. It is trace preserving and agrees with U on C for every p in [0,1]. Put B=I⊗|u><u|, so the designated K2 hit effect is B/3. Write E=U†BU for the calibrated bright effect. On D we have ED=D and DBD=D/2. Hence the new bright effect is E−(1−p)D/2. On the reached quiet_in_plane input the round-two first hit is (1+p)7/2088. Thus first-use preparation and input/output calibration alone allow every p in this family. The p=1 channel also resolves the C/D split, so full equality with U off the preparation space is not claimed.

## What an all-input repeat calibration forces

If exactly E is independently required on every later input, its prediction on every vector in D is unit bright probability. An exact idle branch on a normalized D input would give bright probability one half. Positivity and normalization therefore force the weight of such an idle branch to zero on D, even if the other branches are arbitrary. The source calibration also derives E from the quiet-span constraints and rank under a unitary model. Assuming that model for every repeat is a stronger premise than matching initial preparations. This conclusion concerns the channel conditional on use. Choosing whether to invoke that channel remains a separate physical assumption.

## Even stationary unitaries with E can give different later hits

Use U_theta=U(C+exp(i theta)D). It is unitary, agrees with U on C, preserves every calibrated precursor output, and gives the same global bright effect E because D reduces E. All these fixed choices have identical round-one states and round-two K2 first-hit weights. For quiet_in_plane their round-three first-hit probabilities include 0.04102809706258 at theta=0 and 0.03671775223499 at theta=pi. In fact these are the endpoints for this one-parameter family. The third hit is linear in the state leaving the second contact because the last hit effect is common. Only the C–D cross terms of that second contact carry a phase, and the source matrices and input here are real. The probability therefore varies as a constant plus a cosine. This is not an extremum over all calibrated channels.

## Interpretation and reproduction

A repeated full process calibration that specified the exact unitary on every vector would of course fix these phases; the archived implementation chooses U explicitly. The first-contact data and single global hit effect considered here do not specify that full process. The native loop provides a concrete continuation, but deriving renewal requires another premise about occurrence. An independent next discriminator is a calibration or native observable that reads the C–D coherence on the reached pair, together with evidence identifying who initiates that read.

Run `OPENBLAS_NUM_THREADS=1 python check.py` here in the same checkout as the sibling repeated_quiet_receiver module. Original conditions, coupling and K2 legs are imported unchanged; the stock endpoint is checked against the archived rounds function. Alternative channels are countermodels. This author replay awaits independent review.
