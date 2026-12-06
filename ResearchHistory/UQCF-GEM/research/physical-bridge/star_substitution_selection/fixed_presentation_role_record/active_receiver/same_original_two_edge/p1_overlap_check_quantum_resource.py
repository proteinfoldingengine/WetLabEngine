"""Exact algebra controls on a conditional two-qubit lift, not a stock writer."""
import importlib.util
from fractions import Fraction as F
import json
from pathlib import Path
import sys

def outer(v):
    return [[x*y for y in v] for x in v]
def trace(M):
    return sum(M[i][i] for i in range(len(M)))
def bit(i):
    return (i//2)^(i%2)
def proj_map(M,p,k=F(1)):
    return [[M[i][j]*(F(1) if i==j else k) if bit(i)==bit(j)==p else F(0)
             for j in range(4)] for i in range(4)]
def pt(M):
    # Partial transpose of the receiver factor.
    return [[M[2*(i//2)+(j%2)][2*(j//2)+(i%2)] for j in range(4)]
            for i in range(4)]
def enc(M):
    return [[str(x) for x in row] for row in M]

def load(path):
    spec=importlib.util.spec_from_file_location("archived_relay_audit",path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run(base):
    relay=load(Path(__file__).with_name("p1_exact_return_graded_relay.py")).run(base)
    assert relay["whole_table_return"]==10 and relay["peak"]==0
    assert relay["path"][:2]==[[95,47],[95,63]]
    assert relay["sources"][1]["first_receiver_entry_grade"]==relay["sources"][4]["first_receiver_entry_grade"]=={1:"1"}
    assert relay["sources"][1]["first_gain_receiver_grade"]=={1:"1"}
    assert relay["sources"][4]["first_gain_receiver_grade"]=={4:"1"}
    all_plus=outer([F(1,2)]*4)
    facts={}
    for k in (F(0),F(1,2),F(-1,2),F(1)):
        a=proj_map(all_plus,0,k)
        assert trace(a)==F(1,2)
        cond=[[2*x for x in row] for row in a]
        u=pt(cond)
        assert u[1][1]==u[2][2]==0 and u[1][2]==u[2][1]==k/2
        assert u[0][0]==u[3][3]==F(1,2)
        facts[str(k)]={"normalized_equal_branch":enc(cond),
                       "partial_transpose_negative_eigenvalue":str(-abs(k)/2)}
    # Exact branch effects on all input matrix units. Bell ancilla is an
    # explicitly supplied resource control. Its individual Z outcome (a,b)
    # applies P_(a xor b)/sqrt(2). Group identical parity outcomes.
    for i in range(4):
        for j in range(4):
            E=[[F((x,y)==(i,j)) for y in range(4)] for x in range(4)]
            for p in (0,1):
                coarse=[[F(0) for j2 in range(4)] for i2 in range(4)]
                for a in (0,1):
                    for b in (0,1):
                        if a^b!=p:continue
                        def allow(d):
                            u,v=d//2,d%2
                            return (a^u,b^v) in ((0,0),(1,1))
                        for x in range(4):
                            for y in range(4):
                                if allow(x) and allow(y):coarse[x][y]+=E[x][y]/2
                assert coarse==proj_map(E,p)
    # An exact equality check with receiver blank accepts |00> and rejects
    # |10>; neither branch moves population to the other computational state.
    b0=outer([F(1),F(0),F(0),F(0)])
    b1=outer([F(0),F(0),F(1),F(0)])
    assert trace(proj_map(b0,0))==1 and trace(proj_map(b1,0))==0
    assert proj_map(b0,0)==b0 and proj_map(b1,1)==b1
    # Individually measured grade labels implement the same flags, but reject
    # off-diagonal E_00,11 in the selected branch.
    assert trace(proj_map(all_plus,0,0))==trace(proj_map(all_plus,0,1))
    assert proj_map(all_plus,0,0)[0][3]==0
    assert proj_map(all_plus,0,1)[0][3]==F(1,4)
    return {"stock_ret":relay["whole_table_return"],"stock_first_gain":relay["path"][:2],
            "grade_source_controls":relay["sources"],"conditional_phase_controls":facts,
            "blank_equal_acceptances":[1,0],"shared_bell_ancilla_exact_matrix_unit_checks":32}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
