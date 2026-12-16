# Does sharing generate its own distinguishability demand?

UQCF-GEM • 16 December 2026 • Mathematical investigation pending independent review

**Finding.** Sharing can make a distinction invariant under every permitted relabeling, even when isolated pair descriptions lose it. The compatible alternatives already have room for that distinction. No requirement to occupy both alternatives, execute a comparison or change state follows.

## What is supplied

Use [exact reciprocal covers](../kl_mutual_cover/README.md) and the [shared-row model](../kl_shared_reciprocity/README.md). The rooted tree, record slots and which slots share an edge are given. An edge requires reciprocal minimality. Coverage alone would allow duplicates. A slot is the same record wherever it occurs. We first fix tree labels and allow every record permutation preserving the graph. An isolated edge is treated as unordered, with no access to the rest of the graph. These are structural comparisons. No physical reader is assumed.

## One shared bit

Let 1 mean a row contains the only nonroot leaf, and 0 mean it contains only the root. Each reciprocal edge contains exactly one 1. Two edges meeting at a record give exactly 010 and 101 in path order. Either isolated edge has unordered content {0,1} in both cases. The record belonging to two edges is intrinsically identifiable. Its membership distinguishes the two cases even after exchanging the ends. The observable is a function of an existing row once its role is known. There is no need for a new memory cell.

Independent flips of the two isolated edges are not generally permutations of the joined structure. The distinction arises because preserving the overlap restricts relabeling. A reader already informed which endpoint is shared could see it locally. This is different from the previous relative sign, which disappears from every proper reduction. Here diagonal memberships suffice.

## Demand versus capacity

For n positive nonroot leaves write d = 2^n. Exact reciprocal rows are indexed by the subset x of leaves they contain, with ancestors implicit. The joined assignments are (x, complement x, x). Each edge projection is a bijection onto its d ordered alternatives. The full local ranges are realized simultaneously with d joint alternatives. Their independent product d² counts mutually inconsistent assignments too.

The paired unordered descriptions yield d/2 profiles, each with two completions. Any lossless specification of which joined configuration holds, given that isolated profile, requires a binary distinction in the worst case. The membership of the shared row already distinguishes the two possibilities. This is a requirement on faithful description, with no distribution assumed. In the orthonormal chart representation the compatible subspace has dimension d. The two completions per profile permit one binary alternative, with no overload. No lower bound on the entropy of the actual state follows. A single definite chart or a phase-free diagonal mixture satisfies the constraints unchanged.

Allowing tree exchanges can reduce this count. On the prior two-branch tree, simultaneously exchanging branches gives three joint classes and two isolated profiles. The complementary split assignments coincide under branch exchange. The full-versus-empty center survives. The one-leaf example has no leaf label choice at all.

## When does the distinction survive?

As a generalization take a connected simple graph of records, at least one edge and a common nonempty leaf set. Each edge complements its endpoints' leaf strings. Along a path they alternate, so an odd cycle admits no assignment. In a bipartite graph each side has a common string and the opposite side its complement. There are d assignments. For fixed tree labels, the two completions of an isolated profile are equivalent exactly when a graph automorphism exchanges the two sides. This follows because the strings differ and the sides are the two color classes. A four-record path has such a reversal. The three-record path does not.

In the one-leaf case even equal total membership does not eliminate the effect. Join one row to three others, then give two of those neighbors one additional neighbor each. Both color classes have size three. Occupying one side gives occupied degrees {1,1,3}, the other {1,2,2}. The membership of the unique degree-three row distinguishes the cases. Every isolated edge and total membership agree. This graph is a control, not a resource needed for the three-row example.

## Scope and verification

An odd cycle rules out exact reciprocity on that fixed graph. It cannot by itself supply an occurrence. A compatible graph forces correlations such as equality of the outer rows, yet permits an unchanged assignment. There is no derivation of independent preparation, a physical comparison, compulsory phase or autonomous initiation.

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` here with SymPy and Python 3.10+. [Code](check.py) reuses the [prior audit](../kl_mutual_cover/check.py), [enumerator](../kl_branch_origin/scan.py) and [stock rules](../kl_leaf_access/stock/atomic.py). [Exact results](results.txt) count 84 nontrivial rooted tree shapes through seven vertices and 771 connected labeled simple graphs on two through five rows. The graph check enumerates assignments and permutations directly. Counts are structural and carry no statistical weighting.
