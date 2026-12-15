"""Source data for the tests, run with Python 3.10 or newer, assertions enabled."""
import sys,runpy,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'kl_minimum_work_necessity'))
from inputs import atlas,base
import atomic,pr169_replay as p
from collections import Counter
from itertools import combinations,product
source=base/'classes.py'
o=runpy.run_path(str(source))
V=atlas['charts']
N=atlas['near']
M=tuple(sum(1<<j for j in n) for n in N)
cols=atlas['orbit']; rows=atlas['rows']; arms=o['arms']; classes=o['classes']
add=o['add']; leaf=o['leaf']; edits=o['edits']
def bits(x):
 while x:
  yield (x&-x).bit_length()-1
  x&=x-1
def Q(s):return {add(s,i) for i in (0,111,120,99)}
def mask(s):return sum(1<<i for i in s)
def bad(c):
 return tuple(i for i in V if ((c&M[i]).bit_count()-2)*(2*((c>>i)&1)-1)<0)
def redraw(c):
 return [sum(1<<h for h,v in enumerate(c) if v>>i&1) for i in V]
