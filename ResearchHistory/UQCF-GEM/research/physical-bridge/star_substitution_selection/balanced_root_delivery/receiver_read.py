"""Trace the unchanged local consumer on a supplied post-cut holding table."""
import json
import sys
from equivariance import main as family
from selector import producer,verifier
from slot import chain, physical


def run(table,tree,q,p,u,x):
    fetch=[]
    invocations=[]
    def trace(frame,event,value):
        if frame.f_code.co_filename!=producer.__file__:
            return
        if event=='return' and frame.f_code.co_name=='support':
            frames=chain(frame)
            if frames and frame.f_back.f_lineno==106 and physical(frames,0,0)[1]==p:
                v=frame.f_locals['c']
                if physical(frames,0,v)[1]==u:
                    fetch.append(tuple(physical(frames,j,v)[0] for j in value))
        if event=='call' and frame.f_code is producer.normalize.__code__:
            parent=frame.f_back
            if parent.f_code is producer._normalize.__code__:
                frames=chain(parent)
                if physical(frames,0,0)[1]==p and physical(frames,0,parent.f_locals['c'])[1]==u:
                    labs=tuple(physical(frames,j,0)[0] for j in parent.f_locals['labels'])
                    invocations.append((labs,tuple(frame.f_locals['state'])))
    prev=sys.getprofile()
    try:
        sys.setprofile(trace)
        path=producer.normalize(table,tree,3,q)
    finally:
        sys.setprofile(prev)
    assert len(fetch)==len(invocations)==1
    assert fetch[0]==invocations[0][0]
    verifier.path_check(tree,3,q,path,table,verifier.model(tree,q,3)[2])
    return dict(physical_support=fetch[0],child_input=invocations[0],edits=len(path)-1),path


def main():
    data=family(); H=data['common'];q=data['profile'];x=2
    leaf=();fork=(leaf,leaf,leaf);arm=(fork,leaf,leaf);tree=(arm,arm,arm)
    rows=[]
    for u,p in zip(data['sources'],data['receivers']):
        post=H[:]
        post[x]^=1<<u
        base,a=run(H,tree,q,p,u,x)
        after,b=run(post,tree,q,p,u,x)
        assert x in base['physical_support'] and x not in after['physical_support']
        assert a[-1]==b[-1]
        # A legal never-present preparation can reach precisely the same post table by gains at the other sites.
        absent=H[:]
        for v in data['sources']:
            absent[x]^=1<<v
        prefix=[absent]
        for v in data['sources']:
            if v!=u:
                nxt=prefix[-1][:];nxt[x]|=1<<v;prefix.append(nxt)
        assert prefix[-1]==post and all(not row[x]>>u&1 for row in prefix)
        assert verifier.path_check(tree,3,q,prefix,absent,post)==[0,0,0]
        never,c=run(prefix[-1],tree,q,p,u,x)
        assert never==after and c==b
        rows.append(dict(receiver=p,source=u,no_cut=base,after_cut=after,never_present=never,
                         same_canonical_endpoint=True,never_present_entire_path_equal=True))
    return rows


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
