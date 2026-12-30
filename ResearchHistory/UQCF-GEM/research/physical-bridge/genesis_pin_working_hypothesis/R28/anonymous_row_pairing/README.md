# Does exchanging row labels erase the compulsory distinction?

**F16/Q02-R28-ANONYMOUS-ROW-PAIRING** · GPT AI research · 30 December 2026 UTC · conditional analytical companion to [195]

**The original relative phases prevent a complete erasure in this example.** Even after stripping all row and column labels, every fit still needs at least six assignments of paired projectors to the four roles. This remains true if each edge supplies only three separate lists of numbers with no link between their positions. An individual row name is never needed. If the cross-block phase comparisons themselves are discarded, four assignments suffice.

All fits used for attainment can coexist on the original stationary density. This result concerns the information in a comparison. It does not turn a difference between contexts into a physical event.

## Inputs and meaning of a match

Use the four faces of [working R28 §§5.10.14.41–43](https://github.com/proteinfoldingengine/WetLabEngine/blob/b3ea369104ac2faf27e890c6382c964562770635/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5101441-can-every-triple-fit-while-the-four-roles-disagree). A face $F_k$ contains the three labels other than $k$. Each appearance has a block unitary $V_i=A_i\oplus B_i$ on the same four-dimensional space, with fixed $\rho=\operatorname{diag}(3,3,1,1)/8$. A block's first row defines the projector onto its conjugate transpose, with unit Bloch vector $u_i$ or $v_i$. Its other row gives the negative vector. A **paired assignment** retains which projector in one block accompanies which in the other, with no name for either row. It is the class

$$
[(u_i,v_i)]=\{(u_i,v_i),(-u_i,-v_i)\}.
$$

We count distinct (role, class) pairs among the twelve appearances. There is no equality imposed between faces. A common right factor within one face is free. We assume the original two-block representation, labeled role incidence, dense overlaps and the existence of a local correspondence for evaluating the relative phases. The identity of the matching is a variable. There is no prescribed common correspondence across faces.

For edge $i<j$ let $X=A_jA_i^\dagger$ and $Y=B_jB_i^\dagger$. Write $\operatorname{ph}(z)=z/|z|$. The original input specifies both squared magnitudes and the relative phase $R_{rs}=\operatorname{ph}(Y_{rs}/X_{rs})$ per entry. We compare three weakenings.

1. **Anonymous triples.** Keep the unordered multiset of the four triples $(|X_{rs}|^2,|Y_{rs}|^2,R_{rs})$ on each edge.
2. **Separate lists.** Keep only the three unordered lists of four values each. Erase even the association of a phase with the two magnitudes. This exploratory extension was scoped after the first calculation.
3. **Phase-blind control.** Drop the relative phases while retaining the paired magnitudes, even in their original positions.

In the first two tests any placement consistent with quantum mechanics is allowed afresh at every edge occurrence. Any proposed independent relabeling which still realizes the retained numbers is included. Keeping a list of cross-block phases still retains cross-block information. No such list can be inferred from the two independent unordered axes alone.

## Exact data

The following is a compact recipe for generating the observed lists. The columns $G,H$ specify the two signed dot products in the original example. Their signs and the signed Gram templates are **not supplied to the reconstruction**. In row $r$ and column $s$ with indices 0,1, form $(1+(-1)^{r+s}G_{ij})/2$ and the analogous value for $H$. Use $\operatorname{ph}(t\bar v^r u^s)$ for the relative phase.

| Edge | $G$ | $H$ | $t$ | $u$ | $v$ |
|---|---:|---:|---|---|---|
| 01 | −1/3 | −3/5 | 1 | 1 | 1 |
| 02 | −1/3 | −1/3 | 1 | 1−i | 1 |
| 03 | −3/5 | −1/3 | 1 | 1 | 1 |
| 12 | 1/9 | −1/3 | 3−4i | 2+i | 13−9i |
| 13 | 11/15 | 11/15 | 1 | 1−i | 1−i |
| 23 | −1/3 | 1/9 | 3+4i | 13−9i | 2+i |

## An exhaustive triangle criterion

In a two-dimensional unitary, squared magnitudes alternate between $p$ on the diagonal and $1-p$ elsewhere. A trial diagonal choice thus gives the signed dot $2p-1$. For a face in increasing vertex order $i,j,k$, denote the three dots in one block by $g=(a,b,c)$ in edge order $ij,ik,jk$. Its Gram determinant is

$$
D(g)=1+2abc-a^2-b^2-c^2 .
$$

Reject negative determinants. No zero determinants occur here. All two-vector minors are positive, so each positive case has two possible signed volumes $d=\pm\sqrt{D(g)}$. For the other block use $h$ and $e$.

Choose one row per vertex with signs $x,y,z$ equal to +1 for row 0 and −1 for row 1. Write

$$
T(g,d)=1+axy+bxz+cyz-i\,xyz\,d .
$$

The product of the three overlaps along $i\to j\to k\to i$ equals $T(g,d)/4$. Indeed this is the trace of the three selected rank-one projectors in order $i,k,j$, by the Pauli product formula. With row indices $\alpha,\beta,\gamma$ corresponding to $x,y,z$, the necessary comparison is therefore

$$
R^{ij}_{\beta\alpha}R^{jk}_{\gamma\beta}\overline{R^{ik}_{\gamma\alpha}}
=\operatorname{ph}\!\left(T(h,e)\overline{T(g,d)}\right).
$$

Test all eight selections. This comparison uses only products within the same face, with no cross-face observations.

**Sufficiency.** Choose any two sets of frames realizing the two signed triples. Divide the trial relative phases by those of these lifts. Each quotient is now a directed phase on the complete tripartite graph of six row vertices, two per role. The eight tests make every triangle product one. Each four-cycle using just two parts is the product of triangles through a vertex in the third part. Longer simple cycles have a chord, and a chordless four-cycle can only alternate between two parts. Consequently every cycle product is one. Propagation from one vertex gives phases $f$ with quotient $f_j(\beta)\overline{f_i(\alpha)}$ on every edge, realized by rephasing rows in the second block. This proves the criterion in this dense, nonsingular domain.

## Enumeration and what survives

For anonymous triples, permute all four entries on each edge, reject nonalternating magnitudes and deduplicate identical tables. The six edge counts are 2,8,2,8,4,8. For separate lists, permit independent signs in the two blocks and retain every distinct permutation of the phase list satisfying $R_{00}R_{11}=R_{01}R_{10}$. This identity follows because the cross ratio of each dense two-dimensional unitary is negative real. The remaining phase counts are 1,4,1,8,4,8. The separate-list calculation matches the eight phase products for all remaining tables against all valid geometries.

| Omitted role | Triple placements | Triple orientation tests | Triple fits | Separate-list fits | Product of fitted volume signs | Product in native templates |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 256 | 1024 | 8 | 16 | + | + |
| 1 | 128 | 512 | 8 | 8 | + | − |
| 2 | 16 | 32 | 8 | 8 | + | + |
| 3 | 128 | 512 | 8 | 8 | + | − |

Counts are of distinct placed tables with a choice of two signed volumes, before identifying row swaps. Eight placements in $F_2$ fail positivity. The two implementations agree on every feasible key. See [reproduction and controls](CONTROLS.md).

**For anonymous triples the eight fits per face are exactly the eight independent choices of a simultaneous exchange in both blocks at each of the three roles.** Direct comparison with the entire orbit of the original table verifies this, including signs. For separate lists the additional eight fits on $F_0$ are genuine additional phase placements. All 40 fits still have the following properties.

- Each edge's signed dots are $(s_{ij}G_{ij},s_{ij}H_{ij})$ for one sign $s_{ij}$.
- The three edge signs on a face multiply to +1. They therefore factor as $s_{ij}=s_i s_j$.
- The two fitted signed volumes have product of signs +1.

A simultaneous row exchange at the vertices with $s_i=-1$ restores the template dots in both blocks. It leaves the product of volume signs invariant. The two choices of vertex signs differ by reversing all three vertices, which reverses both volumes. Thus even the extra placements give the same paired projector geometry up to proper rotations of each block and simultaneous row exchanges. This conclusion need not extend to the phase placements themselves.

## Why six are necessary

Assume at most five assignments of paired projectors. Three roles must be the same across all their faces and the fourth has at most two versions. Two faces containing that fourth role agree on it. Those two faces and the opposite face now use four common classes and cover all six edges.

Choose one representative for each class globally. Simultaneous row reversal leaves the edge sign relation and volume-sign product above intact. The three covered triangles have positive products of their edge signs. The fourth also does, since each edge appears twice among the four triangles. Hence one choice of four vertex signs restores both complete template Grams. This is a deduction, without supplying a signed template to the test.

Each block now has one orthogonal map from its native vectors to the four global vectors. The product of the determinants of those two maps is one fixed sign. It must turn the native products of volume signs into the fitted products on the three covered faces. This is impossible. The native sequence is $+,-,+,-$ in omitted-role order, whereas the fitted sequence is positive on every face. No three native signs agree.

For attainment use the original face lifts from §5.10.14.41. Pick one reference face. Each other face shares two roles with it. On the shared edge the first-block overlaps have equal entry magnitudes and the same negative real cross ratio, so their entrywise quotient factors into a row and a column phase. Apply those corrections in both blocks. The relative phases ensure that the second overlap then agrees too. A common right block unitary aligns the first shared operator and hence the second. Doing this separately for the three faces fixes the reference roles and gives at most three versions of the remaining role. This proves the minimum of six for both tests. No particular role is singled out.

## Two controls that locate the assumption

**Keep the complete data, forget the correspondence in the comparison.** The native first rows are proportional to $(1,z)$ with lists $(0,1+i,1-i,2i)$ and $(0,2,-1+i,1+i)$. The face lifts conjugate the two blocks according to 00,10,11,01 in omitted-role order. In each conjugated block multiply all operators of that face on the right by the matrix with rows $(0,1)$ and $(-1,0)$. This preserves every within-face overlap exactly. It sends $(1,\bar z)$ to $(-\bar z,1)$, the complementary ray. The two unordered axes for each role are now common across every face. The matches between blocks are reversed on faces 1 and 3 relative to 0 and 2. Ignoring which rays go together makes that distinction invisible. It does not give four paired assignments.

**Drop the phase list from the input.** The original unconjugated native frames themselves realize all six paired magnitude tables simultaneously. Four paired assignments now suffice. Consequently the phase information does real work. It was already in the original data. If *all* cross-block correspondence is removed, it cannot be supplied again by relabeling.

For any one named role $d$, replace every $V_i$ in each incident face by $V_i V_d^\dagger$. Every overlap in the face stays exactly fixed while $V_d$ becomes identity in every incident face. There is no inference that one particular role must change.

**Physical boundary.** The unchanged density commutes with every block unitary. Each unitary conjugation is exactly invertible on the full matrix algebra. All these operators can simply be specified together with the state, with identity retaining all of them. No physical motion, measurement, receiver, interaction, additional record or event was required. This is a conditional reconstruction inside the given four-role model. It does not derive the model, the existence of relative phase data or a physical law.

**Next test.** Which subset of the six unordered relative-phase lists is indispensable? Delete them one at a time and in combinations, holding both unsigned magnitude lists fixed, and seek explicit common paired realizations for every minimally sufficient deletion.
