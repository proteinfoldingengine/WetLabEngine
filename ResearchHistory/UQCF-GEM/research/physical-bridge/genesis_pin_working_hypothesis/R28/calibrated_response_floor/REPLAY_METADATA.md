# Exact author replay receipt

Python 3.12.16; SymPy 1.14.0 (controls only). Assertions enabled, Python -B. Host execution in scratch; API-fetched reviewed sources were inspected, and the two new scripts written separately. No stochastic sampling or seed, no numerical optimizer, no Git operations, no dependencies on external runtime artifacts except Python/SymPy. Command: `python -B verify_floor.py && python -B verify_controls.py`. Two consecutive exact byte-identical stdout captures were compared with cmp, exit 0, 898 bytes.

- verify_floor.py SHA256 b4ebfbddf47757824fe0d260da963cc794642fee7d29368507bf9bd3d6726436
- verify_controls.py SHA256 694b78cd02e5676b2bdf7c4c622dbcdec2bd416e1849acda18cb6a18814b9304
- REPLAY.txt SHA256 95421430e3d85faf8d3aa5af588bc1367e540ba900ee8eb8782145ec90d86698

The five reviewed rational multipliers were reused (not newly optimized); standard-library exact arithmetic independently checks them. Direct 27D model controls and a symbolic complex projector perturbation are algorithmically distinct checks. Neither is independent external scientific review. The proof supplies a continuous bound (1), not a new numerical campaign. No unreviewed integration or publication.
