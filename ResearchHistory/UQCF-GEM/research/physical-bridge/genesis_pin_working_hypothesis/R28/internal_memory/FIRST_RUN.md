# Initial diagnostic failure and repair

The first frozen verifier at a42a96d03a6233c0b95286cae33876a9fb988688 failed in its first pass. The generator finished. The independent table and negative controls passed before this diagnostic assertion at the first positive example. No second pass was attempted on failing code.

```text
Python 3.12.16
e8df2c21e0b827408155569d44564c938036dc6d34873c812f662f681c06aa1a  generate.py
e6db703480a9126cda9a2578ea549ef00c849c499f877799e52e90db5afd770b  verify.py
rows 4096 bytes 57490 sha256 1151f6c53665569ebdbfb11153f200e6c4507fdd6713bc82aa25ef93da1779a2
patterns [('-', 4064), ('0000', 8), ('0011', 8), ('1100', 8), ('1111', 8)]
nonconstant 16 all eight signatures 16 0
globally identical 0 2
REJECT missing
REJECT duplicate
REJECT substitution
REJECT invalid
REJECT provenance
REJECT wrong value
REJECT false coverage
1151f6c53665569ebdbfb11153f200e6c4507fdd6713bc82aa25ef93da1779a2  out1.psv
Traceback (most recent call last)
  verify.py, line 118, in <module>  main()
  verify.py, line 114, in main      quantum()
  verify.py, line 85, in quantum    assert state[0][0]==p-loss/2
AssertionError
```

Here loss was the Python integer zero. Dividing that integer by 2 introduced a floating-point zero and converted the exact 5/7 on the right into a nearby float. A minimal check comparing p with p−0/2 and p−Fraction(0)/2 returned

```text
5/7 0.7142857142857143 False True
```

Replace that integer with Fraction(0) and rerun both programs twice. The expected formula, domain, controls and generation code are unchanged. The traceback omits the machine-specific path.
