# Can a distinction require an occurrence?

Exploratory research, 15 December 2026. Parent fb67a824c69fcbb588f394558c83ca41aef3fc5b. See [initial protocol](STATIONARITY_PROTOCOL.md) and [stationary ray extension](STATIONARY_RAYS_PROTOCOL.md). The final marginal check was added after the ray census.

## No-event consistency

Fix a valid rooted family S. Keep its memberships, arbitrary distinctions, legal proposals and all their counterfactual outcomes. Allow the set of actual withdrawals to be empty. Static validity is unchanged. Every rule conditional on an actual withdrawal is satisfied. This argument uses neither a repeated identity nor an external clock. It works for every such S provided the rules contain no independent existence or progress requirement.

The [stock source](../kl_leaf_access/stock/atomic.py) matches [v16.26](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py#L20-L36), Git blob c10ac57f988a439144e21898bd2b33ece0838a9b. The trigger evaluates a proposed before/after pair. For identical rows every old covering subset still covers. In factor(p,S,S) the loop has zero iterations. We supplied the equal endpoint to test consistency. This is an exact zero-step path, never an idle atomic withdrawal. A path of length zero does not establish that a physical system waits forever. Without dynamics, no-event consistency is the relevant logical test.

A dead end has no enabled action. A valid configuration can instead have many incompatible actions. For any partition of m >= 2 leaves into two nonempty sets, give chart A all leaves and B,C one part each. A is the unique one-chart cover. Either copy of each leaf is removable, but removing one prohibits removing the other. Every A deletion breaks the sole complete cover. None is required. This gives arbitrarily many conflicts in a consistent static input.

## A unique consequential choice still permits zero steps

Let root r have children x,z and x have child y. A contains r,x,z and B contains r,x,y. Only A can remove x. B needs x for y and both y,z are private. A is the sole one-row cover of the root children. Its withdrawal makes the root cover number rise from one to two, with the stock trigger true. The resulting family has no further atomic move. The original family also has a valid empty path. Thus the actor, record, and consequence can be uniquely determined conditional on an event.

This four-vertex example has minimum possible vertex count for a unique triggering withdrawal. The withdrawn x must have a second holder, and to avoid a second legal move that other holder must retain a child of x. A true local trigger also requires a sibling of x, since an alternate holder covers x alone. The parent, x, sibling and child are distinct.

## Exact finite checks

|Universe|Inputs|Enabled|Unique move|Unique and triggering|Admit zero steps|
|---|---:|---:|---:|---:|---:|
|Three ordered star views, four leaves|2401|2320|0|0|2401|
|Rooted through five vertices|7898|7676|331|84|7898|

The domains overlap. The rooted census includes every parent array with parent index below child index, one to four distinct unordered valid covering views and repeated tree shapes under different arrays. Of the 7898 inputs, 90 had at least one move and every legal choice triggered. Stock replay found 40912 legal moves in this family. The mask reconstruction checks the exact state, successor and trigger sets with a shared parent/count domain. The mandatory-progress control rejects zero steps in precisely the enabled cases because it adds an explicit nonempty-event condition. [Earlier maximal-path results](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7644918579) require continuation to exhaustion. A state violating static consistency would be excluded unless a repair rule were also supplied.

## A stationary relationship carrying an exact distinction

Use the supplied finite [reversible model](REVERSIBLE.md), with ready double a and terminal output y=Qa. The archived plus reflection has Qy=a and a orthogonal to y. The normalized sums (a+y)/sqrt(2) and (a-y)/sqrt(2) are orthogonal eigenvectors. Their projectors are both fixed by Q. Their relative signs differ. Since a and y have orthogonal chart factors and orthogonal auxiliary factors, tracing out either part removes the cross terms. The reduced chart states agree exactly and the reduced auxiliary states agree exactly. Both reduced purities are 1/2. A global distinction residing entirely in a correlation can therefore be stationary under a nontrivial transformation. Neither vector belongs to the required ready-only sector. The ready double itself changes if Q is applied.

More generally take any finite unitary U with y=Ua orthogonal to normalized a. For every occupied eigenvalue λ, define pλ as the squared norm of the spectral projection Pλ a. The normalized vector vλ=Pλ a/sqrt(pλ) is a stationary ray. Its overlaps with a and y are sqrt(pλ) and λ sqrt(pλ). Hence it has equal positive weight on the two orthogonal directions, with pλ at most 1/2. Since these weights sum to one across eigenvalues there are at least two orthogonal such rays. This is per U. It does not produce one common eigenvector for every U. When both exchanges commute with U and fix a, they also fix these vectors. Eight supplied completions had two to four such rays in the cyclic subspace. Algebraic powers in the eigensolver are a computational device. No physical iteration follows. Stationarity here means invariance of a density operator under that map, with no assertion about intermediate continuous dynamics.

## Reproduction and boundary

Run python3 stationarity.py and python3 stationary_rays.py from this folder with assertions enabled, Python 3.12 and NumPy 2.3.5. Compare [census](stationarity.txt) and [ray results](stationary_rays.txt) allowing numerical rounding. The local audit includes malformed-record, wrong-pin, wrong-move and mandatory-progress controls. The proof and code received a second read-only AI check. No independent external replication, full inherited workflow, or merge closure is claimed. No coupling or spontaneous initiation has been derived.

A decisive challenge would be an inherited constraint that applies already to a valid single configuration, fails for an empty event set, and supplies a consistent physical consequence. Conditional receipts or uniquely selected proposals alone cannot do that.
