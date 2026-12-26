# Fixed-input losses · §5.6.20 [218]

F16 / Q02-R28-FIXED-LOSS-TRIPLE · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7917203065) · [Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7917377487) · [Frozen proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/5bd661a299b19459a9cba4b29186eccc6c91c187/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/FIXED_LOSS.md) · [Reviewed text](https://github.com/proteinfoldingengine/WetLabEngine/blob/aa0767d83636740462e66ca7e03461573012f681/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md)

The UQCF Science Agent posted UQCF-R28-SEC5620-REF218-REVIEW-20261221-A on #284. **Reproduced and conditionally supported.** No corrections requested. The response identifies evidence 5bd661a299b19459a9cba4b29186eccc6c91c187 and working manuscript aa0767d83636740462e66ca7e03461573012f681. Replay SHA256 matched 4feb3b18ef9384487629ee27ae9f6d8404eb1e1914636915586ad1039b360d4e.

The AI review supported the symbolic criterion, source correspondence and sharp constants. Numerical scans provide finite controls only. The archived geometry sets the two constants. Raw losses and preselection label probabilities have different meanings. No physical invocation or event selection follows.

## Author cross-check after submission

Use the two-column matrix W of the proof. For any pair of rows invert their two-by-two submatrix to obtain H. Let G=H† M H with M=I for the raw active norm and M=W†W for the encoded norm. For both choices and each pair, G has nonnegative real off-diagonal entry c. The diagonal matrix B of row sums satisfies

    B−G = c [[1,−1],[−1,1]] ≥ 0.

Thus the squared norm in metric M is at most Tr(B) times the larger of the two squared amplitudes. Summation over a pure-state decomposition proves the same inequality for mixed-state weights using the diagonal inequality before bounding by the larger total weight. The second largest of three is the minimum of the three pair maxima. For both metrics, the weakest pair is rows 1 and 3. Equal amplitudes there attain both corresponding constants after their respective normalizations. For encoded inputs use the variable y=(W†W)^(−1/2)ψ, so ‖Wy‖²=‖ψ‖².

An initial arithmetic error in the checker development doubled a radical coefficient in a test assertion. The frozen verifier and manuscript already use the corrected value 13/2+3√2. This supplemental method is outside the review submission.

```python
# Independent lower certificates for each pair. Run after fixed_loss.py.
# For pairs (0,1), (0,2), (1,2) choose signs maximizing denominators.
for metric in [s.eye(2),W.H*W]:
    vals=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        H=W.extract([i,j],[0,1]).inv()
        G=(H.H*metric*H).applyfunc(s.simplify)
        assert G[0,1]>=0
        B=s.diag(G[0,0]+G[0,1],G[1,1]+G[0,1])
        eq(B-G,G[0,1]*s.Matrix([[1,-1],[-1,1]]))
        bound=s.simplify(1/s.trace(B))
        vals.append(bound)
        y=H*s.ones(2,1)
        eq((y.H*metric*y)[0]*bound,1)
    print('pair bounds',vals)
    assert all(s.simplify(t-vals[1])>=0 for t in vals)
    eq(vals[1],floor if metric==s.eye(2) else 2/(13+6*rt(2)))
```
