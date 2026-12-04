"""Exact contractions and response controls for the same annotated loss."""
from fractions import Fraction
from hashlib import sha1
import importlib.util
from itertools import product
import json
from pathlib import Path

import numpy as np

from symmetric_exchange import cells
import vacancy_space as space


def archived(name,relative,expected):
    path=Path(__file__).resolve().parents[5]/'demos'/relative
    raw=path.read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==expected
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


p1=archived('grade25','v16.25-pruning-refinement-closure/engine.py','e9c576a2590c8e16812f1b3fa0436111e3648f1c')
atomic=archived('atomic26','v16.26-consistency-increment-law/engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
check=archived('check26','v16.26-consistency-increment-law/verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
response=archived('response1556','v15.56-response-selector-obstruction/pruning_response.py','937325efc761d988d3cf34eb3378035a610e0773')
STAR=(-1,0,0,0)


def views(table):
    return [tuple([0]+[v for v,row in enumerate(space.decode(table),1) if z in row]) for z in range(4)]


def possible_parents(table):
    found=[]
    for tail in product(range(4),repeat=3):
        parents=(-1,*tail)
        try:
            p1.parents(parents)
            for view in views(table):
                p1.retained(parents,view)
        except ValueError:
            continue
        found.append(parents)
    return found


def full_grade(path):
    """A bit per birth identity, on its role-specific live retained owner."""
    initial=views(path[0])
    funds=[{v:1<<v for v in vset} for vset in initial]
    history=[]
    for a,b in zip(path,path[1:]):
        before,after=views(a),views(b)
        z,=[z for z in range(4) if before[z]!=after[z]]
        v,=set(before[z])^set(after[z])
        if v in after[z]:
            funds[z][v]=0
            continue
        receipt=atomic.atomic(STAR,before,z,v)
        assert receipt['after']==[list(w) for w in after]
        check.verify_atomic(receipt)
        root_before=[cell[0] for cell in funds]
        incoming=funds[z][v]
        # Each source basis coordinate passes through the actual exact P1 routine.
        dest={j:0 for j in after[z]}
        for birth in initial[z]:
            values=[int(bool(funds[z][j] & (1<<birth))) for j in before[z]]
            pushed=p1.push_between(STAR,before[z],after[z],values)
            assert sum(pushed)==1
            for j,x in zip(after[z],pushed):
                if x:
                    dest[j] |= 1<<birth
        assert dest[0]==(incoming|root_before[z])
        funds[z]=dest
        history.append(dict(source=v,role=z,incoming=incoming,root_before=root_before,
                            root_after=[cell[0] for cell in funds],atomic_trigger=receipt['trigger']))
    return history


def direct(start,target):
    result=space.stock(start,target)
    path=tuple(map(space.encode,result['path']))
    assert len(path)==3
    for g in space.presentations():
        check_path=space.stock(g[start],g[target])['path']
        assert tuple(map(space.encode,check_path))==tuple(g[n] for n in path)
    return path


def balance_control():
    start=cells('01 02 123')
    a=cells('13 02 123')
    b=cells('01 23 123')
    results=[]
    for switched in (a,b):
        path=direct(start,switched)+direct(switched,start)[1:]+direct(start,a)[1:]
        cut=full_grade(path)[-1]
        assert cut['source']==1 and cut['role']==0 and path[-2]==cells('013 02 123')
        # Same exact basis before and after the final cut: root, A, B -> root, B.
        last_before=views(path[-2])[0]
        coarse=views(path[-1])[0]
        assert last_before==(0,1,2) and coarse==(0,2)
        fine_keys=[(),(0,),(1,)]
        coarse_keys=[(),(1,)]
        diagnostics=[]
        for background in (0,1):
            grade=[background+1, int(bool(cut['incoming'])), int(switched==a)]
            exact=p1.push_between(STAR,last_before,coarse,grade)
            mapped=response.push(np.array(grade,dtype=float),fine_keys,coarse_keys)
            assert tuple(mapped)==exact
            potential=response.solve(coarse_keys,mapped)
            difference=exact[0]-sum(exact,Fraction())/2
            assert np.isclose(potential[0]-potential[1],float(difference))
            diagnostics.append(dict(root_background=background,coarse_grade=list(map(int,exact)),
                                    root_share=str(exact[0]/sum(exact)),potential_drop=str(difference),
                                    ray='zero' if difference==0 else 'positive'))
        results.append(dict(path=[space.decode(n) for n in path],final_cut=cut,response=diagnostics))
    left,right=[r['final_cut'] for r in results]
    assert list(map(int.bit_count,left['root_before']))==list(map(int.bit_count,right['root_before']))
    assert left['root_before']!=right['root_before'] and (left['incoming'],right['incoming'])==(0,2)
    return results


def exchange():
    start=cells('01 23 012')
    target=cells('23 01 012')
    path=tuple(map(space.encode,space.stock(start,target)['path']))
    geodesic=path[:4]+path[6:]
    assert path[3]==path[5]
    a,b=path[1],path[-2]
    assert possible_parents(a)==possible_parents(b)==[STAR]
    routine=space.relay.mechanisms.Path(space.decode(a))
    routine.swap_roots(0,1)
    swap=[list(map(sorted,t)) for t in routine.vertices]
    assert space.encode(swap[-1])==b and len(swap)==7
    occupancy=[max(sum(z in row for row in t) for z in range(4)) for t in swap]
    assert occupancy[1]>2
    try:
        p1.certify_refinement(STAR,views(a),views(b))
    except ValueError as e:
        error=str(e)
        assert 'not componentwise retained subview' in error
    else:
        raise AssertionError('untyped exchange')
    left,right=[full_grade(p)[-1] for p in (path,geodesic)]
    assert left['incoming']==0 and right['incoming']==4
    assert left['root_after']==right['root_after']
    return dict(middle=[space.decode(a),space.decode(b)],compatible_parents=[list(STAR)],
                swap_path=swap,max_column_sizes=occupancy,typed_refinement_rejection=error,
                common_final_cut=dict(stock=left,geodesic=right))


def internal_control():
    from hashlib import sha256
    path=Path(__file__).resolve().parents[5]/'demos/v16.52-recursive-ternary-composition/producer.py'
    assert sha256(path.read_bytes()).hexdigest()=='be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17'
    spec=importlib.util.spec_from_file_location('recursive52',path)
    old=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    nodes=old.layout((((),()),()))
    parents=(-1,0,1,1,0)
    outputs=[]
    for detour in (False,True):
        current=[7,1,27]
        seq=[current.copy()]
        if detour:
            old.replace_role(current,nodes,1,0,1,seq)
            old.replace_role(current,nodes,1,1,0,seq)
        assert current==[7,1,27]
        old.replace_role(current,nodes,2,0,2,seq)
        field={v:1<<v for v in (0,1,2)}
        for a,b in zip(seq,seq[1:]):
            z,=[z for z,(u,w) in enumerate(zip(a,b)) if u!=w]
            v=(a[z]^b[z]).bit_length()-1
            fine=[tuple(j for j in range(5) if word&(1<<j)) for word in a]
            coarse=[tuple(j for j in range(5) if word&(1<<j)) for word in b]
            for view in fine+coarse:
                p1.retained(parents,view)
            if a[z] & 1<<v:
                receipt=atomic.atomic(parents,fine,z,v)
                check.verify_atomic(receipt)
                if z==0:
                    prev=field.copy()
                    field={j:0 for j in coarse[z]}
                    for birth in (0,1,2):
                        amounts=[int(bool(prev[j] & (1<<birth))) for j in fine[z]]
                        moved=p1.push_between(parents,fine[z],coarse[z],amounts)
                        for dest,x in zip(coarse[z],moved):
                            if x:
                                field[dest] |= 1<<birth
            elif z==0:
                field[v]=0
        assert (z,v)==(0,2)
        outputs.append(dict(detour=detour,pre_cut=seq[-2],post_cut=seq[-1],
                            parent_prior=prev[1],child_origins_previously_at_parent=prev[1]&4,
                            packet=prev[2],parent_after=field[1]))
    assert [r['packet'] for r in outputs]==[4,0]
    assert [r['child_origins_previously_at_parent'] for r in outputs]==[0,0]
    return outputs


if __name__=='__main__':
    print(json.dumps(dict(exchange=exchange(),balanced_prior=balance_control(),
                          parent_marker=internal_control()),sort_keys=True,indent=2))
