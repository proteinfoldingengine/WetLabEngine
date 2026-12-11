# Primary result schema (version 1)

All JSON is UTF-8, sorted keys, indent 2, trailing newline. All source paths in records are packet-relative. View permutations use output[pi(j)]=input[j]. Primitive `move` records have exactly `view`, `node`, `add` (Boolean). Steps are indices of the arriving state in a path. Primary writes five files; VERIFICATION.json and REJECTING_CONTROLS.json are owned by the independent checker and mutation controls.

## ORIGINAL.json

`schema_version, source_commit, scope_commit, domain, document, verification, ordinary_equal_traced`.
Domain is [[3,3]]. Document is the full unchanged producer output. Verification is the full unchanged original verifier output, whose outcome must be STAR_CLASSIFICATION_VALIDATED with empty classification_failures/construction_failures and zero nonunit_pairs. Ordinary complete output must equal traced complete output.

## PACKED.json

`schema_version, parents, k, cases`.
Six cases in increasing original graph state_id, each `state_id, start, q, path, losses`.
Each loss has `step, move, before, after, receipt, factor, next_move`.
Receipt and factor are COMPLETE original outputs, including all fields. next_move is the immediate next primitive or null at termination. Each factor must contain exactly this receipt and its exact post-state. q is the scalar 3. Path contains full membership masks.

## PRESENTATION.json

`schema_version, convention, comparisons`.
36 rows, packed cases first then lexicographic permutations. Each row has `state_id, start, permutation, transported_start, transported_path, actual_state_id, actual_path, transported_endpoint, actual_endpoint, path_equal, endpoint_equal`. Actual paths are looked up in ORIGINAL's complete normalizations for the transported input; the canonical target is not transported in that actual invocation.

## FIXED_CONTROLS.json

`schema_version, parents, vertex_map, receipts, construct_rejections, quiet_normalizations`.
parents=[-1,0,0,0,1,1], vertex_map=[0,1,4,5,2,3]. Twelve receipt rows are ordered permutation then active/quiet. Each has `permutation, arm, before, after, source_view, source_node, receiver_view, profile_before, profile_after, receipt, factor`.
Six construct_rejections have `permutation, state, profile, classification, rejected, exception_type, message`; call original build on actual permuted Z→Z with its actual full profile.

Six quiet_normalizations, one per lexicographic permutation, have `permutation, order, tree, start, start_dfs, target_profile, expected_end, expected_end_dfs, path, path_dfs, profiles, trace, failure, path_check_peaks, path_check_failure, quiet_event_step, quiet_receipt, first_post_event_move, first_receiver_change, receiver_view, receiver_quiet, suffix_quiet`.
tree serializes (((),()),(),()); order=list(permutation), not reset numeric order. Path is converted back to original vertex coordinates; *_dfs fields are in the original API's depth-first coordinates. target_profile comes from original generic profile_check on the actual initial state. expected_end_dfs is the original canonical constructor with the same transported order. Generic path_check receives that expected end; the independent checker must reconstruct it independently. profiles are original generic profile_check results for each returned state.
failure is null or `type, original_type, message`; a ConstructionFailure partial path is retained. path_check_failure is null or `type, message`. A profiles entry is the original profile list, or `{"error":{"type":...,"message":...}}` if checking a malformed retained partial state fails. quiet_event_step is the arriving index of exact transported Q→Z, or null. quiet_receipt is the corresponding complete authenticated fixed receipt, or null if absent. first_post_event_move is a move or null. first_receiver_change is null or `step, before, after, move` for the first subsequent primitive changing nominated receiver pi(1). receiver_quiet and suffix_quiet are null if the nominated event is absent, otherwise Booleans. They are distinct: suffix_quiet means no later primitive at all.

## TRACE.json

`schema_version, observer, document_equal_ordinary, produce_entries, normalizations, calls`.
One produce_entries row: `file, function, domain` for the actual traced original producer.
Six packed normalization rows: `start, m, k, q, caller, proof_call_id, return_path`.
caller has `file, function, line`.
21 proof calls are recorded in actual order with stable sequential call_id: 15 graph-component-pair calls and 6 state-normalization calls. Each call has `call_id, role, caller, native_call_chain, parents, start, target, input_token, working_token, input_unchanged, returned_path, snapshot_tokens, events`.
role is graph_component_pair or state_normalization. native_call_chain is the relevant original graph/producer call stack starting with caller and ending with original produce. Tokens are deterministic observer labels O1,O2,... allocated on first object encounter while retaining references to prevent id reuse. They are audit metadata, not native records.
Events are:

- working_created: `kind, line, input_token, working_token, same_object, state`.
- donor_selected: `kind, line, source_leaf, target_label, donor_leaf, state, working_token`.
- write: `kind, line, move, state, working_token, path_length_before_append, source_leaf, target_label, donor_leaf, label, vertices, add, vertex`.
- return: `kind, line, working_token, working_state`.

Observer reads frames and copies data, never writes frames/native state or patches functions. It separately records input identity and the function-local adopted working list. Path snapshots are copies of that list. Source review is required to establish those observer guarantees; JSON alone cannot prove them.
