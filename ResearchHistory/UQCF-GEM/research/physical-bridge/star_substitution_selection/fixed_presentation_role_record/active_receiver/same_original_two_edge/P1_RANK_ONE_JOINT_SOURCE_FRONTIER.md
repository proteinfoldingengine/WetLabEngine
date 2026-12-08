# Stock rank-one normalization can recover every point separately but not together

## Statement
On a fixed rooted tree of the v16.53 grammar, start with a valid full-cover table, every role at the root, every internal target rank one, and a fixed supplied palette order P. Consider a successfully completed normalization. Let J be the first role's **initial** view. Under the inherited grade interpretation (common initial scalar source, P1 transfers on losses, empty gains), the terminal joint reader reconstructs the P1 push of the source onto J, with zeros on the remaining ambient sites. Consequently an original source is reconstructed faithfully **at this canonical endpoint** iff its support lies in J.

Across all successful palette orders, the jointly recoverable source sets are the downward closure of the initial views of the roles that actually appeared first in a successful order. If every role can appear first successfully, the union of those initial views is the full site set by initial cover. That yields pointwise recoverability, not necessarily recovery of a mixture. This makes a source-census limitation exact for actual stock membership paths.

## Why the original code preserves exactly that past information
For arity two or three at rank one, the stock worker expands the current children, calls the subtrees with the first role first in their local palette, then removes only excess later roles from each child root. For arity four at rank one, the preliminary child call sees the first role first whenever it is already present. The inherited root expansion/contraction targets a common singleton equal to that first role, so it never clears or removes it at a child root. Clearance can add proper descendants to the first role, but may not erase its holdings, since only the role whose root is being cut is cleared. The last child call again preserves the first role. The leaf base case is immediate. By induction, once a site belongs to the first role at entry, no primitive edit removes that incidence; the first role's intersection over all frames is exactly its initial view J.

The canonical endpoint has the first role covering the full tree and all other roles root-only. For the first role, the continuous-view P1 formula (equivalently, no removals of its initial values and only zero writes at new memberships) gives its local grade as stated. Other roles have the same total at their common root, so glued reconstruction equals that full first-role output. This argument concerns stock **support** execution plus separately attached grade rules, not stock grade capture or an existing operation that chooses order from source information.

## Exact stock counterexample
Take a binary root with one binary child 1 (leaves 2,3) and one direct leaf 4. The two starting role masks are [27,15], both target ranks 1. Role 0 initially has leaf 4 not leaf 2; role 1 the reverse. Each unchanged stock six-edit run verifies at zero excursion. The joint terminal reader accepts in all these cases, but its accepted grade is not always the original:

| Supplied order | Unit at 2 | Unit at 4 | Half at 2, half at 4 |
|---|---|---|---|
| (0,1) | shifts to 1 | faithful | becomes half at 1, half at 4 |
| (1,0) | faithful | shifts to 0 | becomes half at 2, half at 0 |

These are all orders for two roles. Half-and-half is not recoverable **at either canonical endpoint**, although both individual point placements are recoverable across the two order choices and initial source is jointly readable before the normalization. No claim of impossibility across arbitrary paths or transient frames. An independent rank-one four-child regression confirms the same initial-first-view rule on that other worker branch. The replay verifies the original path and invokes the original v16.23 reader on exact formal grades for all one- and two-site controls; the original membership routine does not invoke this reader.
