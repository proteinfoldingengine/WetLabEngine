# Execution history and retained numerical failure

The contract was committed and read back at 54c7ba9a2625bd777fab1276873f14114834a2a5 before new scientific execution. The independent exact verifier passed its first normal scientific run. Its expected optimized-Python rejection is separate.

The first production source replay genuinely failed at the unchanged Julia builder for M=J, g=1: unitarity residual 6.172263166117231e-09 exceeded the frozen 2e-12 threshold. The original script and log are preserved as replay_run1.py and execution_run1_RED.log. This is not a passing run or an expected rejection.

Before the second run, replay.py was changed only to support collecting every already-contracted gate after a numeric failure. The formulas, inputs, canonical universe, source bytes and thresholds are unchanged. The --continue-after-numeric-failure option records all failed gates, marks affected rows, writes the complete diagnostic output, and still exits nonzero if any gate fails. It does not turn failure into success. Default behavior still stops at the first numeric failure.

This diagnostic continuation resolves the remaining risk of unexamined cases in the frozen domain; it is not a parameter search or a new physical hypothesis. An exact mathematical pass does not certify the floating source at the failed threshold. No source repair has been applied in this audit.

Independent review found that the production output stored all first-shift rates but did not separately record the contracted full-shift pointer commutators. A later targeted supplement, verify_shift_pointer.py, completed those existing gates on the same six saved contraction matrices and unchanged pinned shift builder. All 18 named pointer checks passed at 2e-12, with maximum residual 0. The supplement pins the saved results.json SHA256 and source Git blob. It adds no contraction, strength, depth or threshold and does not rerun or resolve the failed unitarity/covariance gates. Its first execution and output are retained separately.
