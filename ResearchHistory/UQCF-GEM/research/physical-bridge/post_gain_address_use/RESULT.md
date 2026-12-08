# Is the initial address needed after site 6 gains a?

On the #258 working frame, the address can be recovered again from the current memberships after either preparatory gain. For each site holding one label, count its currently allowed gains under the archived universal signed rule. Choose all sites attaining the largest positive count. Then compare the signed menu across each edit that preserves the single full root. Keep moves that enable a new remote edit at the selected site. Both the comparison and the maximum-count criterion are supplied as diagnostics in this experiment.

| Current holdings | Counts at singleton sites 0, 3, 4 | Selected site | Moves opening a new permission there |
| --- | --- | --- | --- |
| Before either gain | 1, 0, 0 | 0 | Site 6 gains a or site 10 gains b |
| After site 6 gains a | 2, 0, 1 | 0 | Site 10 gains b |
| After site 10 gains b | 2, 0, 0 | 0 | Site 6 gains a |
| After both gains | 3, 0, 1 | 0 | None |

On this input the comparison generates exactly the two legal preparation paths as a relation on current states. It needs no stored address, prescribed first gain, or step limit to reach the common endpoint. Using the greatest count is an extra selection criterion. The empty output is a stopping condition for the comparison. At that state the separate original loss worker removes x at site 2 and then site 1 if called. The comparison does not call it.

## Which instruction actually writes the second gain?

The pinned v16.53 normalizer, executing the forward fixed tree and palette of #258, issues both gains inside the same call for site 7. Its cover coordinate is one. In the root-expansion loop (producer.py, lines 147–151), it scans the direct children 6 and 10 and fills in each missing label from its current palette. Site 6 is missing a and site 10 is missing b. The test traced both writes to line 150 and mapped their local indices back to the original sites and labels. The loop checks the membership bit of the child it is visiting. Site 0 is a grandchild of site 7 in this tree. The loop has no address or permission-count operand. A fresh invocation at the post-site-6 frame on the same tree with recomputed coordinates also starts with the site-10 gain. Whole-path digests matched with and without tracing within each input. This identifies the cause of the two writes on this witness. It does not establish how that tree or call would be selected internally.

## Interventions holding the tree and coordinates fixed

We replaced one row at site 0 or 4 with each other nonempty proper subset of the five labels. Four of the 58 distinct one-row interventions maintain inclusion on this tree and preserve every starting coordinate. The original normalizer begins with the same two gains on all four, and both edits also pass the independent signed-menu check. On two of the four variants the post-site-6 membership comparison does not admit the actual second gain under any maximizing site.

In the clearest case, site 0 initially holds x and z (mask 10) in place of z alone. After site 6 gains a the only maximizing singleton is site 4. Its newly enabled permission favors the locking copy at site 5. The native normalizer still issues the site-10 gain. This control varies site 0 at fixed tree, palette and coordinates. It establishes the separation on this witness even if the prospective diagnostic is never evaluated. The comparison's agreement with both moves on the original frame does not establish a native reader, a derived parent map or autonomous release.

Run carry.py with the directories for native_preparation_entry, matched_protector_gain_loss, holdings_only_causal_pair and v16.53-four-child-boundary. The result includes every accepted intervention and the native write locations.
