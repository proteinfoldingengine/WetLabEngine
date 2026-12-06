"""Minimal two-scalar amount-custody witness for the actual original q3 gap.

All operations on the existing historical stock A/B/N path and original
v16.23/v16.25 grade reader are READ-ONLY diagnostics. The extra per-leaf
cross-frame equalities C6/C8 are candidate physical postulates, not
available grade operands in the original q3 worker.
"""
from itertools import combinations,product
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import hashlib, importlib, json, sys

ROOT=Path(__file__).resolve().parents[3]
DEMO=ROOT/"demos"
PRE=ROOT/"research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge"
P=(-1,0,1,1,0,0,5,5,5,0)
U=tuple(range(10))
LEAVES=(6,8)
PINNED={
  PRE/"p1_q3_original_amount_custody_gap.py":"21835b7d0a5022b51c30e84fd0947b17e2a1cfa5",
  PRE/"p1_joint_grade_reader_boundary.py":"219b7731dcad82062d5366aceb70a99c7efca852",
  DEMO/"v16.23-overlap-descent/engine.py":"b18f52109ccff9c7dc77542d3b8f3e5d5989102a",
  DEMO/"v16.25-pruning-refinement-closure/engine.py":"e9c576a2590c8e16812f1b3fa0436111e3648f1c",
  DEMO/"v16.53-four-child-boundary/producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
  DEMO/"v16.53-four-child-boundary/verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7",
}

class DSU:
    def __init__(self):self.p={};self.r={}
    def add(self,x):
        if x not in self.p:self.p[x]=x;self.r[x]=0
    def find(self,x):
        self.add(x)
        if self.p[x]!=x:self.p[x]=self.find(self.p[x])
        return self.p[x]
    def unite(self,x,y):
        a,b=self.find(x),self.find(y)
        if a==b:return
        if self.r[a]<self.r[b]:a,b=b,a
        self.p[b]=a
        if self.r[a]==self.r[b]:self.r[a]+=1
    def connected(self,x,y):return self.find(x)==self.find(y)
    def count(self):return len(set(self.find(k) for k in self.p))

def gitblob(p):
    raw=p.read_bytes()
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def w1w2_graph(path,leaf):
    d=DSU();n=len(path)
    for t,frame in enumerate(path):
        holders=[j for j,m in enumerate(frame) if m&(1<<leaf)]
        assert holders
        for j in holders:d.add((t,j))
        for j in holders[1:]:d.unite((t,holders[0]),(t,j))
    for t in range(n-1):
        for j,(m1,m2) in enumerate(zip(path[t],path[t+1])):
            if m1==m2 and m1&(1<<leaf):
                d.unite((t,j),(t+1,j))
    return d

def edited_role(path,before,after):
    x,y=path[before],path[after]
    assert after==before+1
    row,=[j for j,(a,b) in enumerate(zip(x,y)) if a!=b]
    assert (x[row]^y[row]).bit_count()==1
    return row

def check_chart(g,mask,glue):
    v=tuple(i for i in U if mask&(1<<i))
    y=glue["push"](P,U,v,g)
    return v,y,dict(zip(v,y))

def main():
    for p,expected in PINNED.items():
        actual=gitblob(p)
        assert actual==expected,(str(p),actual,expected)

    sys.path.insert(0,str(PRE))
    try:
        stock=importlib.import_module("p1_q3_exterior_clearance_destination")
        gap=importlib.import_module("p1_q3_original_amount_custody_gap")
        functions=importlib.import_module("p1_joint_grade_reader_boundary")
        gl=functions.v23_grade_functions(DEMO/"v16.23-overlap-descent/engine.py")
        p1=functions.load("rank_witness_exact_original_p1",
                           DEMO/"v16.25-pruning-refinement-closure/engine.py")
        trials=stock.run(DEMO)
        windows=gap.run(ROOT)["windows"]
        assert [len(trials[k]["path"])-1 for k in ("present","absent","owner_preserving_control")]==[31,26,32]
        assert [windows[k]["window_unprotected"] for k in ("A","B","N")]==[[19],[],[20]]

        cases=[]
        paths=(("A","present",5,24,18),("B","absent",6,19,None),
               ("N","owner_preserving_control",6,25,19))
        for label,key,begin,end,gap_pre in paths:
            path=trials[key]["path"]
            for leaf in LEAVES:
                d=w1w2_graph(path,leaf)
                src=(begin,0);dst=(end,1)
                assert path[begin][0]&(1<<leaf) and path[end][1]&(1<<leaf)
                free=not d.connected(src,dst)
                assert free==(label!="B"),(label,leaf,free)
                addframes=[]
                for l in LEAVES:
                    if gap_pre is not None and (leaf==l):
                        role=edited_role(path,gap_pre,gap_pre+1)
                        assert (path[gap_pre][role]&(1<<leaf)) and (path[gap_pre+1][role]&(1<<leaf))
                        # One scalar continuity clause on leaf `l`.
                        d.unite((gap_pre,role),(gap_pre+1,role))
                        addframes.append([gap_pre,gap_pre+1,role])
                    # Different leaf's clause has no bearing on this
                    # leaf's independent subtree-sum equality graph.
                assert d.connected(src,dst)
                cases.append({"arm":label,"source_frame":begin,"destination_frame":end,
                              "leaf":leaf,"W1_W2_unprotected":free,
                              "one_matching_scalar_constraint_sufficient":True,
                              "actual_gap":[gap_pre,gap_pre+1] if gap_pre is not None else None,
                              "connection_witness":addframes,
                              "path_primitive_edits":len(path)-1,
                              "number_of_equivalence_components_after":d.count()})

        A=trials["present"]["path"]
        assert A[18]==[539,551,673,881] and A[19]==[539,551,673,865]
        row=edited_role(A,18,19)
        assert row==3
        xmask,ymask=A[18][row],A[19][row]
        assert (xmask,ymask)==(881,865)
        assert 4 in set(gap.P)-set(())  # fixed original site
        assert 6 in (i for i in U if ymask&(1<<i)) and 8 in (i for i in U if ymask&(1<<i))
        BASE=tuple([10]*10)
        original_pre_chart=check_chart(BASE,xmask,gl)
        fine,oldx,old=dict(zip(("view","tuple","map"),original_pre_chart)).values()
        # Grade restriction P_{881,865} exists as *mathematical* map.
        pushed=p1.push_between(P,fine,tuple(i for i in U if ymask&(1<<i)),oldx)
        controls=[]
        for a,b in product((-2,-1,0,1,2),repeat=2):
            G=list(BASE);G[6]+=a;G[8]+=b;G[5]-=a+b;G=tuple(G)
            assert min(G)>0 and sum(G)==sum(BASE)
            grades=gap.check(A,[BASE]*19+[G]*(len(A)-19))
            newv,newgrade,newmap=check_chart(G,ymask,gl)
            assert tuple(grades[18][row][i] for i in fine)==oldx
            assert tuple(grades[19][row][i] for i in newv)==newgrade
            assert oldx != newgrade or (a==b==0)
            assert newmap[6]==10+a and newmap[8]==10+b
            assert (newmap[6]==old[6])==(a==0)
            assert (newmap[8]==old[8])==(b==0)
            assert (newgrade==pushed)==(a==b==0)

            # Necessary W2 identities inherited from unchanged peers at
            # shared parent5, root0 and untouched exterior leaf9.
            assert sum(newgrade)==sum(oldx)
            assert newmap[9]==old[9]
            assert newmap[5]+newmap[6]+newmap[8] == old[5]+old[6]+old[8]
            assert newmap[0]==old[0]+old[4]
            # Exactly two free leaf coordinates remain. Given C6 and C8,
            # the other retained coefficients are then determined too.
            if a==b==0:assert newgrade==pushed
            assert gl["glue_many"](
                P,tuple(tuple(i for i in U if m&(1<<i)) for m in A[19]),
                tuple(gl["push"](P,U,tuple(i for i in U if m&(1<<i)),G) for m in A[19]),positive=True
            )==G
            controls.append({"delta6":a,"delta8":b,
                             "C6_satisfied":a==0,"C8_satisfied":b==0,
                             "W3_full_P1_restriction_satisfied":a==b==0})
        assert len(controls)==25
        assert sum(c["W3_full_P1_restriction_satisfied"] for c in controls)==1
        assert sum(c["C6_satisfied"] for c in controls)==5
        assert sum(c["C8_satisfied"] for c in controls)==5

        # For every nontrivial small integral one-scalar linear functional
        # u*delta6+v*delta8, the perpendicular vector (v,-u)
        # is a strict-positive W1/W2 countermodel with nonzero deltas.
        scalar_rank1=[]
        for u,v in product(range(-2,3),repeat=2):
            if u==v==0:continue
            a,b=v,-u
            assert -2<=a<=2 and -2<=b<=2
            assert (a,b)!=(0,0) and u*a+v*b==0
            entry=next(z for z in controls if z["delta6"]==a and z["delta8"]==b)
            assert not entry["W3_full_P1_restriction_satisfied"]
            scalar_rank1.append({"observable_coefficients":[u,v],
                                 "invisible_positive_W1W2_perturbation":[a,b]})
        assert len(scalar_rank1)==24

        # Under W1/W2, the entire full W3 map on the edited
        # chart is algebraically fixed once leaf6+leaf8 are fixed.
        assert old[9]==pushed[newv.index(9)]
        assert old[5]+old[6]+old[8]==pushed[newv.index(5)]+pushed[newv.index(6)]+pushed[newv.index(8)]
        assert pushed[newv.index(0)]==old[0]+old[4]
        return {
          "status":"PASS",
          "scope":"exact original q3 chart W1/W2 leaf-coordinate equivalence, candidate scalar continuity unearned",
          "original_source_blob_sha1":{str(p.relative_to(ROOT)):sha for p,sha in PINNED.items()},
          "A_gap_support":[xmask,ymask],
          "actual_A_B_N_independent_original_verifier":True,
          "W1_W2_graph_result":cases,
          "strict_positive_independent_perturbation_grid":controls,
          "rank_one_probe_countermodels":scalar_rank1,
          "W1_W2_source_leaf_defect_dimension":2,
          "two_scalar_C6_C8_minimal_in_additive_linear_class":True,
          "both_C6_C8_plus_W1_W2_force_full_W3_at_A_gap":True,
          "original_edited_chart_grade_operand_present":False,
          "native_bridge":"NOT_DERIVED"
        }
    finally:
        sys.path.pop(0)


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
