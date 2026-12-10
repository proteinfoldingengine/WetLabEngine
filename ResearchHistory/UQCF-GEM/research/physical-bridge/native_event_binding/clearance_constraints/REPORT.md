# What support loss forces, and what it does not select

## Inherited setting and result

An accepted parent support loss is supplied to the original four-child lift. The native tree, nonempty holdings, nesting and target profile are inherited premises. This note proves the prerequisite forced by those constraints and compares the actual original clearance with the complete local legal-state graph.

If a descendant still holds label x while its ancestor removes x, nesting fails. Therefore any successful legal realization of that ancestor loss must clear x from each affected descendant before the corresponding ancestor mutation. This is an ordering prerequisite in a discrete path, not a physical clock or proof that a completed loss sends a signal backward.

The original source actually implements such a clearance. It is an existing mechanism, already described in the December 8 M9 retained-child audit. The new contribution here is an independent complete local-state comparison, a precise minimum-edit claim and the separation between necessary change and a unique trajectory.

## Exact fixture and three-edit argument

Use the fixed five-label palette and direct source fixture:

| Node | Initial holding |
| --- | --- |
| Parent P | {2,3,4} |
| Leaf A | {3} |
| Leaf B | {4} |

The parent's accepted endpoint is {2,3}. Both leaves must be nonempty, nested in P, and have exact cover number 2 at the completed parent step. For two nonempty leaves, cover number 2 is equivalent to disjoint holdings.

Leaf B must lose 4 before the parent can lose 4. Since B starts as the singleton {4}, it must gain a replacement before losing 4. Consequently at least three primitive incidence edits are necessary:

1. B gains a replacement.
2. B loses 4.
3. P loses 4.

If exactly three edits are used, A remains {3}. The replacement must belong to the final parent {2,3}; choosing 3 would leave both leaves holding 3 and lower the interior cover to 1. Thus the replacement is necessarily 2. The unique three-edit path is

\[
B+\{2\}\ \prec\ B-\{4\}\ \prec\ P-\{4\}.
\]

The unchanged original lift produces exactly this path. Its spare-label set is the singleton {2}, so the source's label-priority rule has no tie to resolve on this fixture.

This minimality is relative to unit cost per existing primitive incidence edit. It is not a law that nature minimizes that cost.

## A longer legal alternative remains

The following five edits give a different legal assignment:

\[
A+2,\quad A-3,\quad B+3,\quad B-4,\quad P-4.
\]

The endpoint has A={2}, B={3}. Therefore nesting and exact completion alone do not force the original endpoint or a unique complete trajectory. They force clearance of the lost label; the existing source selects a particular sufficient repair.

## Complete local graph, including the weaker intermediate guard

All other native rows are held fixed. The complete domain consists of every holding of P,A,B in the original five-label palette, with P of width at least two, nonempty nested leaves, and admission by the unchanged original global guard. Edges toggle one incidence and are checked by the original verifier.

These are **verify_nested plus exact-parent-boundary constraint graphs**, rather than the complete transition relation of the original lift constructor. The historical lift also requires the union of labels held in proper descendants to be compact, with cardinality equal to the child's width, before processing a parent deletion. That additional constructor check is not imposed on every graph edge here, so the graphs include a relaxation of its domain.

The relaxation does not weaken the minimum claim: even this larger path set has a unique three-edit minimum, and the unchanged original lift is separately executed and attains that path. It would be incorrect to claim that every admitted graph path is an execution of the original lift.

Two graph scopes are retained:

| Scope | States | Directed edges | Distance to native assignment | Distance to swapped assignment |
| --- | ---: | ---: | ---: | ---: |
| Exact interior at every vertex | 570 | 3,300 | 3 | 5 |
| Global deviation allowed during descendant edits; exact interior after each parent edit | 2,608 | 21,260 | 3 | 5 |

The native three-edit shortest path is unique in both graphs. The swapped five-edit endpoint has one shortest path in the first graph and six in the second. Every admitted parent-4-loss edge in either graph already has label 4 absent from both leaves before the parent mutation.

The entire state and edge universes are stored in universes.json, with canonical SHA-256 digests in results.json. These are exact finite sets, not sampled trials or numerical counts standing in for set identity.

## Boundary condition that must not be omitted

The generic original verify_nested predicate permits total cover deviation at most one. By itself, it admits a path ending with both leaves {3}, an interior cover of 1.

The actual lift separately requires every nonroot interior to be exact after each parent step. The exhaustive comparison includes this boundary condition. A claim of unique replacement 2 derived from the weaker generic nesting verifier alone would be false.

The test retains that adverse example explicitly. It also checks the stronger exact-interior-throughout domain used by the full original M9 certificate.

## Verification and limits

check_constraints.py passed 24,798 assertions. It executes the unchanged old lift and current verifier through source_dispatch's exact sparse Git-object fixture, including the original Git source-binding procedure. No scientific source function is patched.

This proves a conditional prerequisite and a bounded minimum-edit property. It does not derive the parent loss, ancestry, invocation, a gain-to-packet association, a physical time law, or a quantum carrier/record binding.
