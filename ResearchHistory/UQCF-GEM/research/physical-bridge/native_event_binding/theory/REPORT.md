# The retained object need only determine an operational response class

Date: 2026-12-10. Retrospective mathematical/source diagnostic.

**Result:** Naming the original method or recovering a literal operand is stronger than the one-use goal. What must be fixed is the continuation's observable response on the declared admissible inputs. The accepted endpoint mask is sufficient for its fixed input; a retained relation that is invisible at that checkpoint can matter under a subsequent change in receiver availability.

This packet gives an exact quotient criterion, a source-executed counterexample to extending a fixed endpoint mask to a larger input family, and a distinction between a frozen eligibility relation and a live membership guard. It does not produce a new native event binding or identify the packet with a physical quantum operation.

## 1. The required distinction is behavioral, not a method name

Fix the inherited observed prefix \(h\), the receiver output to be predicted, and an allowed intervention/input family \(\mathcal I\). Let \(C(h)\) be the possible retained execution contexts compatible with that prefix. A context may include an active continuation, its operands, an existing base record and a cursor; it need not include a human-readable operation tag.

For each context \(c\), let \(F_c(I)\) be its selected observable continuation under input \(I\). Define

\[
c\sim_{\mathcal I}c'
\quad\Longleftrightarrow\quad
F_c(I)=F_{c'}(I)\quad\text{for every }I\in\mathcal I.
\]

The quotient \(C(h)/{\sim_{\mathcal I}}\) is the smallest exact distinction relevant to that declared task. If a deterministic retained statistic \(r(c)\) and a consumer reproduce every \(F_c\), then

\[
r(c)=r(c')\ \Longrightarrow\ c\sim_{\mathcal I}c'.
\]

Otherwise the same retained statistic would have to give two different outputs for one allowed input. Conversely, the response-class index itself is mathematically sufficient: map the index and input to their common output. That converse is an existence statement about a sufficient statistic; it does not supply a native memory writer, decoder or physical channel.

For a finite deterministic classical code, \(m\) distinct response classes require at least \(m\) possible retained code states and \(\lceil\log_2m\rceil\) bits of fixed-length binary capacity. This is not a Shannon-entropy statement without an input prior, a quantum-memory lower bound, or a measurement of the program's actual storage.

The chosen output matters. A complete remaining endpoint, the next single incidence write, and one measured receiver effect can induce different quotients. The allowed input family matters as well. Demanding correctness under every conceivable intervention would strengthen the user's original one-use requirement without justification.

## 2. Literal function identity is unnecessary

For any finite ordered table \(A\) and labels \(x,y\), define

\[
C_y(A)_j=A_j\cup(\{x\}\text{ if }y\in A_j).
\]

The two unchanged original methods

~~~python
Path(A).packet(x, y)
Path(A).join(C_y(A))
~~~

have the same entire table-by-table path. The packet visits rows in order and adds only \(x\) where it is missing. The join adds exactly those same singleton differences in the same row order; its deletion pass is empty.

The previously posted fixed-target comparison is still valid. If the join target is held fixed while the preparation changes, it can disagree with the packet. But if the target is obtained from the same bound relation on each preparation, the original method names remain different while their response functions agree. Thus recovering the name "packet" cannot itself be a necessary physical goal.

The relevant missing premise is a native source of the relation and its use. A native producer of an equivalent target could in principle meet the objective without a literal M1 tag. No such producer is derived here: the target expression in this diagnostic is supplied.

The test executes both original methods over the complete universe of three nonempty rows on a three-label palette and all six ordered distinct pairs: **2,058 cases**, including **1,308 nonidentity cases**. Their complete paths agree, and the original independent primitive verifier accepts every path with its exact floor and cover bounds. The universal equality rests on the source-semantic proof above; the bounded check is an execution control.

## 3. What the original packet actually retains and reads

The frozen original implementation captures

~~~python
base = self.last if original is None else original
~~~

on entry. It uses that base for its \(y\)-membership predicate. Each subsequent original toggle reads the current row to decide whether adding \(x\) is a no-op.

Therefore the packet has two distinct dependencies:

| Question | Original source dependency |
| --- | --- |
| Is this row eligible under the held relation? | \(y\) in the captured base row |
| Does the eligible row still need the addition? | \(x\) absent from the current row |

Changing a receiver's current \(y\)-membership after the base is captured does not change eligibility. Changing its current \(x\)-availability can change whether an already-eligible addition commits. This is a precise source dependency; it is not a claim that the receiver spontaneously starts a packet.

## 4. Exact quotient for a paused original packet

Fix the incoming \(x\), the captured base \(A\), and the next unvisited row index \(k\). For held operand \(y\), write

\[
U_y=\{j\ge k:y\in A_j\}.
\]

For a current table \(D\), let \(X(D)=\{j:x\in D_j\}\). The remaining packet additions are exactly

\[
R_y(D)=U_y\setminus X(D),
\]

in the original row order. The accepted endpoint mask is the special case \(M_y=R_y(B)\) at one fixed current table \(B\).

Now fix a family \(\mathcal I\) of current-table inputs, all imposed at this same checkpoint with the base, operand and cursor held fixed. Define the probeable rows

\[
P_{\mathcal I}=\{j\ge k:\exists D\in\mathcal I,\ x\notin D_j\}.
\]

**Potential-relation quotient.** Two held contexts have identical completed endpoints for every \(D\in\mathcal I\) if and only if

\[
\boxed{U_y\cap P_{\mathcal I}=U_{y'}\cap P_{\mathcal I}.}
\]

**Proof.** If the restricted sets agree, every difference in eligibility lies on a row that already contains \(x\) in every allowed input; those additions are always no-ops. Conversely, a row in the restricted symmetric difference lacks \(x\) for some allowed input. Exactly one context adds it there, so the resulting endpoints differ. This also proves equality of the complete remaining incidence trace, given the same row order and input.

For only the actual input, this reduces exactly to the previously accepted residual-mask criterion. If later allowed inputs can remove \(x\) from additional unvisited rows, previously silent eligibility distinctions can become relevant. Full historical reconstruction is still unnecessary: the potential relation restricted to the declared input family suffices.

The next single write has the weaker profile

\[
N_y(D)=\min R_y(D),
\]

or no write if \(R_y(D)\) is empty. Equality of complete masks is sufficient but need not be necessary for equality of only that next write. The concrete witness below separates both outputs.

The verifier checks the full equivalence relation for all 255 nonempty input families of a three-row availability universe, all eight possible potential masks, and all 64 ordered pairs of masks: **16,320 exact pairwise checks**. It compares the partitions themselves, not only their cardinalities.

## 5. New source-executed witness: identical baseline masks, different later responses

Use \(x=0\), \(y=1\) or \(y=2\), and

\[
A=(\{1,2\},\{0,1,3\},\{1,2\},\{0\},\{3\}).
\]

The row roles, in presentation order, are source, probe, common receiver, and two spectators. Width floors are \((2,2,2,1,1)\). The two relevant minimum covers are \(\{0,1,3\}\) and \(\{0,2,3\}\). The first actual source edit is the same gain \(+0\) on row 0.

At the source-first checkpoint:

| Held context | Residual mask now | Potential eligible rows | Next ordinary write |
| --- | --- | --- | --- |
| \(y=1\) | \(\{2\}\) | \(\{1,2\}\) | Common receiver row 2 gains 0 |
| \(y=2\) | \(\{2\}\) | \(\{2\}\) | Common receiver row 2 gains 0 |

Both unchanged original producer paths have cover counts \(3\to3\to2\), pass the full independent original verifier, and are identical as incidence traces.

The probe is initially quiet because it already contains 0. Its held relation is different between the two contexts, but the baseline endpoint does not expose that difference.

### One-incidence preparation probe

Remove only 0 from the probe before entry, so that its row becomes \(\{1,3\}\). Keep the source row, \(x\), floors and two held \(y\) alternatives fixed.

Both resulting cases pass the full original M1 producer/verifier, and both perform the same actual first source gain:

| Held context | Next committed write after source | Final probe | Cover counts |
| --- | --- | --- | --- |
| \(y=1\) | Probe row 1 gains 0 | \(\{0,1,3\}\) | \(3,3,3,2\) |
| \(y=2\) | Common receiver row 2 gains 0 | \(\{1,3\}\) | \(3,3,2\) |

Thus the one-use response can distinguish contexts whose baseline masks and complete baseline traces agree. The source edit is unchanged. This is a new five-row fixture, not a historical campaign replay.

### Paused-frame probe and expected certificate rejections

As a separate explicit counterfactual harness, the test lets the original packet perform its source gain, captures its unchanged base and operands, and injects the same probe deletion using the original toggle. The original packet then continues.

The next writes and final probe difference are the same as in the table. This confirms that current \(x\)-availability is read by the original no-op guard even though the \(y\)-eligibility relation remains frozen.

Both interleaved paths pass the original primitive, width and 2–3-cover guards. **Both correctly fail the original single-packet certificate**, because that certificate forbids deleting any incidence. The \(y=2\) arm also fails its original endpoint because the externally removed 0 is not restored. These rejections are retained verbatim in results.json.

An initial diagnostic assertion incorrectly expected the \(y=1\) interleaved path to count as a complete packet certificate because its final endpoint was restored. The original verifier rejected that assumption with "packet deleted an incidence." The failed run is retained as initial_certificate_assumption.stderr; the final verifier explicitly requires the correct rejection. The full positive evidence does not depend on these interleaved paths being valid single packets: both preparation-level cases already pass the complete original certificate.

## 6. What one-use parsimony requires on this witness

For the fixed baseline and already-active packet contract, the two \(y\) values give one response class. No further distinction between them is needed for that one output.

For the declared baseline-or-probe input family, the two active contexts give two next-write profiles:

\[
(2,1)\quad\text{and}\quad(2,2),
\]

where the entries are the next row written under the baseline and probe, respectively. One binary distinction is sufficient to distinguish those two profiles, with the rest of the context held fixed.

If the compatible context set also includes the original stopped single-gain execution, its profile is \((\bot,\bot)\). There are then three response classes over this input family, requiring three exact deterministic code states if the system were to encode all those alternatives. For only the baseline, there are two classes: stop versus write the common receiver.

These are relative sufficient-statistic statements. They neither measure the original Python frame nor derive a new physical record. In particular, requiring a literal family name would preserve distinctions between implementations that have the same response profile, and requiring all of the original base/history would preserve information irrelevant to the declared output.

## 7. Consequence for the native-law search

The target should be:

> Find inherited information and a native consumer that determine the required response class on the accepted one-use input family.

It need not be:

> Recover the exact method name, the entire event history, or every detail of the stored operand.

The stopped-gain control and existing conditional continuations remain different response classes, so this refinement does not erase the binding gap. It describes that gap without overcommitting to M1 as the only acceptable realization.

The M9 source discussed by the companion investigation illustrates why this matters. It reads current active descendant masks when processing a planned parent removal and uses original clear_role before committing that removal. That may be a state-sensitive prerequisite law under an accepted deletion contract, even though it is not a gain-triggered M1 packet. Its planned parent path, ancestry, preparation and replacement selection must be audited separately. A precursor clearance must not be described as a response to a parent deletion already realized.

## 8. Sources and reproduction

All four unchanged original source files are from authority commit 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8:

| Source | Git blob |
| --- | --- |
| model.py | a4a6407990c36084ab3b6e8e7da9022a4f9d63a8 |
| mechanisms.py | ab3541cba29d5e1ebd4fe6c56128daf020c1a81f |
| universe.py | 517ab8e20bc364c106e9a9b3ffaac23dc3a3b258 |
| verifier.py | e19999dfd46cd134d8191a59da7b8bf2cdb74b43 |

Their repository prefix is ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/. source_inventory.json records each exact path, byte length, Git blob and SHA-256. The script verifies those identities before import.

Run python check_response_quotient.py. results.json, run.stdout and run.stderr retain the final PASS. The mathematical results are proved directly and then checked on explicit finite domains. No archive-wide absence theorem, physical correspondence, probability law or external review acceptance is claimed.
