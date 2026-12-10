#!/usr/bin/env python3
"""Original packet/join controls. Interventions are diagnostic external edits."""
from __future__ import annotations
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
CHECKS={}

def check(name, value):
    assert value, name
    CHECKS[name]=True

def load(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def originals():
    inv=json.loads((ROOT/"source_inventory.json").read_text())
    for row in inv["files"]:
        raw=(ROOT/row["local"]).read_bytes()
        check("blob_"+row["local"],hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==row["git_blob"])
        check("sha256_"+row["local"],hashlib.sha256(raw).hexdigest()==row["sha256"])
    m=load("intervention_original_model",ROOT/"source/model.py")
    old=sys.modules.get("model");sys.modules["model"]=m
    try:g=load("intervention_original_mechanisms",ROOT/"source/mechanisms.py")
    finally:
        if old is None:del sys.modules["model"]
        else:sys.modules["model"]=old
    u=load("intervention_original_universe",ROOT/"source/universe.py")
    v=load("intervention_original_verifier",ROOT/"source/verifier.py")
    return m,g,u,v

def edits(path):
    out=[]
    for a,b in zip(path,path[1:]):
        delta=[(i,x,x in t) for i,(s,t) in enumerate(zip(a,b)) for x in s^t]
        assert len(delta)==1
        out.append(list(delta[0]))
    return out

def main():
    m,g,u,v=originals()
    A=m.state([{1,2,3},{1,5,6},{2,4,6},{3,4,5},{0}])
    floors=[3,3,3,3,1];x=0
    def packet(rows,y,tag,widths=floors):
        c=u.case("M1","packet",7,widths,3,rows,[x,y])
        r=g.produce(c)
        check(tag+"_full_packet_verifier",v.verify_record(c,r)==[])
        return c,r,[m.state(z) for z in r["path"]]
    def join(rows,target,c,tag):
        p=m.Path(rows);p.join(target)
        errors,taus=v._primitive(p.vertices,c["identity"][1],2,3)
        check(tag+"_primitive_guard",errors==[])
        return p.vertices,taus
    def encode(path,taus=None):
        return {"path":[m.plain(p) for p in path],"edits":edits(path),
                "tau":taus if taus is not None else [m.tau(p) for p in path],
                "x_gain_rows":[i for i,q,add in edits(path) if q==0 and add]}

    # Reproduction of PR270 comment7597127453, using unchanged Python originals.
    c1,r1,p1=packet(A,1,"posted_baseline")
    j1,jt1=join(A,p1[-1],c1,"posted_baseline_join")
    check("posted_baseline_complete_traces_equal",p1==j1)
    swapped=list(A)
    for i in [1,2]:swapped[i]=frozenset(2 if q==1 else 1 if q==2 else q for q in swapped[i])
    swapped=m.state(swapped)
    cs,rs,ps=packet(swapped,1,"posted_preentry")
    js,jts=join(swapped,p1[-1],cs,"posted_preentry_join")
    check("posted_same_actual_source_gain",edits(ps)[0]==edits(js)[0]==[0,0,True])
    check("posted_next_receiver_discriminates",edits(ps)[1]==[2,0,True] and edits(js)[1]==[1,0,True])
    check("posted_strict_cover_contract",rs["tau"]==[3,3,2])
    rejected=v.verify_record(cs,g.result(cs,js,{"source_rows":[0,2]}))
    check("posted_join_not_mislabelled_packet","packet endpoint mismatch" in rejected)

    # Smaller control: one receiver incidence added before the operation captures A.
    c2,r2,p2=packet(A,2,"minimal_baseline")
    j2,jt2=join(A,p2[-1],c2,"minimal_baseline_join")
    check("minimal_baseline_complete_traces_equal",p2==j2)
    prepared=list(A);prepared[1]=prepared[1]|{2};prepared=m.state(prepared)
    cost=sum(len(a^b) for a,b in zip(A,prepared))
    check("one_incidence_cost",cost==1)
    check("source_preparation_fixed",prepared[0]==A[0])
    check("floors_fixed",all(len(row)>=f for row,f in zip(prepared,floors)))
    cp,rp,ppre=packet(prepared,2,"minimal_preentry")
    jpre,jtpre=join(prepared,p2[-1],cp,"minimal_preentry_join")
    check("minimal_same_source_gain",edits(ppre)[0]==edits(jpre)[0]==[0,0,True])
    check("minimal_next_receiver_discriminates",edits(ppre)[1]==[1,0,True] and edits(jpre)[1]==[2,0,True])
    check("minimal_extra_receiver_endpoint",0 in ppre[-1][1] and 0 not in jpre[-1][1])
    check("minimal_strict_cover_contract",rp["tau"]==[3,3,2,2])
    pre_rejected=v.verify_record(cp,g.result(cp,jpre,{"source_rows":[0,1,2]}))
    check("minimal_join_not_mislabelled_packet","packet endpoint mismatch" in pre_rejected)
    n=0;next_different=0
    for tail in itertools.permutations([1,2,3,4]):
        order=(0,*tail);rows=m.state([prepared[i] for i in order])
        target=m.state([p2[-1][i] for i in order]);widths=[floors[i] for i in order]
        c,r,p=packet(rows,2,"row_"+str(order),widths)
        j,taus=join(rows,target,c,"join_"+str(order))
        restore_p=[None]*5;restore_j=[None]*5
        for slot,orig in enumerate(order):restore_p[orig]=p[-1][slot];restore_j[orig]=j[-1][slot]
        check("endpoint_packet_"+str(order),tuple(restore_p)==ppre[-1])
        check("endpoint_join_"+str(order),tuple(restore_j)==jpre[-1])
        check("source_first_"+str(order),edits(p)[0]==edits(j)[0]==[0,0,True])
        px=[order[i] for i,q,add in edits(p) if q==0 and add]
        jx=[order[i] for i,q,add in edits(j) if q==0 and add]
        next_different+=px[1]!=jx[1];n+=1
    check("all_source_first_orders",n==24)
    check("next_write_order_scope",next_different==12)

    # Insert the same one-incidence external edit after source mutation, with
    # the actual original packet's base held fixed. The trace callback invokes
    # original toggle; no original method body or relation argument is changed.
    def paused(kind):
        route=m.Path(A);capture={};marker=[]
        code=getattr(m.Path,kind).__code__
        def callback(frame,event,arg):
            if frame.f_code is code and event=="line" and not marker:
                if frame.f_locals.get("self") is route and route.vertices==p2[:2]:
                    bound=frame.f_locals["base" if kind=="packet" else "target"]
                    capture["held_relation"]=m.plain(bound)
                    capture["table_before_intervention"]=m.plain(route.last)
                    capture["packet_x"]=frame.f_locals.get("x")
                    capture["packet_y"]=frame.f_locals.get("y")
                    route.toggle(1,2,True)
                    marker.append(len(route.vertices)-1)
                    capture["table_after_intervention"]=m.plain(route.last)
            return callback
        prior=sys.gettrace()
        try:
            sys.settrace(callback)
            if kind=="packet":route.packet(0,2)
            else:route.join(p2[-1])
        finally:sys.settrace(prior)
        check(kind+"_one_external_edit",marker==[2])
        errors,taus=v._primitive(route.vertices,c2["identity"][1],2,3)
        check(kind+"_paused_primitive_guard",errors==[])
        check(kind+"_paused_same_source_gain",edits(route.vertices)[0]==[0,0,True])
        check(kind+"_intervention_distinct_from_x_gain",edits(route.vertices)[1]==[1,2,True])
        native_after=edits(route.vertices)[2:]
        check(kind+"_old_relation_next_x_write",next(q for q in native_after if q[1:]==[0,True])==[2,0,True])
        return route.vertices,taus,capture,native_after
    pp,ppt,ppc,ppn=paused("packet")
    pj,pjt,pjc,pjn=paused("join")
    check("packet_captures_original_A",m.state(ppc["held_relation"])==A)
    check("join_captures_original_endpoint",m.state(pjc["held_relation"])==p2[-1])
    check("same_intervened_midway_table",ppc["table_after_intervention"]==pjc["table_after_intervention"])
    check("packet_retains_external_membership",2 in pp[-1][1])
    check("join_restores_target_membership",2 not in pj[-1][1])
    check("packet_does_not_write_newly_matching_receiver",0 not in pp[-1][1])
    check("postcapture_packet_xmask_is_baseline",[i for i,q,add in edits(pp) if q==0 and add]==[0,2])
    middle=m.state(ppc["table_after_intervention"])
    fresh=m.Path(middle);fresh.packet(0,2)
    frozen=m.Path(middle);frozen.packet(0,2,original=A)
    check("fresh_restart_reads_new_relation",edits(fresh.vertices)==[[1,0,True],[2,0,True]])
    check("held_original_reads_old_relation",edits(frozen.vertices)==[[2,0,True]])
    check("frozen_restart_matches_paused_native_suffix",frozen.vertices==pp[2:])
    check("fresh_restart_matches_preentry_endpoint",fresh.last==ppre[-1])
    for name,route in [("fresh",fresh),("frozen",frozen)]:
        errors,taus=v._primitive(route.vertices,c2["identity"][1],2,3)
        check(name+"_restart_primitive_guard",errors==[])

    result={
        "status":"PASS","assertion_count":len(CHECKS),
        "authority_head":"0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8",
        "original_source_files":4,"original_source_modified":False,
        "credited_prior_analytical_control":"PR270 comment7597127453",
        "trace_identity_theorem":"For every A,x,y, original packet(x,y) and original join(packet_endpoint(A,x,y)) emit the same complete incidence trace.",
        "posted_swap_control":{
            "baseline_packet":encode(p1),"baseline_join":encode(j1,jt1),
            "preparation_incidence_cost":sum(len(a^b) for a,b in zip(A,swapped)),
            "intervened_packet":encode(ps),"intervened_fixed_target_join":encode(js,jts),
            "join_as_packet_rejection":rejected},
        "minimal_preentry_control":{
            "baseline_packet":encode(p2),"baseline_join":encode(j2,jt2),
            "prepared_table":m.plain(prepared),"incidence_cost":cost,
            "intervened_packet":encode(ppre),"intervened_fixed_target_join":encode(jpre,jtpre),
            "join_as_packet_rejection":pre_rejected,
            "source_first_presentation_checks":n,
            "all_presentations_preserve_endpoint_discrimination":True,
            "presentations_with_different_next_x_write":next_different,
            "minimality_scope":"Zero input change cannot distinguish these baseline-equal traces; one incidence suffices for this specified pair and observation."},
        "postcapture_control":{
            "diagnostic_external_edit":[1,2,True],
            "packet":encode(pp,ppt),"packet_frame":ppc,
            "fixed_target_join":encode(pj,pjt),"join_frame":pjc,
            "packet_native_edits_after_external_edit":ppn,
            "join_native_edits_after_external_edit":pjn,
            "fresh_restart":encode(fresh.vertices),"held_original_restart":encode(frozen.vertices),
            "original_bodies_unchanged":True,
            "combined_trace_checked_as_primitive_path_not_completed_original_packet":True},
        "response_table_x_gain_receivers_excluding_source":[
            {"intervention":"identity","packet":[2],"fixed_target_join":[2]},
            {"intervention":"one_incidence_before_entry","packet":[1,2],"fixed_target_join":[2]},
            {"intervention":"same_incidence_after_capture","packet":[2],"fixed_target_join":[2]}],
        "native_event_to_operation_binding_derived":False,
        "physical_intervention_implementation_derived":False,
        "scope":"Original-source controls; relation captured at activation, not continuously reacquired after the source edit. Diagnostic interventions do not install a new native law."
    }
    (ROOT/"results.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
