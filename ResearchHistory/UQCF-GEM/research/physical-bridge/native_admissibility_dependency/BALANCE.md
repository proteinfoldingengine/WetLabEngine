# Can the stationary ensemble itself sustain withdrawals?

Analytical extension of [RELATIONAL.md](RELATIONAL.md). No transition probabilities, clock or chronology are needed for the following conditional result. Assume a finite closed set of chart configurations with a nonnegative weight J(s,t) on each directed atomic edge. Suppose total incoming and outgoing weight agree at every state. This assumption expresses stationary balance of actual directed traffic. It is stronger than a static relation and does not cover arbitrary quantum histories.

Let R(s) count all nonroot memberships. Balance gives

    sum over s,t J(s,t) [R(s)-R(t)]
       = sum over s R(s) [outgoing(s)-incoming(s)] = 0.

Each stock withdrawal lowers R by exactly one. Thus the left side is the sum of all strict withdrawal weights. Every such weight vanishes. Idle edges make no contribution. For joint strict deletions each drop is positive, giving the same conclusion. The three-state chain therefore admits a static relation but cannot support a nonzero balanced flow confined to the inherited direction. This does not forbid an isolated edit, a history with endpoints, an open subsystem, or a global stationary model with additional transitions.

For the separate swap diagnostic, invariance of a density matrix under both adjacent transpositions makes all diagonal entries 1/3 and all off-diagonal entries one real c. The eigenvalues are 1/3+2c and 1/3-c twice. Hence -1/6 <= c <= 1/3. This verifies explicitly why identical stationary record probabilities do not determine coherence. It is a property of the supplied undirected symmetry, with no inference of physical activation.
