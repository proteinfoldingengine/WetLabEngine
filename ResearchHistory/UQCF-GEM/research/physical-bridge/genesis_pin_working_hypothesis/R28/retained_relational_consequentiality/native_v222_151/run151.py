import hashlib, json, sys, types
from pathlib import Path
import numpy as np
p=Path(__file__).parent/'original.py'
data=p.read_bytes()
assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()=='c0233e203257c9703d89587f7c4f585ed52b6c1c'
s=data.decode()
def mod(source,name):
 m=types.ModuleType(name);sys.modules[name]=m
 exec(compile(source,str(p),'exec'),m.__dict__)
 return m
original=mod(s,'native')
def replace(src,old,new):
 assert src.count(old)==1,old
 return src.replace(old,new)
patched=replace(s,'        paths = [shortest_path(a, b, cost_index)[1] for a, b in pairs]',
'''        paths = [shortest_path(a, b, cost_index)[1] for a, b in pairs]
        TRACE.append(dict(t=t,paths=paths,cost_index=cost_index,
            costs={(i,j):edge_terms(i,j)[cost_index] for i,j in edges},
            register=register.copy(),load=load.copy(),rotation=rotation.copy(),
            route_memory=route_memory.copy(),holonomy=holonomy.copy(),addressability=addressability.copy()))''')
patched=replace(patched,'                route_memory[u, v] += 0.017',
'''                if t==1 and not SOURCE:
                    SOURCE.append((int(u),int(v)))
                    if not OMIT:
                        route_memory[u, v] += 0.017
                else:
                    route_memory[u, v] += 0.017''')
patched=replace(patched,'        if t % 5 == 0:',
'''        if t==1:
            FIRST.append(dict(register=register.copy(),route_memory=route_memory.copy(),
                load=load.copy(),rotation=rotation.copy(),holonomy=holonomy.copy(),addressability=addressability.copy()))
        if t % 5 == 0:''')
trace=mod(patched,'instrumented')
def run(params,omit):
 trace.TRACE=[];trace.SOURCE=[];trace.FIRST=[];trace.OMIT=omit
 out=trace.run_atlas_case(**params)
 return out,trace.TRACE,trace.SOURCE,trace.FIRST
def diffmap(a,b):
 return {k:float(np.max(np.abs(a[k]-b[k]))) for k in ['register','route_memory','load','rotation','holonomy','addressability']}
def cost(row,path):
 return float(sum(row['costs'][tuple(sorted((int(u),int(v))))] for u,v in zip(path[:-1],path[1:])))
# Exact original cohort parameter generation copied from build_validation_cases; verify by using
# its actual call to capture parameters with a stub before running originals.
calls=[]
def capture(*args,**kwargs):
 calls.append(dict(seed=args[0],**kwargs))
 return dict(residual=0.,late_fs=0.,late_action=0.,late_M2=0.)
original_run=original.run_atlas_case
original.run_atlas_case=capture
original.build_validation_cases(n_cases=8,seed=222)
original.run_atlas_case=original_run
assert len(calls)==8
records=[]
for params in calls:
 stock=original.run_atlas_case(**params)
 A,ta,sa,fa=run(params,False)
 B,tb,sb,fb=run(params,True)
 assert stock==A
 assert len(ta)==len(tb)==260
 assert sa==sb and len(sa)==1
 assert ta[0]['paths']==tb[0]['paths']
 assert all(v==0 for v in diffmap(ta[0],tb[0]).values())
 u,v=sa[0]
 dd=diffmap(fa[0],fb[0])
 assert abs(fa[0]['route_memory'][u,v]-fb[0]['route_memory'][u,v]-.017)<1e-12
 assert abs(fa[0]['register'][u,v]-fb[0]['register'][u,v]-.0000306)<1e-12
 assert all(dd[k]==0 for k in ['load','rotation','holonomy'])
 first=None
 for aa,bb in zip(ta,tb):
  if aa['paths']!=bb['paths']:
   j=next(j for j,(x,y) in enumerate(zip(aa['paths'],bb['paths'])) if x!=y)
   pa,pb=aa['paths'][j],bb['paths'][j]
   first=dict(t=aa['t'],cost_index=aa['cost_index'],pair=j,stock_path=pa,omission_path=pb,
       costs_stock=[cost(aa,pa),cost(aa,pb)],costs_omission=[cost(bb,pa),cost(bb,pb)],
       state_max_difference=diffmap(aa,bb),other_pairs_changed=sum(x!=y for x,y in zip(aa['paths'],bb['paths'])))
   assert first['costs_stock'][0]<=first['costs_stock'][1]+1e-12
   assert first['costs_omission'][1]<=first['costs_omission'][0]+1e-12
   if aa['t']<260:
    first['next_step_state_max_difference']=diffmap(ta[aa['t']],tb[aa['t']])
    # Distinct path edges receive actual route-memory/load additions in same loop.
    ea={tuple(sorted(e)) for e in zip(pa[:-1],pa[1:])}
    eb={tuple(sorted(e)) for e in zip(pb[:-1],pb[1:])}
    first['stock_only_edges']=sorted(ea-eb)
    first['omission_only_edges']=sorted(eb-ea)
   break
 records.append(dict(params=params,first_source_edge=[u,v],after_first_update_max_difference=dd,
     first_route_difference=first,stock_final=stock,omission_final=B))
 print('case',params['seed'],'route',None if first is None else first['t'],file=sys.stderr)
result=dict(source_blob='c0233e203257c9703d89587f7c4f585ed52b6c1c',cases=records,route_divergence_count=sum(r['first_route_difference'] is not None for r in records),scope='original first eight calibration cases, instrumentation unchanged baseline, one non-native omission at t=1')
print(json.dumps(result,sort_keys=True,indent=2))
