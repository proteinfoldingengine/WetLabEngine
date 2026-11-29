# When a receiver must acquire a label, and how much history survives

On a supplied star, there is an exact condition under which *every successful first call* in a specified family makes a designated receiver acquire a label. Two different source preparations can nevertheless reach identical holdings at every site. For this pair, one retained bit from the archived operation receipts is necessary and sufficient to distinguish the preparations at their common endpoint.

This is an exploratory mathematical result. It uses the original workers, the supplied star, and the scope committed before the exhaustive run. Independent review is open. The receipt-memory bound and common-request controls extend the original scope. [Frozen scope](RECEIVER_HISTORY_SCOPE.md) · [Previous result](NATIVE_CHOICE_AND_STABLE_OUTCOMES.md)

## What the callers supply

A root holds all $k$ labels. Each of its $n$ leaves holds a nonempty subset. Take $2\le n\le4$, the arities covered here by the archive. Define the cover rank $q$ as the minimum number of labels collectively meeting every leaf. The presentation fixes the order of leaves and labels. Measure $q$ afresh at each call. The three callers are:

- v16.26 attempts one named atomic withdrawal at one site. Its archived receipt includes the affected parent and a Boolean field named `trigger`.
- v16.53 runs normalization to the canonical table for the *current* cover profile. The producer outputs each elementary edit. The verifier permits a one-unit excursion in rank and checks the endpoints.
- v16.54 M4 attempts one ordered pair of distinct labels with unit row-width floors. The complete root row stays in its input. The main inventory takes successful calls preserving rank at return and passing the nested-path check. We also inspect every successful rank-changing call separately.

Successful calls that end where they began are included. An acquisition means that a leaf holds a label that it lacked at entry in at least one recorded frame. This differs from holding that label when the call returns. The Boolean field called `trigger` describes a change caused by an executed withdrawal. It does not initiate a call. [Withdrawal](../../../demos/v16.26-consistency-increment-law/engine.py) · [Normalization](../../../demos/v16.53-four-child-boundary/producer.py) · [M4](../../../demos/v16.54-parent-support-connectivity/mechanisms.py)

## First-call classification

**Proposition.** Fix any leaf $W$. Every successful first call above makes $W$ acquire a label during its execution if and only if there are exactly two labels and every leaf starts with the same singleton. In that case all leaves acquire the other label. Every successful call also leaves the acquired label at $W$ at return if and only if the common starting label is second in the supplied palette.

For sufficiency, no withdrawal can remove the only label of a leaf. Of the two M4 directions, one lacks the slots needed to satisfy its demand. The other has no replacement demand and fills all the leaves. The rank-one normalizer expands the leaves to the full palette and contracts them to the canonical singleton, the first palette label. These are all the successful choices.

For necessity, if any leaf has two or more labels then it permits a withdrawal, which adds nothing at any leaf. If singleton leaves show at least two different labels, choose a represented label $u$ different from the label $v$ of $W$. The call M4$(u,v)$ has at least one slot and a single replacement demand $\{u\}$. At least one $u$ singleton survives and all other represented singleton colors survive. Its endpoint has the same rank. The operation leaves the $v$ row at $W$ untouched. If all leaves hold one label and at least two others are unused at the leaves, M4 on those two unused labels succeeds with no edits. A one-label palette offers nothing new to acquire. These counterexamples also apply if rank-changing M4 calls are admitted.

### One source change with an identical receiver

Fix a root with labels 0 and 1, present source $S$ first, receiver $W$ second, and palette 0 first. The receiver starts with label 1 in both runs.

| Initial $S$ | Initial $W$ | Possible holdings of $W$ at the first successful return | Both leaves hold both labels in the same producer frame |
|---|---|---|---|
| {1} | {1} | {0} or {0,1} | On every successful first call |
| {0} | {1} | {1} | Absent on every reachable producer path |

The endpoint readout in this table uses the stated presentation. The joint-frame distinction survives all four orders of the two sites and two labels. Even allowing the order to change between calls, the split input reaches just the two opposite singleton assignments at call boundaries and never exhibits joint full holdings in a producer frame. The local sequence at $W$ can coincide between arms under another presentation. Reading a joint frame requires access to both sites during execution.

The verifier distinguishes implementation from mathematical necessity. On the uniform input a different verified normalization path changes one leaf at a time, avoiding joint full holdings. On a canonical split input a verified detour passes through joint full holdings. On a canonical uniform input the verifier accepts a zero-edit normalization certificate while the producer expands and contracts. On the noncanonical uniform input the verifier rejects a stationary path because the required endpoint differs. Moreover, an empty M4 sequence and the archived withdrawal factor with its target equal to its input both succeed with zero edits. Thus firing remains an external condition. [Exact paths and counterexamples](receiver_call_pulse_expected.json)

## A common future and a sharp memory bound

Let $r=\min(n,k)$ and fix the presentation. Write $N_j$ for the canonical table of rank $j$. Starting from rank $q$, the reachable canonical ranks at call boundaries in the main inventory are **exactly** $q,q+1,\ldots,r$. In particular every preparation can reach precisely the same table $N_r$, including its root.

**Construction.** Normalize to $N_q$. Its leaves are singletons using exactly $q$ labels. If $q<r$, a singleton label $u$ repeats and a label $v$ is unused at the leaves. At rank one, M4$(u,v)$ fills every leaf. When $q\ge2$, pair $u$ with another represented label $w$. M4$(u,w)$ retains the first $u$ singleton and fills the surplus $u$ leaves. The endpoint still has rank $q$ in either case. On the expanded leaves, use legal atomic withdrawals to retain $v$ on one surplus leaf and $u$ on the others. Every deletion preserves a nonempty row. Exactly $q+1$ singleton labels now occur. Normalize and repeat. The construction uses the archived normalization interface for admissible stars. In the reverse direction a withdrawal can increase rank by at most one and cannot decrease it. The other two calls preserve rank at their endpoints by construction. The selected commands exhibit possible continuations. The holdings have no obligation to take them. [Archived normalization interface](../../../demos/v16.53-four-child-boundary/FOUR_CHILD_INTERFACE.md)

**Memory cost.** All $r$ initial ranks have routes to the same present table. Any reader that must recover the initial rank on every continuation needs at least $r$ distinguishable auxiliary memory states there. Conversely, accumulate one count for each true atomic withdrawal receipt. At a star the parent in every such receipt is the root. The trigger equals the one-unit increase in cover rank. Hence $q_{\rm initial}=q_{\rm current}-\#\mathrm{true}$. The count takes only the values $0,\ldots,r-1$. This attains the bound of $\lceil\log_2 r\rceil$ bits. In the two-source example the two initial ranks distinguish the preparations, so this costs exactly one bit. For general preparations the decoder recovers initial rank only. The workers emit the input to this counter. An accumulated register accessible to the receiver would be an additional component. Earlier v16.53 runs preserve a target inside a single active normalization call and use it to drive a later edit. Here each call returns and the next caller remeasures the current holdings. The common future bounds what survives across that boundary. [Earlier within-call memory experiment](RETAINED_RANK_HISTORY.md)

If all stock M4 successes are allowed, we found clones that increase rank and clones that decrease rank with zero withdrawals. The true-withdrawal count alone then fails. Each successful clone receipt contains the signed change, `after - before`. Add these changes and the true-withdrawal increments modulo $r$ into $d$. The decoder $1+((q_{\rm current}-d-1)\bmod r)$ recovers the initial rank. The same lower bound holds because the rank-preserving clone paths remain available. [Signed receipt examples](receiver_call_pulse_expected.json)

### Do identical external requests erase the binary distinction?

If each requested operation has to succeed in both runs, a product search reaches three pairs of tables and none coincide. The split run never admits a withdrawal. The remaining common calls preserve the initial rank difference.

If the caller can attempt a withdrawal and continue from the same state on refusal, the shortest common request sequence that merges the preparations has three requests. Clone 1 toward 0, withdraw 1 at $S$, then withdraw 0 at $W$. In the uniform run all succeed. In the split run the clone is stationary and both withdrawals are refused. Both runs finish at $S=\{0\}, W=\{1\}$. The uniform run emits one true withdrawal receipt. Reversing the order of the two withdrawals moves that receipt to the other leaf with the same final table. No single named leaf is guaranteed to emit it. This example states the refusal policy explicitly because the two interpretations of “the same requests” give different answers.

## Computational check

| Leaves | Labels | All labelled starting tables | Longest shortest path to $N_r$, in calls |
|---:|---:|---:|---:|
| 2 | 2 | 9 | 3 |
| 3 | 2 | 27 | 4 |
| 4 | 2 | 81 | 4 |
| 2 | 3 | 49 | 5 |
| 3 | 3 | 343 | 7 |
| 4 | 3 | 2,401 | 8 |
| 2 | 4 | 225 | 6 |

For all 3,135 tables we compared a reverse graph search against the predicted reachable ranks and checked the constructive routes transition by transition. An additional fixed sequence, designed on the rank-one canonical table for each panel, merged all starting tables when the caller skipped unavailable or excluded requests. The decoder recovered the initial rank in every run of that sequence. The first-call classification was also checked separately at the elementary-frame and call-return levels.

The run checked 10,726 successful rank-preserving M4 calls, 540 successful rank-raising calls, and 2,340 successful rank-lowering calls. For another 6,086 requests the producer correctly found more distinct replacement demands than eligible slots and returned a stationary refusal. The generic archived M4 verifier rejected the refusal certificate in all 6,086 cases. The replay independently checked the slot inequality and did not count refusals as successful calls.

Run from this directory with Python 3 and assertions enabled:

```sh
python receiver_call_pulse.py > /tmp/receiver_call_pulse.json
diff -u receiver_call_pulse_expected.json /tmp/receiver_call_pulse.json
python star_common_future.py > /tmp/star_common_future.json
diff -u star_common_future_expected.json /tmp/star_common_future.json
```

[Two-source replay](receiver_call_pulse.py) · [Complete graph and constructive checks](star_common_future.py) · [Graph outputs](star_common_future_expected.json)

For the Genesis Pin question, this isolates two missing mechanisms. There must be a reason for an operation to occur from the supplied state. To retain the earlier distinction through these continuations, some participating structure must also receive and keep the information now available in the receipts. A way to falsify this interface boundary in a larger archived caller is to show that it already routes a rank-change receipt into later persistent holdings without an added counter, an addressed write, or an external call to read the log.
