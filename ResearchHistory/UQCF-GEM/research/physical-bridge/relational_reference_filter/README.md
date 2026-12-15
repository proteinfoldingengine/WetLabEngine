# Relational reference filter on the actual earlier carrier

2026-12-14 (MST). Question: can the two earlier informational records establish the physical reference necessary for subsequent transformation, without a separately prepared oriented state? A positive *conditional reference-generation* result and an orientation/operation boundary. Native launch NOT_DERIVED.

## 1. Actual source and custody

Pinned source: [upstream.py lines 31–82](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py) and [predictive_consumer.active_event_projectors](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/predictive_consumer.py) (blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0). The original raw survivor, pointer B and earlier carrier C, has columns i_B tensor n_C and j_B tensor d_C with n=(d+i+j)/sqrt(3) and corrected coefficient matrix L=[[9,-sqrt(12)],[-sqrt(12),5]]/14. Replay reconstructs the original loss-row encoding from unchanged helper projectors and prior I/2 rather than assuming L. The source's weak conditional ray q=(d+i)/sqrt(2) gives columns a_B tensor n_C, j_B tensor d_C, a=(I+P_q)i / ||(I+P_q)i||, weights 9/11 and 2/11, coherence -sqrt(24/605). Common token omitted (factorized on that selected branch). C has nonorthogonal record rays with s=<n|d>=1/sqrt(3).

Original event projectors are P0=I-|d><d|, P1=I-|q><q|, P2=I-|n><n|, with all three normals used in the raw source. Source keeps C in an intermediate joint object prior to reduction; it does not invoke a new filter on C after the weak branch. Shared chart and original selection are source premises.

## 2. One actual native event is an optimal-asymmetric coherent orthogonalizer

Apply the existing P1 to C, not to the original pointer. Exact amplitudes:

    P1 n = j/sqrt(3)
    P1 d = (d-i)/2.

These are nonzero and orthogonal. Conditional local success weights are 1/3 for n, 1/2 for d; aggregate success is 11/28 for the raw original mixture and 4/11 for the focused weak input. Conditional success converts nonorthogonal earlier reference rays to orthogonal ones without an additional prepared orientation state. Complement I-P1 sends both inputs to the same q ray; the inner product survives entirely on this failure branch. (1-1/3)(1-1/2)=s^2 saturates the general two-input heralded orthogonalization inequality, not a claim of optimal average success at the original unequal priors. The coherent isometry with success/failure flag retains all input inner products; conditioning is explicit, not deterministic, and cannot be called information destruction. P0 kills d and P2 kills n: P1 is the only member of this three-element inherited family that preserves both alternatives with orthogonal success outputs. This is a task criterion, not a derived selection or activation law.

The supplied projector word A=P0 P1 gives A n=j/sqrt(3) and A d=-i/2, true coordinate axes, with aggregate success 17/56 raw and 7/22 focused. This is a newly assembled word on C, not the original closure P0 P2 P1 P0, and was not located as a native call.

## 3. A symmetric, chart-free binary reference filter derived from two record effects

Can orthogonalization avoid even P1's extra orientation? In the same source the two complementary projectors N0=I-P0=P_d and N2=I-P2=P_n are available as mathematical operators. Let E=N0+N2. Its nonzero eigenvalues 1+s and 1-s depend only on the overlap s; let Q+ be its spectral projector for 1+s.

    Q+ = E(E-(1-s)I)/(2s(1+s)).
    r = sqrt((1-s)/(1+s)).
    F = I-(1-r)Q+; J=sqrt(1-r^2) Q+.

F,J are positive, F^2+J^2=I, so they define a legitimate two-outcome instrument. Neither named C axes nor extra phase convention enters: this prescription is covariant under simultaneous conjugation of the two record projectors, symmetric under interchanging them. On the records F^2 has eigenvalues 1 and (1-s)/(1+s), and <n|F^2|d>=s-(1-r^2)(1+s)/2=0. Both success weights equal eta=1-s=0.422649730810374; J sends them to a common ray with probability s. More generally any equal-success C-only heralded operation orthogonalizing two pure states of overlap s has eta<=1-s (inner product carried by failure, bounded by Cauchy--Schwarz in a coherent isometry), so this symmetric filter saturates the established unambiguous-discrimination bound. No priority claim for that bound.

For either reached code V=[a_B tensor n_C,b_B tensor d_C] with a,b orthogonal, V^dag (I_B tensor F^2) V=eta I. Consequently (I_B tensor F)V/sqrt(eta) is an isometry on the entire two-column code: every coherent coefficient matrix, including entanglement with untouched references, is preserved in the new orthogonal-reference encoding upon success. Success probability is independent of the encoded logical state. In fact the failure branch is also a proportional isometry on this code, because the pointer columns stay orthogonal; failure merely loses distinguishability on C alone. Together the coherent flag dilation preserves arbitrary joint quantum information, not just observed populations.

New orthogonal C effects F N0 F/eta and F N2 F/eta provide a binary read of the two retained occurrences on success. They are derived operators, not a located reader in the inherited code. The operation F itself requires joint spectral/linear combination of both projectors; no invocation, coherent implementer, success consumer, or autonomous coupling located. Bare resolved words of P0,P2 and N0,N2 cannot substitute: the very first outcome either kills one record (P0,P2) or makes both collinear (N0,N2), and following linear operators cannot undo that for a common successful branch. This is a no-go for that word interface only, not for general physical operations or for destructive measurement-and-prepare.

## 4. Exact distinction between binary reference and full coordinate frame

The survivor leaves C invariant under S that swaps i_C,j_C but fixes d_C,n_C. S fixes both record effects N0,N2 and the entire pre/post-weak survivor (including correlations with B). It does not fix P1: q has squared weight 1/4 outside span(d,n), in the (i-j)/sqrt(2) direction. Any rank-one complement projector with a normal inside span(d,n) leaves at most one direction there, so cannot orthogonalize both nonzero outputs; a normal perpendicular to that span leaves both inputs unchanged. Thus a covariant rank-one-projective orthogonalizer of this form cannot be prescribed from the survivor alone; the actual P1 supplies the missing direction.

For A=P0 P1 the focused success output tau has mutually orthogonal pointer-conditioned C coordinate labels j and i. Applying S on C only yields tau' supported on disjoint joint columns, hence D(tau,tau')=1. The survivor data are identical, so any deterministic or nonzero heralded prescription covariant under S with invariant flag must output an S-invariant success state sigma. Triangle inequality then gives D(sigma,tau)>=1/2, sharp on all invariant states by (tau+tau')/2. The chart-free F is S-invariant and escapes this bound by producing its orthogonal reference inside span(d,n), not by reproducing those oriented j,i outputs. This is an independent-C-frame ambiguity; source's P1 and shared identification break it. No contradiction with the earlier [jointly rotated contractivity obstruction](https://github.com/proteinfoldingengine/WetLabEngine/tree/c6281d27cc326f80ecf7de5290b2e917321c747c/ResearchHistory/UQCF-GEM/research/physical-bridge/chart_independent_obstruction) for a prescribed universal exchange.

## 5. Replay and verdict

Run OPENBLAS_NUM_THREADS=1 python replay.py from this directory. 271 checks, max absolute residual 1.05e-15; unchanged hash-pinned projector helper, independently reconstructed loss-row source, six coordinate permutations and 24 complex common co-rotations of carrier AND apparatus. No assertion of physical active rotation invariance for a fixed apparatus or unchanged invocation of the upstream program.

DERIVED: the two surviving record projectors determine a chart-free binary reference filter, with optimal symmetric success and an isometric surviving code; the original P1 is already an asymmetric orthogonalizer if invoked on that carrier. RULED OUT: exact full coordinate-reference extraction under surviving S symmetry, and coherent success via individual resolved words restricted to P0,P2 and their complements. SUPPLIED: surviving record custody, availability of the two original operator effects (not merely state rays), filter/word contact and success flag, the proposed read, choice of when and whether to invoke. Neither the operator algebra nor the state alone has provided a native sequence that consumes this reference and initiates the exchange; geometry and physical time not derived. Next search native operations for coherent spectral combination or flag custody on same provenance and separate reference admissibility from launch. Independent review requested.
