# A third role reverses the required cut while the entire first failing pair stays fixed

The previous [source discriminator](SINGLE_SOURCE_RELAY.md) changed the x/y custody itself. Here the two histories agree on every x and y edit, original owner, current holding and grade. The same binary gluing call fails on the same operands. An earlier transfer of the separate reference role s changes which member of the untouched pair must be removed for one-edit repair. After that repair the unmodified nested worker transfers opposite originals at both remote tips. [Registered protocol](REFERENCE_REVERSAL_PLAN.md)

## Intervention and the first actual failure

Use the earlier five-role relay on the fixed seven-site tree, with B the source leaf and A the parent of U,V. All roles begin with one original at every site. Prepare the following holdings by legal pruning and re-entry: R holds all five roles, A holds x,y,z, U and V each hold x,y, Z holds z, B holds x,y,s, C holds w. As previously, w once occupied B and was removed; x at B has been emptied and restored, and y at B still has its original.

The only difference between the two preparations is where s loses and regains an incidence. To control for software stage, temporarily gain s at C in both arms. Lose and regain s at C in one arm, or at B in the other; then remove the temporary s at C in both. The same role/sign word (+s,−s,+s,−s) takes four edits. Since the original at C had already moved, its second loss is empty. The B loss transports B's original s to R. No x or y original moves in this intervention. The comparison is made only after both arms have returned to exactly the same membership table.

A passive trace observes the original v16.23 positive glue_many call in role order x,y,z,w,s. Its first binary call receives x and y on the same ordered sites R,A,U,V,B. Their grades and overlap projections are (3,2,1,1,0) and (2,2,1,1,1) in both arms. The same binary instruction raises the same ValueError for incompatible overlap sources before the fold processes s. The full outer caller was supplied every role's grades; a new reader of its inputs could distinguish the preparations. The failed binary operands, their discrepancy, and the exception alone cannot.

| Reference s at B | Sole omission leaving compatible grades | Only successful one-edit repair | Source transfer | Subsequent first cuts on U and V |
|---|---|---|---|---|
| Its original is present | x | Cut x at B | Empty packet | Both send their x originals to A |
| Its original previously moved to R | y | Cut y at B | B's y original goes to R | Both send their y originals to A |

At B the three held grades are (0,1,1) or (0,1,0) in the order x,y,s. In either case one holder disagrees with both others about the mass in that leaf. Removing that holder resolves both conflicts. A gain cannot eliminate the old discrepancy, a loss at another site leaves B's claims intact, and dropping a majority holder leaves one disagreeing pair. The test also checked all 19 legal signed neighbors in each arm with the original operations.

## Recovering the cut from successful gluing of the other roles

There is an order-independent mathematical construction using the archived positive gluing operation. Omit one role at a time. Any repair editing just role i leaves the other roles unchanged, so they must already admit a common nonnegative source. This makes failure of the complement a conclusive exclusion.

Suppose exactly one omitted role i has a compatible complement and the remaining views cover the whole carrier U. Their common source c is unique: at every v in U a view holding v fixes the total in that subtree, and subtraction of the child totals fixes c(v). With H the view of i and g its current grade, form the residual d = g − P(U,H)c. The full family currently fails to glue, so d is nonzero. For a legal leaf loss at v in H, the changed grade agrees with c precisely when the push of d to H without v vanishes. The lossy projection sums v's value into its parent. Thus the residual must have support exactly on v and its parent with opposite coefficients. This condition, together with ordinary loss legality, suffices: the same c then projects to every resulting grade. The lower site of the residual identifies v. A zero gain cannot restore compatibility, since projecting a compatible extended source back would give the former incompatible grades. These statements require the stated single-edit grammar and full-cover, unique-success conditions for this decoder; no single edit is promised for general data.

In the two arms, the reconstructed residual in order (R,B) is (+1,−1) for the x loss and (−1,+1) for the y loss. The former edit relinquishes a zero-valued claim while moving no original; the latter delivers a real unit. The general calculation permits both signs. The code obtains each source from the compatible complement and checks that exactly the same source is returned after the repair.

## What information must reach a decision?

For a leaf with three holders, each independently capable of keeping its original or losing and restoring the incidence, suppose exactly one holder has a different positive/zero flag. With no other discrepancies, the minority role is the single-edit answer. No fixed pair of those holders' histories suffices in general. Keep the two observed flags opposite and switch only the third; the minority switches between the two observed roles. All three labels are independently excisable at this shared leaf, and empty re-entry restores the same membership. This is an indistinguishability result for an interface missing the third role and any summary of it. A distributed implementation could convey the missing information by a jointly maintained record. No lower bound on the size of that record beyond distinguishability of these two cases is claimed.

The stock v16.52 paths from the pre-repair states agree across arms for each of the two fixed palettes tested. After the respective repairs, B has only the reference and the surviving color. The latter is B's sole common role with A. Its promotion in the existing nested worker produces the two opposite original-bearing receiver cuts shown above. Each path passes the independent v16.52 verifier. The comparison uses an external composition of the gluing tests, source edit and normalizer invocation. No trace shows the thrown exception executing a membership deletion, and the one-edit repair obligation is supplied. The benefit of the counterfactual is to specify exactly what a proposed native repair interface would have to acquire beyond its failed binary read.

[Executable check](reference_reversal.py) · [Exact operands, common sources and packets](reference_reversal.json)

From the repository root with Python and SymPy:

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
python -B "$audit/reference_reversal.py" "$PWD" | diff - "$audit/reference_reversal.json"
```
