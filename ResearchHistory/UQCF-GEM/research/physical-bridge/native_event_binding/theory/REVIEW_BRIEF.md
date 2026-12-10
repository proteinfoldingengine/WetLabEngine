# Review brief: sufficient retained relation for a declared one-use response

## Claims to review

The report proves a conditional sufficient-statistic criterion for an existing packet continuation. It does not derive a native trigger, a physical encoding, a probability law or a quantum interpretation. The target is the observable response under specified allowed inputs, not an exact method name or complete history.

The mathematical proof is independent of the finite checks. The numerical results are exact finite combinatorial/source executions; there are no floating tolerances in this subtask.

## 1. Minimal response class and its scope

For a fixed observed prefix h, let C(h) be compatible retained contexts. Fix the observable output, a common consumer and all its other inputs, and an admissible input family I. Write F_c(D) for the output from context c on input D.

Define c~c' precisely when F_c(D)=F_c'(D) for every D in I.

If a deterministic statistic r(c) is the context information available to that common consumer, exact reproduction requires

\[
r(c)=r(c')\Longrightarrow c\sim c'.
\]

Proof: unequal responses to some same D cannot be produced from equal statistic and equal other inputs by the same deterministic consumer. Conversely, the equivalence-class index is a mathematically sufficient statistic because the output is well-defined on each class. This converse supplies no inherited writer, decoder or available physical channel.

For m finite classes, an exact deterministic classical encoding needs at least m distinguishable code states, hence at least ceil(log2 m) bits of fixed-length binary capacity. This is not Shannon entropy without a prior, a statement about nonorthogonal quantum codes, or a measurement of the Python frame's allocation. Context information held elsewhere by the consumer cannot be silently omitted from the accounting.

The chosen observation and allowed input family are premises. Next single write, full suffix, endpoint and a coarse measured effect can have different quotients. The original one-use goal does not require robustness to every conceivable future intervention.

## 2. Exact criterion for the unchanged original packet

The original Path.packet captures base A on entry. It scans remaining row indices j>=k, tests y in A_j, and calls the original toggle to add x. That toggle reads the current row and does nothing if x is already present.

Fix x, A, k and an allowed set I of current tables at this checkpoint. Keep the captured base, operands and cursor fixed during each counterfactual continuation. Let

\[
U_y=\{j\ge k:y\in A_j\},\quad
X(D)=\{j:x\in D_j\},\quad
P_I=\{j\ge k:\exists D\in I,\ x\notin D_j\}.
\]

The remaining committed additions are exactly R_y(D)=U_y\setminus X(D), in row order.

**Claim:** the completed endpoints for held y,y' agree for every D in I if and only if

\[
U_y\cap P_I=U_{y'}\cap P_I.
\]

**Proof:** equality means every eligibility difference lies on a row always already holding x, so it is always a no-op. Conversely, a row in the restricted symmetric difference lacks x for some allowed D; exactly one continuation adds x there. The endpoints differ. At fixed row order this also establishes equality or inequality of the full remaining committed-incidence trace.

For I containing only the actual table B, the criterion is exactly the accepted residual-mask quotient M_y=U_y\setminus X(B). It does not contradict that earlier theorem. A larger allowed input family can expose more of the held relation.

For the next single write, the exact observable is min R_y(D), or no write if R_y(D) is empty. Full-mask equality is sufficient but can be stronger than necessary for that shorter horizon.

## 3. Captured relation versus current availability

The source dependencies are distinct:

- Eligibility uses the captured y-membership in base A.
- Redundancy uses the current x-membership in the live row.

Changing current y-membership after capture does not retarget the original active packet. Changing x-availability can make a formerly redundant eligible addition commit. Neither statement makes the receiver start a packet. Any after-capture intervention in this subtask is an explicitly supplied diagnostic probe.

## 4. Why literal implementation names are not required

Let C_y(A) be A with x added to every y-holding row. The unchanged original packet(x,y) and join(C_y(A)) have identical complete incidence paths: each adds the same singleton differences in row order, and the join has no deletions.

The fixed-target join from the earlier intervention comparison can disagree when a preparation changes, because that particular target is held fixed. If the target is rebound from the same relation on every input, the two original method names still differ while their observable law agrees. Recovering the name M1 is therefore stronger than recovering the required operational response.

No rebound-target producer is claimed to be inherited. The target formula is supplied in the diagnostic. Original source execution checks all 2,058 three-nonempty-row/three-label/ordered-distinct-pair cases, including 1,308 nonidentity cases. All full paths agree and the original primitive verifier accepts their stated bounds.

## 5. New fixed-context witness

Use x=0, y=1 or2 and ordered rows

\[
A=(\{1,2\},\{0,1,3\},\{1,2\},\{0\},\{3\}),
\]

with floors (2,2,2,1,1). Both original baseline producer/verifier executions pass, with the same full path and covers 3,3,2. Their same first edit is source row0 gaining0. Both residual masks are {2}, but U_1={1,2} and U_2={2}.

Erase only0 from probe row1 before entry. Both resulting full original M1 cases pass:

| Held context | Next write after source | Covers |
| --- | --- | --- |
| y=1 | Probe row1 gains0 | 3,3,3,2 |
| y=2 | Receiver row2 gains0 | 3,3,2 |

This single-incidence probe distinguishes the very next committed write on the stated presentation. No presentation-independent temporal order is claimed.

A separate diagnostic pauses the original frame after the source gain and inserts the same deletion using the original toggle, with base and operands unchanged. Both continuations show the same contrast and pass the original primitive/floor/2–3 guard.

**Adverse evidence:** both combined paused paths correctly fail the original single-packet certificate because a packet cannot delete incidences. The y=2 case also fails its original endpoint. The initial assumption that y=1 would pass solely because it restored the endpoint was rejected; initial_certificate_assumption.stderr preserves that failed assertion. The final test explicitly requires the correct rejections. The positive source-certified cases are the pre-entry preparations, not these interleaved packet-plus-probe paths.

## 6. Verification and limits

The exact quotient is also checked on every nonempty intervention family of a three-row binary availability universe: 255 families, eight potential masks, 16,320 ordered pairwise equivalence checks. Complete response partitions, not merely their counts, are compared.

The witness's two active contexts have one baseline response class and two baseline-or-probe classes. Including the stopped original gain adds the no-write profile, giving two baseline classes and three baseline-or-probe classes. These are relative finite classical distinctions. The original program retains more information, and this test derives no compressed physical implementation.

All four copied sources are unchanged and verified against their original Git blobs and SHA-256 before import. The source commit is 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8; full source identities, code, deterministic output and logs accompany the report.

Review should reject any extrapolation to arbitrary undeclared interventions, a native restart/interleaving rule, a law that identifies M1 from a source gain, or a physical information-to-interaction bridge. The supported result is an exact description of which retained distinctions are necessary and sufficient for the specified conditional response task.
