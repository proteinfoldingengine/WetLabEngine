# Four individually compatible faces with no common stationary orientation
Stable ID F16/Q02-R28-STATIONARY-FACE-INTERSECTION. Working #395 base 21fd2a4e9ee030d58e470c406acd0ad986f3131f. Predecessor #762 e28ca7e0b6660eb9ceb88047d380967a07f518f7, signed review 8229214773. Prospective scope a2bc6e932ddc2d6cb1cece675d7f5d91b246bab3. Pending independent review.

**Exact counterexample** to the all-triples-to-global implication in the full-support two-block model of §§5.10.14.29, .35, .37, .40. Both blocks have actual rank-three Bloch Grams. Use SU(2) frames U(z)=[[1,z],[-conj(z),1]]/sqrt(1+|z|²). First block z=(0,1+i,1-i,2i); second w=(0,2,-1+i,1+i). All six off-self edges have full support. The Grams are
G=[[1,-1/3,-1/3,-3/5],[-1/3,1,1/9,11/15],[-1/3,1/9,1,-1/3],[-3/5,11/15,-1/3,1]],
H=[[1,-3/5,-1/3,-1/3],[-3/5,1,-1/3,11/15],[-1/3,-1/3,1,1/9],[-1/3,11/15,1/9,1]].

Define the supplied ratio R_ij of the second to first block overlaps, with modulus |(B_j B_i†)[r,s]/(A_j A_i†)[r,s]|. Its phase is t_ij conjugate(c_ji)^r c_ij^s, for i<j, where the positive-ray representatives of (t,c_ij,c_ji) are:
01: (1,1,1);
02: (1,1-i,1);
03: (1,1,1);
12: (3-4i,2+i,13-9i);
13: (1,1-i,1-i);
23: (3+4i,13-9i,2+i).
Normalize every representative to unit modulus. Reverse by conjugate transpose. The rectangular phase factorization means each edge is realizable independently; the independent verifier also explicitly forms the second unitary by multiplying the first overlap entrywise by R and checks its unitarity.

For each orientation b=(e,h), conjugate the first/second lifts when the corresponding bit is 1; denote their entrywise relative phase C^b. Check existence of six unit phases f_i(r) on the three roles by R_ij/ C^b_ij = f_j(r) conjugate(f_i(s)), with phase-only R here. Fix one f=1, propagate along a spanning tree, check all directed entries. Because the graph is connected this is necessary and sufficient; every potential differs only by a common phase. The exact graph checks give the following complete passing sets (not merely selected passing colors):
012: {(0,1)}
013: {(1,1)}
023: {(1,0)}
123: {(0,0)}.
Their intersection is empty. The same fixed global lifts suffice for each face test. By the inherited global-lift classification and potential criterion, no common four-role realization exists. This is stronger than the #762 negative prescribed coloring: here one actual inverse-consistent table exists, all four triangular models pass, and no global orientation does. The explicit witness is reproducible independently of discovery.

**Search reduction.** For each single block and its four face bits, form the five-component boundary defect (four signed products of endpoint ratios and the signed product of scalar fluxes). By the inherited tetrahedral theorem, two colored blocks fit one table exactly when their defects agree, since the relative defect is the quotient. This permits an exact hash join instead of continuous phase search. Local alternative color tests can compare relative face signatures (three endpoint ratios and scalar flux); flipping one bit preserves the signature iff the corresponding individual signature is real; flipping both iff the squared oriented signatures coincide. The search used positive rays of Gaussian integers; of the 720 ordered triples from the preregistered ten points, 624 survive full support and rank three. Their 14 nonuniform bit patterns give 8736 records in 715 defect buckets. The first empty intersection occurs at candidate 674389 of the equal-defect join. The stop is prospective; no count for unvisited candidates is asserted. An initial slower implementation timed out, then exact squared-signature ID caching was used. Independent explicit matrix/potential verification uses no search code. Discovery and witness replays each repeated twice identically. Python3; SymPy required only for the independent check.

**Scope:** finite labeled carrier, two native U(2) blocks, fixed lifts, shared diagonal convention, complete supplied table, and selected block-scalar density are supplied. No new physical state, time, history, interaction, measurement, observer or transformation asserted. The obstruction means the supplied complete table has no such common realization, not that any physically consistent whole must depart. The uniform table from the same two lifts passes globally and permits permanent labeled operators on the same carrier. All chosen block lifts and identity/silent phase preserve rho=diag(3/8,3/8,1/8,1/8) exactly, and inverse conjugation restores every matrix unit; this does not turn incompatible table data into a global state. Identity/silent controls are allowed in the inherited model, not fits to this rejecting table. No physical initiation, adoption or numbered-stage closure. Next falsifier: derive which minimal independent face/edge datum excludes the joint realization and whether any fully consistent, unchanged state can encode the obstruction without requiring an extra simultaneous-realization premise; distinguish contextual consistency from occurrence.

SHA256 search verify.py 6092616a026286972bc2c9f5f73df68b7cd872c2bb58e2efc14479608e997f74; check_witness.py bf75139b2c422a520059b361085eeaf6a699f0bbcf1c8af19fc8a34a24f65cb8; search.txt d4f84b5baa7de1ebce91260d98cac26eec50a7f52a9de38bffa8059467fb28c2; witness.txt b30c7a0055b2e9f454ff406c1a89e4d2f67544e27b13801374925e8e81ccb02a.
