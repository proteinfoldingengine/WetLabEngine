# When does each record require the other?

UQCF-GEM · 16 December 2026 · Mathematical investigation pending independent review

**Result.** The existing coverage rule forces a least partner for each row. Sometimes each row is exactly what the other requires. In every such pair on a nontrivial tree the rows differ, yet the pair itself can remain unchanged. All these pairs lack even one legal strict withdrawal.

## Assumptions and meaning of existence

Use the [inherited rules](../kl_leaf_access/stock/atomic.py) on a finite rooted tree V. The two record slots, tree, ancestor closure, root in each row and requirement to cover V are inputs. Duplicated memberships are allowed. No incidence budget, minimality demand, dynamics, time index or endpoint enters the derivation. A row can exist separately as an ancestor-closed set. Necessity below means necessary to complete the same global cover with two rows. It does not explain why two physical records exist. With unrestricted extra records, missing content could be distributed among them.

## Deriving mutual dependence

Write A(X) for the root, the vertices in X and their ancestors. For a legal row R, define

$$C(R)=A(V\setminus R).$$

Every other row T completing R must contain each missing vertex and its ancestors. Conversely that inclusion suffices. Thus

$$R\cup T=V \iff C(R)\subseteq T \iff C(T)\subseteq R.$$

C is the intersection of all possible partners and is itself admissible. It is a mathematical lower bound, with no minimization rule imposed on nature.

Let L be the nonroot leaves. Any missing vertex lies above or is a missing leaf, since R is ancestor closed. Therefore

$$C(R)=A(L\setminus R),\qquad C^2(R)=A(L\cap R)\subseteq R,\qquad C^3(R)=C(R).$$

The pairs with **exact reciprocal necessity**, T = C(R) and R = C(T), are precisely

$$\big(A(B), A(L\setminus B)\big),\quad B\subseteq L.$$

There are $2^{|L|}$ ordered pairs. Exclusive coverage of leaves follows for these pairs. Ancestors can be shared. Across all covers leaf duplication remains legal. For at least one nonroot leaf, C has no fixed row because that leaf would have to be both present and absent. This excludes equal partners. There is no requirement that a row become its partner.

If a row strictly exceeds its lower bound, a deepest extra vertex has no child in that row and occurs in the partner. Its withdrawal is legal. Conversely, any withdrawal from a row equal to its lower bound violates coverage or ancestor closure. Hence exact mutual necessity is equivalent to having zero strict withdrawals. This equivalence is a diagnostic. It does not require a withdrawal when one is available.

## An unchanged witness

On 0–1–3 and 0–2–4 take R = 013 and T = 024. Neither alone covers the tree. Each forces every entry of the other, given the root convention. The distinct pair already satisfies both equations. The archived factor checker accepts the same pair at both ends with an empty list of steps. This is a consistency check, without promoting the checker to a law of motion.

Among all 25 covers, four are exact reciprocal pairs. All eight configurations from the [previous investigation](../kl_static_conflict/README.md) with seven memberships have one legal withdrawal each and none is exact. For instance 013/0124 permits removing 1 from the second row. Demanding exact reciprocity at seven would make that class empty. Requiring the removal would add a physical assumption.

## Quantum control

Use the previous orthonormal chart representation. The equal superposition of the four reciprocal pairs has four equal squared Schmidt coefficients of 1/4 in the two-row embedding. Thus it has two bits of entanglement entropy and is invariant under row swap and branch exchange. Equal amplitudes supply a counterexample, not a derived preparation. Identity preserves the entire state and all global distinctions.

More generally any pure superposition of reciprocal pairs has squared Schmidt coefficients given by the chart weights because different leaf subsets give distinct rows on both sides. Row exchange symmetry of the density pairs equal weights on complementary subsets. For a nontrivial tree every weight is then at most 1/2, so the entropy is at least one bit. The symmetric superposition of 013/024 and its reverse attains it. Dropping symmetry permits a single product chart. Dropping purity permits a symmetric separable mixture. These are conditional correlation results.

## Boundary for initiation

Every satisfiable static constraint on a complete configuration admits that same configuration unchanged. A relation can exclude equal *parts* without excluding an unchanged *whole*. Treating C as a compulsory successor would add exactly the missing physical rule. An empty solution set supplies no physical starting configuration. This leaves open a theory deriving an additional constraint linking physically distinct occurrences.

## Reproduction

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` here with SymPy and Python 3.10+. [Script](check.py) uses the [existing enumerator](../kl_branch_origin/scan.py) and hash-checked stock code. [Output](results.txt) covers all 85 rooted tree shapes through seven vertices, including the root-only case, and all ordered legal row pairs including repetitions. Every reciprocal pair was tested for zero withdrawals and accepted unchanged factorization. The general proof does not depend on this cutoff.
