# Can the pair reproduce its feedback gate when the branch label is unavailable?

Use the original calibrated mixer, reached quiet preparations and feedback mode of repeated_quiet_receiver/two_rounds.py. That mode couples again on branches 0,3 and skips the coupling on 1,4 before the same stopped receiver. Ask only for the probability of passing its next first gate P0. Require the correct conditional probability on each positive-weight history; matching a pooled mean is a weaker task. No extra record is available to the putative replacement. All calls in this comparison are supplied.

## A matched three-history test

For a quiet first contact the pre-read carrier lies in span(z,x). On that plane the three original legs 3,4,1 act only on its x column and map it, up to constants, to z,x,n=(z+x)/sqrt(2), respectively. Even with pointer correlations the three normalized outputs are therefore exactly the same pointer state tensor these three different carrier rays. The stock branch-specific next passage probabilities are g,1,1/2, where g is the probability that the calibrated coupling takes the returned z carrier through P0. It equals 5/21 for quiet_in_plane and 1/2 for quiet_perp in the replay. The three histories all have positive weight for each of these preparations.

Every fixed apparatus with access only to this pointer/carrier pair induces a two-dimensional binary effect F on the three carrier rays, since their pointer state is the same. This includes any fresh history-independent auxiliary system or downstream processing. Exact passage on x forces F x=x; then passage on n is (1+<z|F|z>)/2. Matching 1/2 requires zero passage on z, incompatible with either reached g. A label-dependent auxiliary state would reintroduce the missing record.

## Sharp minimax probability error

Write a=Fzz, c=Fxx, b=Re Fzx. A worst-branch conditional error at most e requires a≥g−e, c≥1−e and a+c+2b≤1+2e. Positivity of I−F implies b≥−sqrt((1−a)(1−c)). The resulting lower bound on a+c+2b increases in both diagonal entries, giving g−4e≤2sqrt((1−g+e)e) when e is below the optimum. Solving yields e_min=g²/[2(1+g+sqrt(1+2g−2g²))]. It is attained at a=g−e_min, c=1−e_min, b=−sqrt((1−a)e_min), a valid effect (det F=a−e_min≥0 and det(I−F)=0). This is sharp separately for each three-history preparation, not an optimum over all preparations with one apparatus.

For quiet_perp the minimum error is 0.04587585 on at least one branch, and for quiet_in_plane it is 0.01178332. These are conditional probability errors rather than first-hit rates per initial input. The same pointer on the three histories prevents a hidden pointer-sector explanation. One delivered class bit suffices to reproduce the original feedback choice; access to only the two physical systems is insufficient under this contract. Other observables, an unconditioned output, or alternative laws may require less information.

The existing caller really computes the class but is explicitly told to use feedback mode and to run a repeat. This result identifies the information that must be available to reproduce one existing action; it does not explain what launches it. Source-based follow-up: look for a persistent physical carrier of just the anchor-return distinction in a subsystem already delivered to the next contact. Independent review pending.

Run OPENBLAS_NUM_THREADS=1 python replay.py alongside the archived sibling modules.
