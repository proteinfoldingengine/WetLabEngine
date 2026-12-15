# Address from provenance, limits of one emitted pair, and the launch question

Conditional result for the [archived nine-slot replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py#L40-L80). Run OPENBLAS_NUM_THREADS=1 python address.py next to stock/. No extra input files. The hash-checked stock module executes first. Independent review pending.

## Which information is available?

In the archive, S=I−P_z is the earlier surviving plane, q=(x+z)/√2 is the focused ray, and the reflected line g_x is defined by exchanged(x,u,z). At this focus the address projector follows from the relation

    P_x = S P_q S / tr(S P_q).

This is independent of the phases of q and z. For an arbitrary opening the formula gives the surviving component of q if nonzero. It reproduces the archived address only if that component is parallel to the archived x. The archive also uses fixed x on other rays, so this cannot be substituted across the full ray ensemble without changing the model. If q is inside the surviving plane it need not be an opening, and if perpendicular the denominator vanishes. No general routing law follows.

If the exact conditional density σ and q are known, the support of K_q^−1 σ K_q^−1 recovers S for a full-rank prior on S, since K_q=(I+P_q)/√2 is invertible. This is an inference from a density description. No physical support oracle is granted. The common operator/carrier chart used in exchanged is retained. The 80 frame tests transform the entire construction coherently.

## What if only the one resolved record and carrier survive?

Take the actual focused history X and its coordinate-swapped control Z interchanging x and z everywhere. The latter is a relabelled test, not another observed event in the original fixed run. Both have the same q, token and density 55/56. X requires g_x and Z requires g_z by the same provenance prescription. Hold external coordinates fixed for the processor. Supplying which permutation occurred would supply the answer.

The three coordinate exchange lines are mutually orthogonal and annihilate the intact writer. Each resolved state has weights (1/33, 1/33, 0) on (g_x,g_z,g_u). Thus choosing the only occupied line cannot work. The symmetric product of all three reflections fixes the intact writer but gives population increments (2/33,2/33,−4/33) in z,x,u, changing both destinations. It is an authored control using the coordinate triad. The stock X reflection alone gives (2/33,0,−2/33).

### Exact deterministic channel obstruction

Let t be the common token. The two inputs have identical coefficient density

    M = [[45,−√120],[−√120,10]]/55

in orthonormal columns (t⊗v_i,t⊗u), where v_X=(z+3x)/√10 and v_Z=(x+3z)/√10. The cross Gram matrix of the column pairs is diag(3/5,1). The two prescribed joint reflections leave the first columns alone. The reflected second columns have mutual overlap 1/3 because the exchange lines are orthogonal and each squared overlap with t⊗u is 1/6. Their overlaps with the first columns stay zero. The output cross Gram is therefore diag(3/5,1/3).

For cross Gram C diagonal, normalized column sums and differences give orthogonal even and odd bases (omit zero columns). The density difference in these bases has off-diagonal block 2 B with B=√((I+C)/2) M √((I−C)/2). Trace distance is 2 times the nuclear norm of B. For two columns this is 2√(tr(B†B)+2|det B|). The result is

    D_in  = 4√87/55                          ≈ 0.678355
    D_out = 4√(887+198√2)/165               ≈ 0.828160.

A single deterministic quantum channel on the pair cannot increase trace distance. By triangle inequality, at least one joint target incurs trace-distance error ≥(D_out−D_in)/2 ≈ 0.074902. This also excludes coherent routing without an explicit label under the same access assumptions. A fixed independent ancilla does not help. A correlated provenance system is outside this result.

For equally likely histories the maximum success of a forced binary guess is (1+D_in)/2 ≈ 83.92%, by projecting onto the positive part of the density difference. An error-free guess with abstention can succeed with probability 18/55 ≈ 32.73%. The two conclusive effects are 5/8 times the projectors onto normalized 3x−z and 3z−x, tensored with record identity. These exhaust the equal-prior optimum: the wrong state's support includes u, so each conclusive effect compressed to the common-token space must lie on its indicated line. Symmetrizing the coefficients preserves mean success. The sum of the two projectors has maximum eigenvalue 8/5. This diagnostic measurement is supplied and may disturb its input.

### Carrier-only scope

For the original two mixed histories the reduced target distance is 0.605697, below the input distance. The joint proof does not exclude reproducing only those two carrier outputs. If the same rule is required for all full-rank priors on the respective surviving planes, take (1−ε)P_u + εP_x or (1−ε)P_u + εP_z. As ε tends to zero the inputs coincide but the prescribed carrier outputs differ by trace distance 1/3, with 1/3 population routed to different destinations. The replay checks two positive ε values. These are modified priors, not the original calibration.

## Launch audit

The archived pair routine computes and returns a joint state. The caller independently supplies x to exchanged, then passes g and the joint state to transfer or pinched. It explicitly tests identity on the same pair. The fixed reflection can be quiet on intact emissions and active after resolution without a separate trigger measurement, conditional on contact. Neither pair nor the support equation invokes that contact. No automatic activation, separate physical scheduler, general prohibition of autonomous dynamics or five-leg result is established. The next test is whether the earlier S remains available as an actual operation at the same boundary, rather than reconstructed from a known preparation.
