Python 3.12.16; SymPy 1.14.0. Scope 194946792bb1b38852648f7883f229184b40e7dd committed before execution. Initial control run 102 checks PASS; additional preregistered isolated phase control tried with d=(1/sqrt(2),1/sqrt(2)); failed as follows:
Traceback (most recent call last):
  File "silent_rank21_orientation.py", line 199, in <module>
    check(eq(gram(AA,BB,d,t).det(),-(t*t-1)**2/4),"isolated phases determinant")
  File "silent_rank21_orientation.py", line 22, in check
    assert condition, msg
AssertionError: isolated phases determinant
Correction: d=(1/2,1/2) is isolated t=±1, larger d gives det=−(1+t^4)/2 and fails. Both cases frozen; no proof change, no rejection discarded. Two subsequent author executions: python -B silent_rank21_orientation.py > run1.txt; python -B silent_rank21_orientation.py > run2.txt; cmp run1.txt run2.txt exit 0. Exact canonical stdout is SILENT_RANK21_ORIENTATION_REPLAY.txt. SHA256 ecd69577caffef19f6fe129f6601745f94dc455ae1b4c86bf7863bfffbb98817; verifier 917525b2499198b1f334f13f5a5a0b3e3c77aba6531f10da21488955efabd304. Author only, no independent review.
