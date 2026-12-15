# Global distinguishability leaves joint correlations and relative signs free

Exploratory follow-up to 210ebc0350c50ec7b1c1061b5bb1e45d0cdcbe5d. See REVERSIBLE_PROTOCOL.md. Run python3 reversible.py with assertions enabled (NumPy 2.3.5 used). Compare reversible.txt allowing for floating-point rounding. The full unitary extension and fixed inverse test extend the original protocol. No independent review or integrated workflow closure.

## Assumptions and minimal auxiliary dimension

Two participants, two leaves x,y, each held by A, B or both. The nine nonempty-holder configurations are orthonormal basis states by assumption. Require all inputs with the auxiliary record initially 0 to end with exactly one holder per leaf, reachable by archived atomic withdrawals. This gives four terminal chart states AA, AB, BA, BB in leaf order. An isometry on all nine inputs requires 4d >= 9 for an auxiliary space of dimension d. Three levels suffice below. Minimality is conditional on this terminal requirement, input universe and tensor product. The archived rules do not supply that space. Their unextended finite deletion-only unitary obstruction still applies.

## Exact family

Use orthogonal auxiliary tags 0,x,y. Write S=(AA+BB)/sqrt(2), D=(AB+BA)/sqrt(2), E=(x+y)/sqrt(2) on tags. Choose real a,b with a squared plus b squared equal to one.

* Terminal inputs retain their state and tag 0.
* For one duplicated leaf l, retain the fixed singleton and output b times the same-holder endpoint minus a times the split endpoint, with tag l.
* For two duplicated leaves output (a S + b D) tensor E.

These columns have norm one. Terminal outputs are separated by tag. Single-duplicate columns have distinct tags or disjoint endpoint support. Their inner products with the double-duplicate column vanish by ba-ab=0. Thus all input inner products are preserved, including superpositions. Both holder and leaf exchanges commute with the map when tags transform with leaves. All occupied chart endpoints are inherited legal descendants.

For a full unitary let J embed inputs with tag 0, V be the columns above, R=J-V. Each changed column of R has squared norm two and they are mutually orthogonal. The other columns vanish. U=I-R R† is therefore a reflection with UJ=V. It commutes with both swaps. Its inverse can restore memberships, beyond the inherited deletion-only dynamics. Every such unitary preserves global distinguishability, including with an untouched reference.

## What differs

From the same doubly duplicated input, same-holder probability is a squared and expected terminal cover is 2 minus a squared. Each leaf separately has fair holder probabilities. At a=1/sqrt(2), b=±a, all four terminal probabilities are 1/4. Each participant has reduced state I/4 on the four local subsets because the other participant has the complementary subset. The tag state is E in both. The two global outputs are orthogonal. These marginal equalities are for the specified input.

A supplied symmetric Hadamard on S,D gives cover one versus two with certainty. Post-hoc stronger test uses the same inverse U+ on both. It returns the plus output to the doubly duplicated input. The minus output equals the equal superposition of the four plus single-duplicate output columns, so the same inverse returns a uniform coherent superposition of the four single-duplicate inputs. Both reset the auxiliary tag to 0. Stock atomic accepts four individual withdrawals in the first case and two in every supported configuration in the second. This is a basiswise count. No measurement or native invocation is derived. The inverse is a supplied reference interaction and requires access to the auxiliary record.

For the phase pair, on this input the difference resides entirely in the joint participant state, since the tag factors out. A single change of basis applied consistently to preparations and comparator preserves the predictions. Comparing both with one fixed operation is essential. No claim that Genesis physically selects that comparator, a sign, a preferred q, or the quantum lift itself.
