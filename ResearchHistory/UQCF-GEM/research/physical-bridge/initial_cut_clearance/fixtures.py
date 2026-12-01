"""Physical preparations and presentation indices, shared by both implementations."""
from itertools import permutations, product

OLD={0:(1,2,3,12),3:(4,7,8,9),4:(5,6),9:(10,11),12:(13,17),13:(14,15,16)}
RANK18={0:2,3:1,4:2,9:1,12:2,13:2}
ROWS18=[(0,1,2),(2,),(2,),(0,1),(0,1),(0,),(1,),(0,),(0,),(0,),(0,),(0,),
        (0,1,2),(0,1),(0,),(1,),(0,),(2,)]

NEW={0:(1,2,3,19),3:(4,8,12,16),4:(5,6,7),8:(9,10,11),12:(13,14,15),
     16:(17,18),19:(20,24),20:(21,22,23),24:(25,26)}
RANK27={0:2,3:1,4:3,8:3,12:3,16:2,19:2,20:2,24:2}
ROWS27=[(0,1,2,3),(3,),(3,),(0,1,2),*(( (0,1,2),(0,),(1,),(2,) )*3),
        (0,1,2),(0,),(1,),(0,1,2,3),(0,1),(0,),(1,),(0,),(2,3),(2,),(3,)]


def old_sample():
    nodes=tuple(OLD)
    orders={v:list(permutations(OLD[v])) for v in nodes}
    # Union of the H/palette sweep and the joint internal-order sweep.
    for h,p in product(orders[0],permutations(range(3))):
        yield OLD | {0:h},p
    for tail in product(*(orders[v] for v in nodes[1:])):
        kids=dict(zip(nodes,(OLD[0],*tail)))
        if kids!=OLD:
            yield kids,(0,1,2)


def new_sample():
    for pal,tips,heads in product(permutations(range(4)),permutations(NEW[16]),permutations((1,2))):
        yield NEW | {0:(*heads,3,19),16:tips},pal


def family(horder):
    nodes=tuple(OLD)[1:]
    for tail in product(*(permutations(OLD[v]) for v in nodes)):
        kids={0:horder, **dict(zip(nodes,tail))}
        for pal in permutations(range(3)):
            yield kids,pal


def run_chunks(worker):
    from multiprocessing import Pool
    import os
    orders=list(permutations(OLD[0]))
    with Pool(min(8,len(os.sched_getaffinity(0)))) as pool:
        return pool.map(worker,orders)
