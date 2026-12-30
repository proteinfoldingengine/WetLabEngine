# Scope of the intrinsic center question

24 December 2026 · F16/Q02-R28-INTRINSIC-CENTER · working §§4.19.5–6

Scientific baseline 25cea6b617d3ca747e0a015337da05de58280634, following #575 and #578. This records the planned checks after exploratory derivation and before the integrated replay. No new physical event, historical recovery, adoption, or claim of priority.

1. Can internal scalar relations alone decide whether a finite family of density matrices excludes the maximally mixed state on its joint support? No supplied support dimension, orientation, receiver, transformation, ordering of events or clock. The given family, finite quantum state model, trace and ordinary convex mixtures remain premises.
2. Compare two triples indistinguishable on each labeled pair, including pair spectra. Test a nonzero triple moment, relabeling, padding, repeated inputs, singular minimizers, an inactive state and the original four-state tetrahedron. Separate a fixed ambient center from a center defined on occupied support.
3. Test adding an unchanged auxiliary. Identify when exclusion persists under every encoding exactly recoverable on the family. Keep an intrinsic noncommutation witness separate from actual change. Seek a control showing why a static test cannot initiate an event.
4. A centered positive witness, an excluded zero witness, a pair-level rule deciding both triples without support data, or a reversible centering of the excluded pure triple would falsify the corresponding result. Numerical or symbolic examples supplement the proofs.

Implementation note. A development run first failed the spectator marginal check because the block sum reused the earlier column index j instead of summing diagonal blocks (i,i). The error was in the verifier. The corrected script tests both partial traces and the three trace distances. The mathematical claim and thresholds were unchanged.
