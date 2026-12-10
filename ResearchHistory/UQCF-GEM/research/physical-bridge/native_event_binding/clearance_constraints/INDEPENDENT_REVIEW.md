# Independent review: necessary clearance and the finite shortest-path result

Reviewer: the relation-quotient theory agent, separately from the root author.

**Verdict: PASS for the stated local constraint and edit-count conclusions.**

I read check_constraints.py, results.json, the original verify_nested definition, the unchanged historical clear_role and lift_root_path source bodies, the exact-source materialization helper, and the December 8 M9 retained-child audit README. I did not repeat the full 24,798-assertion original-guard execution. I independently checked the stored universe identities, digests, state and edge counts, and that every recorded edge is exactly one incidence change. I also derived both state counts and the minimum/path-count results directly.

The review checks are retained in independent_review_checks.json.

## 1. The necessity statement follows from the inherited nesting condition

The original verifier requires every child holding to be a subset of its parent's holding at every recorded vertex. Its primitive rule permits only one nonroot incidence change at each transition.

Therefore, whenever a legal primitive parent transition removes label x, all proper descendants must already lack x. If a descendant initially retains x, at least one descendant change is necessary before the parent removal can be committed. This is a prerequisite ordering forced by nesting and the accepted deletion contract. It is not an interaction caused by a parent deletion that has already occurred.

On the exact fixture, parent P={2,3,4}, leaf A={3}, and leaf B={4}. Removing parent 4 first leaves B holding a label absent from P. The original verifier's reported rejection, "native nesting", is exactly the expected failure. It is not a newly imposed target-selection condition.

The condition does not by itself force the source deletion to occur or provide ancestry, parent scheduling, preparation or a physical carrier/record interpretation. Those remain premises.

## 2. Exact endpoint and the unique three-edit route

At the required final parent P={2,3}, nonempty children with interior covering number exactly two must be disjoint nonempty subsets of {2,3}. The only possibilities are:

1. A={3}, B={2};
2. A={2}, B={3}.

For the first endpoint, the incidence Hamming difference from the start is three: parent loses 4, B gains 2, and B loses 4. Every primitive toggles only one incidence, so any path has at least three edits.

If it has exactly three edits, these are the only possible edits. Their order is forced:

- B must gain 2 before losing 4, because an empty leaf is forbidden.
- B must lose 4 before the parent loses 4, because nesting is required at every vertex.

Thus the unique three-edit path is

\[
(\{2,3,4\},\{3\},\{4\})
\to(\{2,3,4\},\{3\},\{2,4\})
\to(\{2,3,4\},\{3\},\{2\})
\to(\{2,3\},\{3\},\{2\}).
\]

It preserves the exact interior throughout and meets the original nested guard. The test directly compares this path with the unmodified historical lift_root_path, including the original Git-based clearance binding. The matching source call is not reconstructed from the graph output.

This proves a shortest-path property for the specified fixture and unit-incidence cost. It does not postulate that physical evolution minimizes edit count, derive that cost measure, or show that the constraints require this endpoint in preference to every longer valid alternative.

## 3. The five-edit alternative is real

For the swapped endpoint A={2}, B={3}, the incidence Hamming lower bound is five. The supplied path attains it:

\[
A:+2,\quad A:-3,\quad B:+3,\quad B:-4,\quad P:-4.
\]

When exact interior is required everywhere, the A removal of 3 must precede B's addition of 3; otherwise the children overlap and their covering number drops to one. Together with nonemptiness and nesting, this forces the displayed five-edit order. Hence the strict graph's shortest-path count one is correct.

When overlapping intermediate children are allowed under the original total-deviation guard, each leaf's addition must still precede its removal, but the two two-edit leaf chains may interleave. The parent removal must come last: B must first lose 4 for nesting, and A must first lose 3 for exact interior at the parent boundary. There are exactly six interleavings of the two two-edit chains. This explains the second graph's count six without relying solely on BFS.

The five-edit endpoint shows that "some descendant modification is necessary" is stronger than no response but weaker than a globally unique allowed completed state.

## 4. State universes and graph scope

For a parent with p labels, the number of ordered nonempty disjoint child holdings is

\[
3^p-2\,2^p+1.
\]

Summing this over the five-label parents of size p=2,...,5 gives

\[
\sum_{p=2}^{5}\binom5p(3^p-2\,2^p+1)=570.
\]

For the weaker state universe, there are initially

\[
\sum_{p=2}^{5}\binom5p(2^p-1)^2=2666
\]

nonempty parent/child triples with nesting and parent width at least two. The fixed outer siblings require labels 2 and 3. When P contains neither, the outer cover already deviates upward by one, so an overlapping child pair would add another deviation and is forbidden. Exactly 58 triples have this problem, leaving 2,608 states.

The stored graph universes have the corresponding 3,300 and 21,260 directed edges. I verified the exact sorted state and edge identities, their uniqueness, their canonical SHA-256 digests, and their single-incidence form against the result record. The original author execution checks verify_nested on every admitted edge. Every legal parent-4-loss edge in the declared local universes has descendants already clear of 4.

**Scope qualification:** these are local guard graphs with the parent and its two leaves variable, all other rows fixed, a five-label palette, parent width at least two, and the declared exact-interior boundary condition. They are not the set of every possible execution of the historical lift constructor.

In particular, lift_root_path additionally requires the proper descendant union to be compact, with cardinality equal to the child's width, before processing a parent deletion. The graph code does not impose that extra constructor check at every parent edge. The graphs therefore include a relaxation of that part of the constructor's domain. This does not invalidate the lower bound or uniqueness: the broader graph already has a unique minimum, and the actual historical lift is separately executed and attains it. It would be inaccurate to say that every admitted graph path is an original lift_root_path trace.

## 5. Exact interior is an earned and necessary premise here

The weaker verify_nested guard alone permits

\[
(\{2,3,4\},\{3\},\{4\})
\to(\{2,3,4\},\{3\},\{3,4\})
\to(\{2,3,4\},\{3\},\{3\})
\to(\{2,3\},\{3\},\{3\}).
\]

The global deviation is at most one, so that guard correctly accepts it. But the final interior cover is one, not the required two.

The original historical lift explicitly checks exact interior after each parent step. The graph's exact-parent-boundary condition therefore corresponds to an inspected original contract, rather than being introduced only to obtain uniqueness. The code retains the weak-guard counterexample and excludes it from the actual goal set. This distinction is material and should remain in the main report.

## 6. Prior-work credit and the physical boundary

The December 8 M9 retained-child audit had already demonstrated state-dependent clearances and reuse of leaf incidences written by earlier clearances. It reported 169 clearances in four original cases, including 79 consumers of earlier written incidences, and a larger 92-case panel. That source class must not be described as newly discovered or as the first retained-child response.

The present work adds the exact original binding/verifier execution and sharply scoped controls of the companion source audit, together with the local necessity proof and complete finite shortest-path universes. The elementary nesting implication is an interpretation of the inherited rules, not a newly established law of nature.

The direct conditional result is justified: once the original legal parent-removal contract and nested state are given, descendant clearance is necessary, and the inspected old rule supplies and executes the three-edit clearance on this fixture. The research has not derived the occurrence of that parent event, the existence of its ancestry/receiver relation, or a quantum physical implementation.

No blocking mathematical or implementation error was found in the reviewed claims with these scope qualifications.
