# A two-row condition behind every true trigger

## Statement

Use any finite rooted tree and ancestor-closed rows in the [atomic rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cce0d93cb482f4882621176db26fbd4873fd4fe/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L5-L28). Suppose withdrawing v from row A is legal and triggers at its parent. Take **any** other row B containing v, which exists by union preservation. It is possible to vary B alone by adding some siblings of v already present in A, so that the same withdrawal from A is still legal, the initial cover numbers are unchanged, and the trigger becomes false.

A minimal such extension has a stronger property. For each added sibling w, withdrawing v from A and w from B gives two legal edits that can occur in either order. Each alone leaves the parent's cover unchanged. Together they raise it by one. This gives a logical dependency among four current configurations. The construction of adjacent configurations does not posit a physical operation adding siblings.

## Proof

Let t be the initial minimum number of rows covering all active children of the parent. A true trigger means every original minimum cover fails after removing v from A. The new minimum is exactly $t+1$, since adding B to a former optimum suffices. All other parents' minima are unchanged. See the [endpoint count proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/c31733cb2ac0ae8857ee192214b0d930417af425/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_relational_consequences/PATH.md).

Let M consist of the children of this parent present in A but absent from B. These are siblings of v. Adding any subset of M to B preserves ancestor closure, since B already holds v and its ancestors. The union does not change. Added vertices are tips in B, since none could already have descendants in B. Their addition affects no other parent's child-cover test.

Adding all of M makes B cover every child covered by A. Thus a minimum cover can omit A, by substitution if necessary. Removing v from A is then quiet. In particular M cannot be empty in the original triggered case.

Take an inclusion-minimal subset E making the edit quiet. The subset need not be unique. To see what happens at all intermediate choices, let $f(L)$ and $g(L)$ be the minimum covers before and after withdrawing v from A when $L\subseteq M$ was added to B. Then

$$
f(L)\le t,\qquad f(L)\le g(L)\le f(L)+1.
$$

If $f(L)<t$, any optimizing cover must use B and omit A. Otherwise it also covered the original chart, since A already supplies every new child. Such a cover survives the withdrawal, so $g(L)=f(L)$. In particular, whenever the withdrawal still triggers, $f=t$ and $g=t+1$.

For any $w\in E$, the proper subset $E\setminus\{w\}$ still triggers. Adding w can lower its after-withdrawal minimum by at most one, since one may restore the old coverage of w by adding A, which still contains w. Hence $g(E)\ge t$. Quietness gives $g(E)=f(E)\le t$, so both equal t. This also proves that quietness persists under further additions from M, since g cannot increase and a strict fall of f below t already implies quietness. The one-pass removal of redundant witnesses in [square.py](square.py) is therefore valid.

Write X for the absence of v from A and Y for the absence of w from the enlarged B, holding the other added siblings present. Each withdrawal is legal independently of the other. The missing vertices remain covered by the opposite row. The resulting values are

| X | Y | Local cover |
|---:|---:|---:|
| 0 | 0 | t |
| 1 | 0 | t |
| 0 | 1 | t |
| 1 | 1 | t+1 |

Thus the mixed difference is exactly one. If the original local minimum already attained the global maximum h, the same table holds for h. Otherwise the local change is hidden from h. This explains the 21 true triggers in the scan that do not raise h. In general the comparison charts can have repeated rows, which the atomic function allows even though the initial enumerator uses distinct rows.

## Scope

The theorem concerns the inherited definition of a trigger. It proves the existence of a comparison with a second record. It does not require that comparison to be the actual history. If E contains more than one sibling, reaching the original B from the enlarged B would require removing all of E. The four corners for a single pivot retain the other additions. The original response is compared separately to the enlarged response.

The [all-source replay](square.txt) tests each other holder in 5,693 instances and checks every pivot of the selected inclusion-minimal extension. For the previous 20 charts it also checks minimum cardinality against all smaller one-row additions keeping distinct rows and the initial local and global cover numbers. The sizes reported for the wider enumeration use a deterministic search order and are not claimed to be globally minimum.
