# What survives between two stopped receiver calls?

The five-leg archived qutrit receiver ends its surviving path by projecting onto the very sector interrogated at the start of another call. Let P=P0, Q=I−P and H=P2 P1 P. Its terminal alternatives are K3=QH and K4=PH. Consider the receiver-only repeat in native_closure_entry/receiver.py (first_hit_history); grant both calls, with no intervening mixer. The older five-dimensional record is carried unchanged. This does not cover stopped_record_correction.first_hits, which explicitly interposes a coupling.

## A carried branch distinction

The stock first leg is K0=Q; every other leg starts on P. After tag 3 the next receiver must exit at 0. After tag 4 it must pass that gate. These are operator identities valid even for inputs entangled with other systems. No reader of the previous tag is needed. For the previous first-use experiment on fresh logical x, tags 1,3,4 have probabilities 1/4,1/8,1/8 and respective next-gate passage probabilities 1/2,0,1. On corrected x all three have zero weight. The tag-1 conditional probability is specific to this input. The older record is the same normalized b mode on all three histories. The carrier carries the distinction. Passage of P is an internal step in an already-invoked receiver, distinct from the designated K2 detection.

## Control for whether the earlier split matters

Omit the terminal split on the surviving path and feed H coherently to the same next receiver. For every next label j, K_j H equals K_j K3 for j=0 and K_j K4 for j>0. The other amplitude in each pair is zero. Consequently the entire next instrument, including each subnormalized posterior and any retained ancillary system, agrees with the experiment that made the split and discarded its label. Earlier stopped paths 0,1,2 can be kept identical. Any further protocol given only these outputs also agrees. This comparison excludes an independently retained and read copy of the terminal label.

The two incoming states really do differ. For fresh logical x the path H occurs with probability 1/4; conditional on it, the carrier is (x−z)/√2. Pooling tags 3 and 4 removes the cross term and gives the equal mixture of x and z. The trace distance is 1/2. The stock event_readings routine gives P0,P1,P2 expectations (1/2,1,1) before that split and (1/2,1/2,2/3) after pooling. In this conditional test P1 attains the full trace distance. Its probability advantage shrinks to 1/8 per initial fresh x when weighted by entry to H. These are alternative interrogations in the same input frame. The stock next P0 makes the P1 distinction inaccessible to every later step that only receives its resolved outputs. This is a loss relative to that instrument and its accessible outputs.

## Source boundary and reproduction

predictive_consumer.full_qutrit_closure_amplitude returns the ordered H followed by P. The receiver constructs K3 and K4 separately. Its first_hit_history repeats for a fixed depth and pools all non-K2 branches. predictive_consumer.event_readings implements the alternate P1 expectation; upstream.run evaluates readings on named old-carrier marginal states. Neither audited caller routes the present terminal carrier directly to P1 before the next P0. Thus the receiver naturally propagates a sector when called, but that observation cannot certify a previous occurrence or explain a new invocation.

Run `OPENBLAS_NUM_THREADS=1 python check.py` here with the sibling directories in the same checkout. Operator equalities, positive control and null controls use the original matrices. Independent review pending.
