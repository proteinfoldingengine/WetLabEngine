# Retained execution failure

Prospectively frozen tfr.py at da9ef9da819f93ddb86c98fb3576b5ce71a2ac9a, python3 -I tfr.py produce, exit 1 before any rows were emitted. No scientific result from that pass. The secondary fidelity check supplied a 5x5 matrix to vdot with a 5-vector. Apply that matrix to x before taking its inner product. The comparison universe and tolerances are unchanged. Scratch directory omitted.

```
Traceback (most recent call last):
  File "tfr.py", line 152, in <module>
    if sys.argv[1]=='produce':print(json.dumps(produce(),separators=(',',':'),allow_nan=False))
                                               ^^^^^^^^^
  File "tfr.py", line 116, in produce
    for n,vals in direct(fixture(s,o,b,g)):
                  ^^^^^^^^^^^^^^^^^^^^^^^^
  File "tfr.py", line 74, in direct
    near(delta,[1-np.vdot(x,phi(P(x))).real for x in X.T])
                  ^^^^^^^^^^^^^^^^^^^^
ValueError: cannot reshape array of size 25 into shape (5,)
```
