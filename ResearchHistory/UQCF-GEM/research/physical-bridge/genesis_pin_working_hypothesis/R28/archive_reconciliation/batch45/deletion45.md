# Each of the five histories matters

Use exactly the five positive histories, common product flags and conditional next-gate targets in the [threshold proof](threshold45.md). Fix a skip flag supported on one basis vector and a return flag with probability d on its orthogonal complement. At **d = 13/20**, every four of the five requirements admit a common test. Each subset gets its own test. The full five do not. This proves inclusion-minimality of this witness. It does not optimize the number of histories over different preparations or other flag models.

## Omit a return

On the pointer plane L write M as (h,y,t), representing [[h,y/√3],[y/√3,t]]. For a pointer state (a,r,b) in the convention of the threshold proof, its conditional pass rate is ah + 2ry + bt. Impose the two retained equations. The [exact search](deletion45.py) first found feasible matrices at d = 125/192. The same matrices work with the slightly smaller value 13/20 shown here. This is a sufficient value, with no claim of optimality for any four tests.

| Omitted return | h | y | t |
| --- | ---: | ---: | ---: |
| A | 77/156 | −9/26 | 1/4 |
| B | 29/48 | −13/64 | 1/8 |
| C | 4961/8256 | −707/2752 | 1/16 |

For each row, both M and dI−M have nonnegative diagonals and determinants. Use identity on the carrier x block. On the z block use M/d only for a conclusive flag and zero otherwise. All unused blocks may be zero. This realizes M on returns and passes both skip tests. The omitted rate differs in each case.

## Omit a skip

Ignore the flag. On carrier z use the pointer block H restricted to L, namely diag(2/3,0). All three returns have the required rates. If label 4 is omitted, use I−H on x. Label 1 then gives 1/2. If label 1 is omitted, use I on x, giving 1 on label 4. Off-diagonal carrier blocks vanish.

[Five exact witnesses](deletion45.json) · [Prospective test](scope.md)
