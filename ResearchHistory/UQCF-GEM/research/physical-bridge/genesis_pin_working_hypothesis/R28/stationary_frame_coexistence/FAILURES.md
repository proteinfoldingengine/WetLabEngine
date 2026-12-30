# Preserved pre-replay failures

Both failures were genuine test-harness failures caused by exact symbolic expressions in different forms. They were investigated before changing any test. No target value, scientific input, rejection threshold or test domain was relaxed.

## Run 1

```text
Traceback (most recent call last):
  File "<stdin>", line 126, in <module>
  File "<stdin>", line 72, in test
  File "<stdin>", line 44, in frame_table
  File "<stdin>", line 17, in check
ValueError: signs
```

The square of the hub sign contained the unevaluated product below. Structural matrix equality returned false. The columns below show Hermitian equality, structural square equality, exact expanded equality and the first entry of the square.

```text
True True True 1
True True True 1
True True True 1
True False True (-2/7 - 3*I/7)*(-2/7 + 3*I/7) + 36/49
```

The sign test was changed from `t*t == F` to `eq(t*t,F)`, which expands the entrywise differences exactly. The same normalization was applied to the phase-preservation and two zero-trace tests.

## Run 2

```text
p=1/2 q=1/2 compatible pairs=16/16 bijections=24/24 gap=0
p=3/4 q=7/10 compatible pairs=4/16 bijections=1/24 gap=3/16 - sqrt(898)/160
p=3/4 q=1/4 compatible pairs=4/16 bijections=1/24 gap=3/16 - sqrt(7)/16
p=4/5 q=3/5 compatible pairs=4/16 bijections=1/24 gap=1/5 - sqrt(62)/40
Missing, duplicate, substituted, wrong source and crossed spectrum controls PASS
length 1 different traces 0 of 4
length 2 different traces 0 of 16
length 3 different traces 0 of 64
length 4 different traces 32 of 256
Traceback (most recent call last):
  File "<stdin>", line 153, in <module>
  File "<stdin>", line 17, in check
ValueError: fourth obstruction
```

The last check compared an unevaluated sum of two complex squares with its simplified rational value. The diagnostic shows the raw expression followed by the expanded result and the unchanged target.

```text
2*(I*(-1/3 + I/3)/2 - I*(-1/3 - I/3)/2)**2 + 2*(-I*(1/3 + I/3)/2 + I*(1/3 - I/3)/2)**2 4/9 4/9
```

The defect function now expands its exact trace before testing. No floating-point tolerance is used. The final verifier and its replay are in this directory.
