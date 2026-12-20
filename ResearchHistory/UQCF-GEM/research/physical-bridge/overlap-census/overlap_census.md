# When two flexible triples fix their union

F16 / Q02–Q03 · 19 December 2026 Phoenix · Conditional deduction and exact enumeration · Independent review pending

Use the [six projectors and triple certificates](../overlap-rigidity/overlap_rigidity.md) of PR #418. They are normalized columns (1,a,b) with a running through 1, i, (3+4i)/5 and b running through i, −i for each a. Each selected edge fixes the full operator difference in common coordinates. Candidate states may be mixed. Subtracting the edge equations makes the displacement constant on each connected component. Hence a component is fixed whenever it contains 123, 124, 134, 136, 234 or 245, even if none of the edges within that triple was selected.

For the converse, the script checks a nonzero common traceless Hermitian displacement on each of 1256, 1456, 2356 and 3456 by exact positive leading principal minors. For 135 and 246 the displacement is (P₂ − vv†/2)/3 with P₂ the second coordinate projector and v=(1,0,b)ᵀ. It exchanges the two diagonal weights in the plane spanned by v and the second coordinate. The shifted states remain trace-one Hermitian projectors. Every subset inherits the corresponding displacement. Checking all 63 nonempty subsets shows each either contains a certified rigid triple or lies within one of these six flexible sets. This proves necessity for this family.

All 80 overlapping rigid/flexible triple pairs fix their union. Of unordered flexible/flexible pairs sharing one label, 40 of 40 fix their union. For two shared labels, 22 of 46 do and 24 do not. For example 125 and 235 jointly fix 1235 because it contains 123. In contrast 125 and 156 can move together inside 1256. Overlap size alone does not decide rigidity.

Of 32,768 simple labeled graphs, 26,720 fix the entire configuration. In 864 there is no rigid triple with two selected internal edges. The path 1–2–5–3–4–6 is one. As a separate count, subtract disconnected graphs by the component of vertex one. With G(n)=2^(n choose 2), c(n)=G(n)−Σ binom(n−1,k−1)c(k)G(n−k) for 1≤k<n. This gives 26,704 connected graphs. A disconnected fixed graph must split into rigid triples 136 and 245, each with four connected graphs. This adds 16.

The unchanged family always works. If only distinctness matters, replacing every ρ by (ρ+I/3)/2 preserves distinctness and moves every projector. No edge choice, correspondence, activation or interaction follows from this census.

Run python overlap_census.py with the sibling overlap-rigidity folder present. Python 3.12.16 and SymPy 1.14.0 were used with assertions enabled. Compare stdout to overlap_census.txt. The graph recurrence shares the triple classification with the enumeration.
