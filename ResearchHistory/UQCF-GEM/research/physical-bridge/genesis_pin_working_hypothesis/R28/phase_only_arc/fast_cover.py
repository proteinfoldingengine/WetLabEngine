"""Run deterministic left and right cover checks and report exact leaf counts."""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import argparse
from certify import wide, cover, iv

def case(record):
    a,b,cell,wide_bracket = record
    return cover(a,b,cell,iv.mpf(2 if wide_bracket else 1)/100)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--side',choices=['left','right','both'],default='both')
    side=parser.parse_args().side
    assert [a for a,_ in wide]==sorted(set(a for a,_ in wide))
    assert wide[0][0]==0 and wide[-1][0]==896
    left=[(Fraction(a,1024),Fraction(b,1024),i+16,True)
          for i,((a,_),(b,_)) in enumerate(zip(wide,wide[1:]))]
    right=[(Fraction(i,16),Fraction(i+1,16),i,False) for i in range(4,16)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for name,rows in [('left',left),('right',right)]:
            if side in (name,'both'):
                print(name,'certified leaves:',sum(pool.map(case,rows,chunksize=1)),flush=True)
