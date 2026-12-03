"""Single primitive ablation in a byte-pinned stock call, with physical addresses."""
from pathlib import Path
import sys
from types import ModuleType

repo_deps = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else Path(__file__).resolve().parent.parent
sys.path.insert(0,str(repo_deps/'four_child_provenance_handoff'))
from worker import SOURCE, worker, verifier, edit, packets, holdings


def physical(frame, label, site):
    """Pull one local coordinate back through the actual recursive calls."""
    while frame:
        if frame.f_code.co_name=='normalize':
            outer=frame.f_back
            if outer.f_code.co_name in ('child_call','_normalize'):
                local=outer.f_locals
                label=local['labels'][label]
                site=local['vs'][site]
        frame=frame.f_back
    return label,site


class Experiment:
    def __init__(self, target=None, trace_guards=True):
        self.target=target
        self.trace_guards=trace_guards
        self.seen=[]
        self.blocked=[]
        self.guards=[]
        self.clearances=[]
        self.expansion_reads=[]
        self.four_row_reads=[]
        self.four_seen={}
        self.expansion_writes=[]
        self.anchor=None
        self.error=None

    def omit(self,j,v):
        local_frame=sys._getframe(1)
        pair=physical(local_frame,j,v)
        self.seen.append((local_frame.f_code.co_name,pair))
        if pair==self.target and not self.blocked:
            self.blocked.append((local_frame.f_code.co_name,pair))
            return True
        return False

    def hook(self, frame,event,arg):
        if frame.f_code.co_filename != str(SOURCE/'producer.py'):
            return None
        name=frame.f_code.co_name
        if name=='support' and event=='call' and self.anchor is None:
            parent=frame.f_back.f_locals
            if parent.get('middle') and parent.get('anchor') is None:
                cursor=frame.f_back
                while cursor:
                    if cursor.f_code.co_name=='_normalize':
                        outer=cursor
                    cursor=cursor.f_back
                self.anchor=len(outer.f_locals['path'])-1
        if event=='line' and name=='lift_root_path' and frame.f_lineno==self.guard_line:
            local=frame.f_locals
            j,v=physical(frame,local['x'],local['child'])
            used=sorted(physical(frame,k,local['child'])[0] for k in local['used'])
            self.guards.append((j,v,used,local['width'][local['child']]))
        if event=='return' and name=='normalize_four':
            self.four_seen.pop(id(frame),None)
        if event=='line' and name=='normalize_four' and frame.f_lineno==self.four_line:
            local=frame.f_locals
            j,v=physical(frame,local['j'],local['children'][local['i']])
            key=(local['i'],local['j'])
            seen=self.four_seen.setdefault(id(frame),set())
            # Inlined comprehensions can generate more line events after the write.
            if key not in seen:
                self.four_row_reads.append((j,v,local['j'] in local['roots'][local['i']]))
                seen.add(key)
        if event=='line' and name=='_normalize' and frame.f_lineno==self.expansion_line:
            local=frame.f_locals
            j,v=physical(frame,local['j'],local['c'])
            self.expansion_reads.append((j,v,bool(local['current'][local['j']]>>local['c']&1)))
        if event=='call' and name=='change' and frame.f_locals['add']:
            j,v=physical(frame,frame.f_locals['j'],frame.f_locals['c'])
            self.expansion_writes.append((j,v))
        if name=='clear_role' and event=='return' and 'used' in frame.f_locals:
            local=frame.f_locals
            x,c=physical(frame,local['x'],local['child'])
            y=physical(frame,local['y'],local['child'])[0]
            sites=[physical(frame,local['x'],v)[1] for v in local['used']]
            self.clearances.append((c,x,y,sites))
        return self.hook

    def run(self,tree,start,q,calibrate=False):
        source=(SOURCE/'producer.py').read_text()
        # Intercept the four stock physical loss emitters. Only one original
        # write and its snapshot may be suppressed. All original guards still run.
        substitutions=[
            (' def change(j,c,add):\n  if add:',
             ' def change(j,c,add):\n  if not add and omit(j,c):return\n  if add:'),
            (' for v in reversed(used):current[x]&=~(1<<v);path.append(current[:])',
             ' for v in reversed(used):\n  if not omit(x,v):current[x]&=~(1<<v);path.append(current[:])'),
            ('    for v in reversed(used):state[x]&=~(1<<v);path.append(state[:])',
             '    for v in reversed(used):\n        if not omit(x,v):state[x]&=~(1<<v);path.append(state[:])'),
            ('            if not add:\n                proper=',
             '            emit=True\n            if not add:\n                proper='),
            ('                current[x]&=~(1<<child)\n            else:current[x]|=1<<child\n            path.append(current[:])',
             '                if omit(x,child):emit=False\n                else:current[x]&=~(1<<child)\n            else:current[x]|=1<<child\n            if emit:path.append(current[:])')]
        gated=source
        for original,replacement in substitutions:
            assert gated.count(original)==1
            gated=gated.replace(original,replacement)
        def compiled():
            altered=ModuleType('withholding_arm')
            altered.__dict__['omit']=self.omit
            exec(compile(gated,str(SOURCE/'producer.py'),'exec'),altered.__dict__)
            return altered
        module=worker if self.target is None else compiled()
        effective=source if self.target is None else gated
        self.guard_line=next(i for i,l in enumerate(effective.splitlines(),1) if 'len(used)!=width[child]' in l)
        self.expansion_line=next(i for i,l in enumerate(effective.splitlines(),1)
                                 if 'if not current[j]>>c&1:change(j,c,True)' in l)
        self.four_line=next(i for i,l in enumerate(effective.splitlines(),1)
                            if 'if j not in roots[i]:roots[i].add(j)' in l)
        previous=sys.gettrace()
        try:
            if self.trace_guards:
                sys.settrace(self.hook)
            path=module.normalize(start,tree,len(start),q)
        except module.ConstructionFailure as exc:
            self.error=str(exc.original)
            path=exc.path
        finally:
            sys.settrace(previous)
        if calibrate:
            assert self.target is None and path==compiled().normalize(start,tree,len(start),q)
        return path


def validate_prefix(tree,q,path):
    # The archive verifier's complete-path method requires a final exact rank.
    # Use its independent profile and the same primitive/excursion tests on a partial prefix.
    peak=0
    assert verifier.profile_check(tree,len(path[0]),path[0])==q
    for i,state in enumerate(path):
        current=verifier.profile_check(tree,len(state),state)
        cost=sum(abs(a-b) for a,b in zip(current,q))
        assert cost<=1
        peak=max(peak,cost)
        if i:
            edit(path[i-1],state)
    return peak
