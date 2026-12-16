# What survives when two records act on old information?

This is a classical control for the [joint interaction](README.md). It extends the [common-snapshot analysis](../native_admissibility_dependency/JOINT.md). It tests preservation of the represented leaves, with no assumption of reversibility or quantum evolution.

## A small counterexample

Suppose a record may drop a shared leaf if it strictly contains the other record. Initially take $A=\{x,y,z\}$, $B=\{x,y\}$, $C=\{y\}$ and $D=\{z\}$.

1. A reads B and queues withdrawal of x.
2. A drops y against C and z against D. Now A holds only x.
3. B reads A and drops x.
4. A commits its pending drop. No x survives.

Every read was accurate when made. The reverse policy, dropping only from a **proper subset**, is safe even with these delays. An initially inclusion-maximal row can never make its first withdrawal, since no row can grow to strictly contain it. Every leaf lies in such a row. This asymmetry does not establish a physical priority or a demand to act.

## Model and theorem

Take any finite leaf universe. Records are arbitrary subsets, with repeated types permitted, and the mandatory root is omitted. The number of records is unbounded but finite per instance. For distinct records A and B holding a candidate x, a fixed Boolean guard decides whether A may queue withdrawal of x against B. It knows just these two rows and the candidate. It commutes with every leaf renaming, so it depends only on the triple $(a,b,c)=(|A|,|B|,|A\cap B|)$. Conversely these numbers determine the marked pair up to renaming, since x is in the intersection. Treat the guard as the set of allowed triples.

Each read sees a current pair. A row may have several pending withdrawals. A delayed commit deletes just the approved leaf, with no recheck. Deleting again has no effect. No gains occur. Every finite sequence of reads and commits, including partial schedules, must preserve coverage. This safety demand requires neither fairness nor progress.

**Exact criterion.** Any allowed triple $(a,a,a)$ is unsafe. Otherwise let

$$
m=\max\left(\{a:(a,b,c)\text{ allowed and }c<a\}\cup\{0\}\right).
$$

Keep just allowed triples with $a,b\le m$. Let $S$ and $T$ be their respective source and witness size sets. The rule is universally safe if and only if the retained list is empty, $\max S<\min T$, or $\max T<\min S$.

### Proof of safety

Two duplicate rows can queue against each other, which explains the diagonal exclusion. In a putative loss of x, consider an initially largest x-holder and the read for its first effective deletion, possibly of another leaf. At that read the row is unchanged. Its witness cannot contain that whole row, since it would also hold x, cannot have grown, and equality would require a forbidden diagonal. Therefore the largest initial x-holder has size at most $m$. Every read used to lose x has both sizes within the retained list.

Choose the read authorizing each initial x-holder's first effective drop of x. Direct an arrow from each source to its witness. There must be a cycle. If $\max S<\min T$, each witness must make its own selected read strictly later, since it must shrink first. For $\max T<\min S$ each must have made that read strictly earlier. Neither strict ordering can hold on a cycle.

### Constructing a loss when separation fails

The nonempty retained list has an ordered pair of triples $e,f$ with $b_e\ge a_f$, and an ordered pair $g,h$ with $b_g\le a_h$. Form the cyclic word $e,f,g,h$, allowing repetitions. Each position represents a distinct record's read against the next record.

For the first source choose any set of the prescribed size containing x. At each position choose a witness of the specified size and overlap containing x. Equivariance permits this from every source of the right size. Choose the next source nested with that witness, also containing x, of its prescribed size. After one lap the new first source and the original have equal sizes. Swap their set differences by an involution fixing x and append the image of the whole lap under that permutation. This closes the sequence with eight records, even when some sets coincide.

Each record now has two nested sets required at its two reads, as a source and as a witness. Start it at size $m$ containing the larger. Before any of the x reads, queue deletion of every other leaf in that record. This is possible because a triple attaining $m$ has some element outside its witness. By permutation make that element x and the proposed deletion any desired different element in the overlap. Supply the resulting x-free helper rows and leave them idle. Additional x-free rows can cover any missing leaves.

A larger desired set must be seen before the smaller one. Equal sets impose no order. These constraints around the cycle have either both directions or a missing comparison by the two weak inequalities above. Hence they admit a linear order. Use queued deletions to shrink each record to the requested sets along that order. Once all x withdrawals are queued, commit them all. No helper has x, so x disappears. This completes the necessity proof.

## Reproducible check

With a single frozen input, universal safety is equivalent to acyclicity of the directed graph of allowed size pairs. A loss forces a cycle. Conversely, every size arc is realizable from any source of that size containing x, by permutation. Following a size cycle repeatedly must repeat an actual type in the finite universe. Use those records as the only x-holders, duplicating a row if needed. Other rows can cover missing leaves.

[delay.py](delay.py) enumerates every rule for four leaves. Of $2^{20}$ rules, 983,040 allow an identical-type withdrawal and fail by two copies. The program explicitly checks the other 65,536. It constructs and replays a loss for every one of the 65,250 classified as unsafe in this group. Safety of the remaining rules follows from the proof, not a finite schedule cutoff.

| Four-leaf classification | Rules |
|---|---:|
| Unsafe even on one snapshot, including duplicate-row failures | 1,047,361 |
| Safe on one snapshot, unsafe with delays | 929 |
| Safe under arbitrary delays in this model | 286 |

[Saved output](delay.txt). A strictly serialized read-and-commit, a bound on pending operations, rechecking, or joint execution changes the model. None of these counts estimates the frequency of physical interactions.
