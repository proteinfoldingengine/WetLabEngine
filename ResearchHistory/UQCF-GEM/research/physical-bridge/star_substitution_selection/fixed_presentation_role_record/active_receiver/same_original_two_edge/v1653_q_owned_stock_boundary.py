from v1653_stock_arrival_pair import producer, verifier
normalize=producer.normalize
model,path_check,topology=verifier.model,verifier.path_check,verifier.topology
import json
L=()
C=(L,L)
T=(C,C,L,C)
q=[3,2,2,2]
xs=[[49,81,775,1283,139],[49,81,771,1287,139]]
ends=model(T,q,5)[2]
children,parent,_=topology(T)
def root_trace(start):
    trace=[]
    path=normalize(start,T,5,q,trace=trace)
    assert path_check(T,5,q,path,start,ends)==1
    own=[{v:1<<v for v in children if b>>v&1} for b in start]
    states=[[t[0] for t in own]]
    for a,b in zip(path,path[1:]):
        j,=[i for i in range(5) if a[i]!=b[i]]
        v=(a[j]^b[j]).bit_length()-1
        if b[j]>>v&1:
            own[j][v]=0
        else:
            own[j][parent[v]]|=own[j].pop(v)
        states.append([t[0] for t in own])
    return path,states,trace
(a,x,p),(b,y,t)=map(root_trace,xs)
assert a==b[2:]
assert x[:14]==y[2:16]
assert p==t
assert x[13]==y[15]==[1,1,1,1,1]
assert x[14]==[1,1,7,1,1] and y[16]==[1,1,3,1,1]
assert all(u[2].bit_count()==v[2].bit_count()+1 for u,v in zip(x[14:],y[16:]))
tot=lambda m: sum(v.bit_count() for v in m)
assert [i for i,(u,v) in enumerate(zip(x,y[2:])) if tot(u)!=tot(v)]==list(range(14,22))
assert x[22][3]==3 and y[24][3]==7
print(json.dumps(dict(pre_cut=x[13],post_cut=[x[14],y[16]],
    first_equal_total_after_cut=22,final_role_masks=[x[-1],y[-1]],stock_root_trace=p),sort_keys=True,indent=2))
