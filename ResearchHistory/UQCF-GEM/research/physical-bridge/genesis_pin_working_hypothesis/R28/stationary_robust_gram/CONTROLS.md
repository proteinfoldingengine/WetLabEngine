# Controls and reproduction

Run OPENBLAS_NUM_THREADS=1 python verify.py (NumPy, fixed seed 811). Compare output to REPLAY.txt. Two author replays share one environment. 3493 numerical equality and inequality assertions; maximum equality residual 1.110e-15. General result follows analytically, not from sampling.

- Ranks 1 through 5, uniform/nonuniform priors, coherent and CQ random states; skip sampled states whose occupied marginal rank is not the target (pure source states cannot have memory rank above 4). Exact probe evaluated on every source matrix unit. Controlled restriction uses a common random output unitary and a noncontrolled unitary on the unoccupied complement. Check inverse on full state, full unitarity, pair overlap identity, both inequalities and global bound, all 24 simultaneous source permutations for each tested state. Coordinate relabeling is not a physical operation.
- Exact n=8 stationary witnesses of ranks 1,2,4 for the joint encoded covariance, marginal rank four, including coherent states. Same tuple admits a never-invoked interpretation; identity on the state leaves it unchanged but fails the E01 probe.
- All asserted positive-label and exact-channel premises are supplied. There is no approximation to the probe in the analytic theorem. No optimality claim for the lower bound. No physical invocation, adopted-edition change, CI, or numbered closure.
- Local verifier SHA256 863f328344ecc0df23e6c96c7bf4f44650ec4c5c2114fdbdb890c54c55dc6dfa; replay SHA256 45c2a5d803d06101b49e39d94899c27e33650b9bee8d324d85b1f0640a275ec3.
