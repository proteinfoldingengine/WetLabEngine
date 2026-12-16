# Can conservation exclude stationarity?

UQCF-GEM · 16 December 2026 · Research note, pending independent review

## General test

Take any admissible description x. Derive any family of quantities q_i from it, allowing the index set itself to depend on x. Preserving each existing value requires q_i(y) = q_i(x) for every relevant i. The assignment y = x solves all equations at once. The two variables are logical slots with no clock. The same proof works for relations among many records by keeping the entire tuple fixed, including all pairwise distinguishabilities. For quantum observables use the distribution of each separately. A joint classical value assignment is unnecessary.

More generally, the intersection of any family of reflexive constraints is reflexive. If instead simultaneous definite values are demanded and no state admits them, there is no admissible input. Neither case derives an occurrence. This result covers preservation alone. A balance law tying a difference to a separately derived nonzero current, for example, would require a further argument for that current and its effect.

## Test using the same memberships

Follow the [eight-cycle investigation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7770697775) and [previous conservation audit](../kl_exclusive/README.md). The inherited tree has branches 0–1–3 and 0–2–4. Two ordered ancestor-closed rows cover the tree. There are 25 configurations and 40 directed single withdrawals. Restrict to seven total memberships as a test class. Eight configurations qualify. Zero withdrawals stay within this class. No within-class operation is inferred from that rule.

Treat the eight configurations as orthonormal. Join pairs at minimum nonzero membership bit distance (two). This choice gives one cycle with exactly two perfect matchings. S projects onto configurations where leaves 3 and 4 occur in different rows, T onto those where both occur in one row. Define Z = S − T. Matching F crosses these classes on every edge. Matching G stays within them. Use their unweighted permutation matrices as comparisons. The quantum representation, distance criterion and use of these matrices as candidate observables are modeling choices. No edge is executed.

For example, 013/0124 pairs under F with 01/01234 and under G with 0123/024. H exchanges rows and J exchanges tree branches. Both symmetries commute with all three comparisons.

## Incompatibility comes from the memberships

F² = Z² = I and FZ = −ZF because each F pair has opposite Z signs. This survives arbitrary edge phases with conjugate reverse weights. If f and z are the two means, squaring fF + zZ gives (f² + z²)I. Nonnegative variance implies f² + z² ≤ 1. Thus the two variances sum to at least one. No state gives both sharp values.

There is a second conflict. Direct enumeration gives G = SHJ + TJ and (FG)² = H. Hence F and G anticommute on the H-odd subspace and commute on the H-even one. Giving F a common unit phase across classes and G independent signs ε and η on the two classes changes the square to εηH. This second conflict depends on the sign convention. The first survives it.

For a pure density ρ and either involution M, the rank-at-most-two difference ρ − MρM has nonzero eigenvalues, when present, ±√(1 − ⟨M⟩²) by its trace and trace of the square (tr of the squared difference equals twice that radicand). With D half the trace norm,

$$\min_{\rho\ \mathrm{pure}}\max_{M\in\{F,Z\}}D(\rho,M\rho M)=1/\sqrt{2}.$$

The variance bound gives the lower bound. A positive eigenvector of (F + Z)/√2 within any joint H,J sector attains it. This measures hypothetical applications. It predicts no displacement in the absence of an application.

A mixed state invariant under both conjugations can exist. Commutation with Z makes it block diagonal and F identifies the two blocks unitarily. Their spectra repeat, each has weight one half, and purity is at most one half.

## Conservation gives a different answer

Test exact unitary conservation of F and Z on all inputs. Equality of expectations for every input implies U†MU = M by polarization, so U commutes with each M. In particular F itself reverses Z and fails this test. Invariance under applying F is an extra demand.

Add the model symmetries [U,H] = [U,J] = 0. For signs h,j the projector P = (I + hH)(I + jJ)/4 has rank two. PS and PT each have rank one. Commuting with Z leaves two phases in that sector and commuting with F equates them. Thus U is scalar in each sector. The full commuting matrix space has complex dimension four, independently checked by linear equations.

Every density confined to one sector is therefore stationary under **every** such U. In particular PS is pure and stationary even though F alone takes it to the orthogonal PT. P/2 is the unique density in that sector invariant under F and Z conjugations together. Relative sector phases can change cross-sector coherences. Dropping the extra symmetries still leaves identity available.

## Scope and reproduction

The two comparisons come from one set of memberships. Nothing here requires both to be conserved physically. Even imposing that stronger condition leaves stationary solutions. To advance initiation, exhibit an independently justified relational consistency condition that admits a solution but excludes every unchanged assignment. Check that distinct records have not simply been required to differ by definition.

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` here with Python 3.10+ and SymPy. [Code](check.py) imports the adjacent [enumerator](../kl_branch_origin/scan.py) and its hash-checked [withdrawal rule](../kl_leaf_access/stock/atomic.py). [Exact output](results.txt) includes all pairs and 36 phase/sign controls. This is a finite mathematical test, with no empirical or independent validation implied.
