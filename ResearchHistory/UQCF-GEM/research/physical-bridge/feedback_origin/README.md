# Can an earlier quantum record supply the next feedback action?

On the repeated quiet receiver branch at `5f9938b74433625d421294890d8b4b3bba260e51`, the stock receiver and the externally specified feedback schedule have different conditional next-gate probabilities. The analysis below identifies when the missing distinction is available and tests the cost of using it.

## All records retained before the current read

Let Q project onto the quiet carrier plane spanned by z,x. In native_closure_entry/receiver.py, the carrier operators for labels 3,4,1 obey K_j Q = c_j |y_j><x|, respectively with y_j = z,x,(z+x)/sqrt(2). The replay checks these operator identities and verifies quiet support for the two reached input states used in the positive-weight control. Let E contain arbitrary older records, the pointer, and even a purification. The current stock read acts trivially on E. On any quiet joint input rho, each of these three unnormalized outputs is

    |c_j|^2 <x|rho|x>_E tensor |y_j><y_j|.

Thus whenever the branches have weight, their normalized old-record marginals are identical, even if E and the input carrier were entangled. This statement concerns records established *before* this read. An environment receiving the current readout can carry a new distinction.

For the feedback schedule the conditional probabilities of passing P0 next on these three branches are g, 1, 1/2. Fix the common E state and absorb any proposed common processing and read into a carrier effect F, with 0 <= F <= I. Unit pass probability on x implies Fx=x. Thus the balanced superposition has probability (1+<z|F|z>)/2, forcing <z|F|z>=0. This contradicts g>0. Adding fresh outcome-independent ancillas does not change this argument. The target here is the resolved next-gate statistic. Agreement on aggregate first-hit statistics alone need not implement it.

## Using the current failure at the point of emission

The stock operators K0=I-P0 and K3=(I-P0)P2 P1 P0 both end in the same P0 failure. The stock code in repeated_quiet_receiver/two_rounds.py groups these two branches into ready and applies the calibrated joint unitary U on their next loop iteration. Consider instead a modified instrument on the pointer and carrier. Write B_j=I tensor K_j. Set L_j=U B_j for j=0,3, and L_j=B_j otherwise. Start after the same initial application of U. Each L_j has the same outcome effect as B_j. After any surviving branch, the state emitted by L is exactly the state the original feedback caller would supply immediately before its next receiver read. Induction on branch words gives identical probabilities for every resolved word up to the first hit (label 2). This comparison is at receiver reads. The state just after the stock projector and before the caller's next U is a different comparison point.

The modified instrument can implement this feedback without carrying a flag across receiver rounds. It assumes a physical conditional action at both occurrences of P0 failure and already has access to the joint pointer and carrier for U. Repeating the instrument is also supplied. Its equality to the scheduled process cannot establish that the stock projector physically enacts this unitary.

## Distinguishing control and replay

Immediately recheck P0 on the unaltered tag-3 output. It has zero pass probability because P0(I-P0)=0. In the modified instrument the same immediate recheck passes with probability 5/21 for quiet_in_plane and 1/2 for quiet_perp. The two histories have strictly positive tag-3 weight. An unchanged repeatable P0 failure cannot itself realize this post-failure map. A separate inherited interaction following the failure is still a live possibility.

Run `OPENBLAS_NUM_THREADS=1 python ResearchHistory/UQCF-GEM/research/physical-bridge/feedback_origin/replay.py` from this branch with Python and NumPy (assertions enabled). The script uses the branch's unchanged receiver and feedback sources. It checks the operator identities, the two reached purifications, outcome effects, the immediate recheck, and eight rounds of first-hit probabilities for all four archived preparations. See result.json. The branch-word result follows from composition, independently of the finite depth of the numerical comparison. This is a model-level, author-run test. Independent review is pending.

## Thesis evidence and next discriminating test

An occurrence can supply the control distinction at the same projector failure that produces it. In this model earlier records and the surviving carrier cannot reconstruct the required conditional statistics after the distinction is discarded. Direct use at emission reduces the required duration of memory, while leaving a specific dynamical assumption exposed. The next source test is whether an inherited physical operation already couples that failure output to the pointer and carrier before the output is discarded, with the two conditional recheck probabilities above as controls. Native initiation remains underived.
