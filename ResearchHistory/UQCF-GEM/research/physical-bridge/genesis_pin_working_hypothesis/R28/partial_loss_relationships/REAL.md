# When can the numerical target be omitted?

In the [four-stock sector](OVERLAPS.md), write p=Tr(R†A)/√a, q=Tr(V†A)/√b. The following two relationships suffice.

1. The anchor has equal squared projections onto the normalized R and V rows, |p|²=|q|².
2. The two scalar overlaps are relatively real, Im(conj(p)q)=0. For example, this follows if a common conjugation fixes the three flattened vectors A,R,V. A common real representation of all rows suffices.

These imply q=±p. The Gram identity then gives |p|²=|q|²=gb/(L+M)=200/16569 without supplying any numerical projection level, and the rank pair is (2,1). Conversely partial loss implies both relationships. The two real signs in OVERLAPS.md show independent full-rank realizations with either response ordering.

**Neither relationship alone suffices.** Here are two controls. In each case the missing pointer row is reconstructed from the residual Gram as in OVERLAPS.md.

- Equal projections without relative reality. Take e=1/10000, r=t=v+e and d=(L+M)e/(4k²r). Set p=√r and q=√(r−d)+i√d. Then 0<d<r and k²|p²−q²|²=(L+M)e>0. The rank pair is (2,2).
- A common real representation without equal projections. Set F=9k²/16, G=L+M/4, r=(G−√(G²−4Fgb))/(2F), p=√r and q=p/2. The identity Fr²−Gr+gb=0 supplies the required residual determinant. The rank pair is again (2,2).

Both are rank-six examples with the 30 original probabilities, all seven full stocks, exact logical Gram and signed K, and the second full null. Run python3 -B exchange.py with SymPy. The [output](REPLAY.txt) includes the earlier [overlap checks](overlaps.py). These controls separate two independently testable properties. They do not derive a symmetry from the original probabilities. In this sector, supplying their conjunction is mathematically equivalent to selecting partial loss.
