# Strict pruning does not select this receiver

## Result and scope

There are genuinely nonidentity, symmetry-respecting strict algebra reductions that leave the tested receiver unchanged. This strengthens the earlier identity-channel control: accepting that a pruning event actually occurs does not determine which retained relation that event uses.

These are constructed countermodels to that implication, not newly discovered native launch mechanisms. They do not refute an additional law that already specifies this receiver and its event. They also do not replace the original coherent quiet family with the larger family of definite labelled records.

The unchanged v15.11 `ontology_continuity_audit.py::pinch` was executed on every one of the 81 full-space matrix units. Its original source Git blob is `8871e50f19322adbb62f34ea3837ba8e6cb16c8b`, at authority commit `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. The projectors used below are supplied countermodel parameters.

## 1. A strict pinching which leaves the receiver untouched

On the existing nine-dimensional record/carrier pair, let

\[
E_j=|j,j\rangle\langle j,j|,\quad E=\sum_jE_j,\quad Q=I-E=S+T.
\]

Here \(S\) is the intact coherent writer range and \(T\) its disturbed orthogonal partner inside \(Q\). Define

\[
\mathcal L(Y)=QYQ+\sum_jE_jYE_j.
\]

Its Kraus operators are \(Q,E_0,E_1,E_2\). They are orthogonal projectors summing to identity. Therefore the channel is completely positive, trace preserving, unital and idempotent. It is covariant under every simultaneous permutation of the three record and carrier labels.

Its image algebra is exactly \(M_6\oplus\mathbb C^3\), of dimension 39, strictly smaller than the 81-dimensional full matrix algebra. For example, it kills the nonzero operator \(|0,0\rangle\langle1,1|\). This is a real algebra reduction.

Nevertheless \(\mathcal L(Y)=Y\) for every \(Q\)-supported input. In particular it fixes both the archived quiet state \(z=VHV^\dagger\) and the disturbed fixture \(Z=(z+\Delta_R z)/2\). The disturbed weight remains \(1/4\), and the existing carrier readout remains \(485/3888\). It preserves all carrier populations on the full domain.

Three binary pinchings with retained projectors \(I-E_j\) reproduce this channel in each of their six orders. This is a composition identity. It does not derive the supplied projector list or its occurrence.

**Owner condition:** the initial reduction from \(M_9\) to \(M_6\oplus\mathbb C^3\) creates central sectors. It is not presented as a transition satisfying the separate central-owner inclusion condition (C).

## 2. A strict reduction that does satisfy the central-owner condition

Take the actual old algebra to be \(A_0=M_6\oplus\mathbb C^3\) and define

\[
\mathcal M(Y)=QYQ+\operatorname{Tr}(EY)\frac E3.
\]

A complete Kraus family is \(Q\) together with the nine operators \(|i,i\rangle\langle j,j|/\sqrt3\). This is a unital CPTP idempotent map, with image \(A_1=M_6\oplus\mathbb C I_3\).

The actual strict inclusion has dimension \(39\to37\). The new central projectors are \(Q,E\), and \(E=E_0+E_1+E_2\). Hence \(Z(A_1)\subset Z(A_0)\). This transition merges three existing owners and preserves the relevant central-owner condition. The map is the trace-preserving conditional expectation onto \(A_1\), with its usual inclusion back into the common ambient matrix algebra.

The entire \(Q\) block is unchanged, so both archived fixtures and their receiver readouts are again fixed. Unlike the first pinching, this merger does change carrier populations for some \(E\)-supported inputs; only its \(Q\)-domain preservation is claimed.

The original source pinching implements this merger by first pinching into \(Q,E_0,E_1,E_2\), and then pinching the \(E\) block in a mutually unbiased Fourier basis while retaining \(Q\). Equality was checked on the complete 81-element operator basis. This numerical composition check supplements the exact Kraus and image-algebra proof.

The range algebras are also the correctable algebras. The first channel's Kraus products span the block-projector algebra, and the merger's Kraus products span \(\mathbb C Q\oplus M_3\); taking their commutants gives the stated image algebras.

## 3. Faithfulness on the actual algebra

Use

\[
\omega=\frac{3S+T+4E}{24}.
\]

It is normalized and positive definite, with eigenvalues \(1/8,1/24,1/6\) on the three sectors. It is stationary for both maps and nontracial already on the actual \(M_6\) block of \(A_0\). Each old \(E_j\) owner has grade \(1/6\), and the merged owner has grade \(1/2\).

The archived \(Z\) is not faithful on \(A_0\), because its \(E\) weights vanish. It cannot be silently substituted for a faithful actual Genesis state. For a faithful actual input retaining the relevant carrier coherence, use \(\rho_*=(Z+\omega)/2\). This state is positive definite and fixed by both maps. Its carrier off-diagonal is \(-1/54\), and its unchanged receiver readout is \(1529/7776\).

The first draft used \((Q+2E)/12\). Independent review correctly observed that this reference, although nontracial on \(M_9\), is tracial when restricted to \(A_0\). The frozen calculation uses the corrected reference above and explicitly checks noncommutation with an \(A_0\) matrix unit. The faithful \(\rho_*\) control was also added before freezing.

## 4. What is established

The exact image identities, complete Kraus families, covariance, owner merger and faithful stationary witnesses establish:

> Strict pruning, including an owner-preserving strict reduction, does not by itself require a response at this particular receiver.

This is not an archive-wide impossibility theorem or verification of every Genesis premise. A rule selecting a different joint face could move the receiver, as the companion one-use calculation demonstrates. The missing implication is the correspondence between the occurring event and that particular accessible joint operation.

Run `python check_strictness.py`. The script compares exact image spans, rather than dimension counts alone, verifies the complete matrix-unit universes and records the original-source numerical residuals. `results.json`, `run.stdout` and `run.stderr` retain the executed result. The separate agent review is in `review.md`.
