# Track Q v60 exact certificates (2026-12-06)

Run from this directory after copying mechanisms.py and model.py from ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/ (inherited, unchanged). cert_verify.py needs only the Python standard library; cert_make.py, witness_make.py and c.py need numpy and scipy (HiGHS); sympy_crosscheck.py needs sympy. Order: cert_make.py, cert_verify.py, witness_make.py, witness_verify.py, sympy_crosscheck.py.

Local hand derivation, not Gemini reviewed. SUPPLIED→DERIVED: none.

sha256:
- 8ecd7705bc097be8839847b62c0a4ab0c923ab6b6286e410c68a46027337c54a  cert_verify.py
- 6e06499dc3df62022ed216b1361404734c055f0610c1a978c881da9dbfc293b3  cert_make.py
- 2a25bfc880b524a563867820eac01093851b21488b1327a6cea67f07a3356a66  exact_certificates.json
- c613b47ac1df55a6214932485eb8154a0a1a66dde76a7f2964055eae9353beed  exact_verify_report.json
- 3b3489255c9b143846169b6f0254ae10f070004d0d68c5b2da574c2613937c94  cert_verify_stdout.txt
- c224b273de922e62be032161db6b51081d00fa18ccb0c1022173091f90cab1d3  witness_make.py
- 0ad1e5fbcd219747d5e36f6782703b4941d7345682766dde75a0a67baf8030cb  witness_verify.py
- 5cbf1814197053e03e935aa074b604109d9b16359e55205eed6019933023561f  pair_only_witnesses.json
- cc969f9a8cd15934378693cdf8c8bbf4a2b23b33c6f9ee1a5255cbb9d00e1c04  pair_only_witness_report.json
- d65604fd34e7a9a3eb3117fe9d3191542f299cd394bc31ae4e9b6e847fe41baa  witness_verify_stdout.txt
- 3713f3f98d95f3ec39a125d672ffff503870fd7144daf393f1866f572214e93b  sympy_crosscheck.py
- a7f8ecab6d2e9805e8677383736edc124b7e2c03e59b286ca86ac7230d1ec335  sympy_crosscheck_stdout.txt
- 10ec4d055ab5534a3c80cd44c10f0f13428e2f418a7452376f43b20d640b939f  c.py
- f72440136e4a980065e4ff3de3709fca751dc5a7191c49b049db0de58ffe1903  c_stdout.txt
