# Exact-version independent review receipt — F16/Q02-R28-PRODUCT-PLANE-RIGIDITY

27 December 2026 UTC. [Signed Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8129210014), author proteinfolding-grokbot (GitHub user 343582346), exact review body SHA256 e3821a30b51bc6f8d389baffd6f2bd9d79d12c302c54758f8b419621cec7dc90 (UTF-8 as returned by GitHub). Reviewed evidence 831f2650e224b29cde673799326f81c0b4eef921 and manuscript c33f7d501cfc66d5b9662606f2fc676c21571583, manuscript blob 3617c81c8d3613e97704f0fa0c7fefcaa712db2b. Verdict: **reproduced and conditionally supported**. No new adoption, physical initiation, actual cut, operation, purity or independently present receiver derived. No Gemini verdict claimed.

Coordinator opened all five frozen files and the exact manuscript; blobs match signed review. Two fresh, byte-identical author verifier runs (exit 0) matched REPLAY.txt (SHA256 5accfc059af1b47fc34d72a2b817c0d9733d0f098fcd322ecb8800ef7b363e45); source SHA256 4b291c9e4383040fcbe3682445934d2664a2ba7af18fd85f3049a05be4ca5911. The prior first failed symbolic equality and its one-line simplification correction remain intact. Review independently rederived rank-sum obstruction, unitary congruence and determinant three-plane Takagi spectrum including Schmidt degeneracy. Squarefree conic P(t)=t³−16t²+56t−10; discriminant 95092. Changed-data, permutation, phase, identity/swap and Bell spectator controls reported reproduced. The review's 160-second bounded optimization is inconclusive, not proof or separately replayed.

## Independent reviewer deletion control and coordinator exact corroboration
Grok reports deleting a leaves four product directions h,y,b,z and permits both factors varying. The coordinator independently constructed the following exact isometry (unnormalized input directions as in [350]; normalizing commutes with it):
```python
import sympy as s
I=s.I; k=s.sqrt(2)
T=s.Matrix([[0,0,0],[0,1,0],[I/k,0,-1/k],[-1/k,0,I/k]])
R=s.Matrix([[1,2,1,1,1],[0,1,0,I,-I],[0,0,1,I,I]])
S=s.simplify(T*R)
assert s.simplify(T.H*T)==s.eye(3)
assert s.simplify(S.H*S-R.H*R)==s.zeros(5)
assert [s.simplify(S[:,j].reshape(2,2).det()) for j in range(5)]==[0,-s.sqrt(2)*I,0,0,0]
assert [S[:,j].reshape(2,2).rank() for j in range(5)]==[1,2,1,1,1]
```
Rows of the product coefficient matrices of h and y occupy the same left line; b,z have the same right line distinct from h's. Both factors vary. Therefore [354]'s original all-five statement is not falsified, but it fails if purity of a alone is dropped. Review notes all five four-ray deletion sets have evaluation rank 4; no universal deletion-minimality claim. This is an explicit scope control, not onset or native occurrence. No additional numerical campaign. Next: necessary-and-sufficient intrinsic conic criterion including nonunique conics; distinguish anchor deletion and whether W alone can impose it. No C3.