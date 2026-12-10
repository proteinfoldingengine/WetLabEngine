# Result: carrier–record capacity and the meaning of quietness

## Answer

The answer depends on which archived quiet family is preserved and which operations are allowed.

- **Resolved outcome record:** a closed unitary on the existing nine-dimensional pair cannot move a match into the quiet sector while every quiet preparation stays quiet. This remains impossible even if quiet states are allowed to change within that sector.
- **Coherent record with stable source image:** unused quiet dimensions exist, but using them for carrier repair costs historical-label retention. The probability of changing the original record is at least half the carrier-repair probability.
- **Coherent record with only one-use quiet membership:** a supplied nine-dimensional unitary can repair matches and retain their labels, but it changes quiet source states, does not protect the record globally, and creates matches with probability one half on a second use. This weaker construction is not a permanently quiet receiver law.
- **Joint open dynamics:** a supplied nonunital channel on the pair can fix every quiet state and repair every match with the original label retained.
- **Closed implementation with an added resource:** one independent pure ancillary qubit is sufficient and dimension two is minimal in this implementation class. A full-rank independent ancilla cannot deliver exact quietness and positive repair under a joint unitary.

These are capacity statements and rejecting controls. They do not derive a physical blank, select a nonzero coupling, or initiate an interaction.

The earlier balance, coherent label-loss and pure-qubit findings are credited to shared-thread results [7571354119](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7571354119) and [7571743390](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7571743390). This audit independently reproduces those results and makes the weaker meaning of quietness explicit. The new weak-quiet analysis was disclosed before numerical execution in the [contract](CONTRACT.md).

## 1. What was tested

The unchanged source is at 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. The contract was committed and read back at 76d6eea3e2a6a0ae7e77bea82f7b576248e4adf5 before either scientific executable was run.

The carrier and pointer each have three coordinates. A match is |i,i>, meaning that the carrier occupies the coordinate named by the existing record. The matching projector E has rank three; its complement Q has rank six.

The archived coherent preparation is V rho V†, supported on S=VV† of rank three inside Q. Its unused quiet complement T=Q-S also has rank three. Resolving the pointer in the unbiased coherent state S/3 gives exactly Q/6. The production replay obtains this using the original instrument's actual branch maps.

Thus the two archive versions genuinely have different occupied supports:

| Version | Quiet family being protected | Support rank |
| --- | --- | ---: |
| Coherent source | V rho V† for all qutrit states rho | 3 |
| Resolved record | Definite/mixed labels with the corresponding carrier exclusion | 6 |

A source state remaining somewhere in Q after one application is weaker than leaving that state unchanged. Historical-label preservation on matched inputs is also weaker than protecting the pointer projectors on every input. Both distinctions are tested.

## 2. Resolved record: the exact balance obstruction

Let r be the average probability that a matched input E/3 moves into Q, and a the probability that the resolved quiet input Q/6 moves into E. For every trace-preserving channel Phi,

    3r - 6a = 3 - Tr[E Phi(I)].

For a unital channel, including every closed unitary on the existing pair,

    r = 2a.

Perfect quietness gives a=0 and hence r=0. The average r is the mean of three nonnegative individual match-repair probabilities, so none can be positive. Since Q/6 has full support in Q, this proof does not assume preservation of every quiet density matrix; remaining in Q is sufficient.

The same balance holds for every carrier-only channel id tensor Psi, even when Psi is nonunital. Carrier dissipation that does not jointly use the record is insufficient for this specified relational task. The proof is in [RESOLVED_PROOF.md](RESOLVED_PROOF.md).

## 3. Coherent record: spare space has a provenance cost

For a closed unitary preserving S, even merely preserving S/3, let r_i be repair on |i,i> and d_i the probability of losing its original pointer label. The exact bound is

    d_i >= r_i/2.

The proof uses T R_i T <= T/2. The verifier reconstructs an explicit positive rank-one slack for every label. A supplied unitary that swaps each match with a suitable unused quiet vector saturates the bound:

    repair = 1, historical-label survival = 1/2.

This control leaves every coherent source state unchanged but violates the resolved quiet condition: on Q/6 it creates matches with probability one half.

Therefore spare Hilbert-space dimensions alone do not establish the requested directed response with its original record intact.

## 4. A weaker one-use condition really does change the answer

The audit constructs a second nine-dimensional unitary U_w. It maps matching vectors into row-symmetric quiet vectors, the original coherent source vectors into row-antisymmetric quiet vectors, and the remaining quiet vectors into matches.

It satisfies:

    every original coherent source input stays in Q for one use;
    every match is repaired;
    the original pointer label survives on each matched input.

However, it changes S into a different quiet subspace and fails global pointer preservation. A second application on the original coherent mixture gives exactly

    Pr(match after two uses | S/3) = 1/2.

It also fails the stronger requirement that every state in the full Q be quiet after one use.

This is an essential countercontrol: a blanket negative answer to the weaker one-use question would be false. Conversely, its positive result cannot be promoted to an unchanged or permanently quiet receiver.

Two general proofs close the loophole under stronger, explicit requirements:
- If the same unitary preserves every original pointer projector globally and keeps the original coherent source quiet for one use, no match is repaired.
- If repeated use of the same closed unitary keeps every coherent source preparation quiet forever, the bound d_i >= r_i/2 returns.

[COHERENT_PROOF.md](COHERENT_PROOF.md) supplies the constructions and proofs. Its permutation-symmetry aside is a paper proof with an additional stated hypothesis, not an extra numerical campaign.

## 5. One clean two-level resource is sufficient

Define psi_i as pointer i paired with the equal superposition of the two carrier coordinates different from i. Let J map |i,i> to psi_i and vanish on Q.

For 0 <= g <= 1, the two Kraus operators

    K0 = Q + sqrt(1-g) E
    K1 = sqrt(g) J

give a trace-preserving channel which fixes every quiet state exactly, preserves historical labels, and repairs a match with probability g. For g>0 this channel is nonunital, so it does not contradict the balance law.

A closed-unitary realization uses an independent ancillary qubit initially in |0>. It rotates

    |i,i,0> -> sqrt(1-g)|i,i,0> + sqrt(g)|i,v_i,1>,

where v_i is the equal superposition of the two other carrier coordinates. Every quiet input with blank zero is fixed. The same operation preserves the original pointer and respects all six simultaneous coordinate permutations.

At g=1 the carrier is fully repaired. The ancilla distinguishes a repaired match from an input that was already quiet. It stores no copied historical label.

Ancillary dimension one is excluded by the original-pair balance law; dimension two works. This proves minimality only among initially independent ancillary systems used in a closed-unitary realization of this task. It is not a universal requirement that nature add a distinct qubit.

The blank is used, not regenerated. Applying the same full-strength unitary again to a repaired output returns the carrier to the match and the ancilla to zero. Repeated directed repair needs a separate account of resource discharge or renewal.

## 6. More capacity without a suitable initial state does not suffice

For any finite, independent, full-rank ancillary state tau, let m>0 and M be its smallest and largest eigenvalues. Every joint unitary obeys

    r <= 2(M/m) a.

Consequently a=0 forces r=0 in this class, regardless of ancillary dimension.

For the two-level preparation diag(p,1-p), the constructed rotation gives

    r = p g,     a = (1-p)g/2.

All twelve frozen (p,g) cases were checked exactly and numerically. At full strength:

| Ancilla population p in level zero | Match repair r | Quiet-to-match probability a |
| --- | ---: | ---: |
| 1/2 | 1/2 | 1/4 |
| 3/4 | 3/4 | 1/8 |
| 9/10 | 9/10 | 1/20 |
| 1 | 1 | 0 |

The mixed full-rank cases saturate the bound. The pure blank lies outside its m>0 premise. Initially correlated environments and other joint dynamical classes are not covered by this theorem.

## 7. Verification and publication scope

The production replay imports the original source only after validating its Git blob identity. Its first scientific execution passed. The independent verifier reconstructs all operators from matrix units and exact radicals, without importing the production or source constructors; its first scientific execution also passed.

The frozen domain covers:
- all three matched labels and operator identities protecting entire quiet subspaces;
- all twelve ancillary population/strength cases;
- three open-channel strengths;
- all six simultaneous permutations at every strength;
- the weak-quiet second-use control and consumed-blank reversal;
- rejecting controls for changed source identity, incorrect baseline substitution, false unitality/state-preservation claims, mixed versus pure blanks, and optimized Python execution.

The largest production residual is 8.881784197001252e-16. Symbolic identities are exact. Complete matrices, case identities and results are retained in [results.json](results.json) and [exact_results.json](exact_results.json); execution logs and the separate [review](REVIEW.md) provide provenance. No parameter search or campaign expansion was performed.

This is a completed scoped local test and draft research contribution. Complete inherited-stack GitHub CI, Actions/Gemini review, merge and post-merge audit have not been completed. No CLOSED/CERTIFIED status is claimed.

## 8. Consequence for the Genesis question

The question now has a precise resource answer. With a resolved record, reversible dynamics on the existing pair alone cannot give the desired one-way population response. Coherent preparations offer unused capacity, but preserving the source and historical record constrains its use. A clean two-level auxiliary resource provides a sufficient closed realization without a copy of the full past.

The archive still has to establish how any required capacity becomes physically available and which existing operation binds it to a nonzero response. Constructing the channel and calling it in a replay does not establish that operational connection. Capacity sufficiency and autonomous initiation remain separate claims.
