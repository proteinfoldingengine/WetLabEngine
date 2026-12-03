"""Verify the actual remote membership losses emitted by the stock normalizer."""
import model_run as w

def crossings(tree,res):
    names,p,_=w.layout(tree);pal=res['palette']
    a,b=map(names.index,('A','B'))
    def overlap(frame):
        return w.held(frame,a,pal)&w.held(frame,b,pal)
    records=[]
    for step,(f,g) in enumerate(zip(res['path'],res['path'][1:]),1):
        before,after=overlap(f),overlap(g)
        if not before or after:continue
        assert len(before)==1
        j,=(j for j in range(len(pal)) if f[j]!=g[j])
        v=(f[j]^g[j]).bit_length()-1
        assert v in (a,b) and pal[j] in before and f[j]>g[j]
        views=[[i for i in range(len(names)) if z>>i&1] for z in f]
        rec=w.engine.atomic(p,views,j,v)
        assert w.verify.verify_atomic(rec)==(rec['delta_h'],rec['trigger'])
        assert rec['after']==[[i for i in range(len(names)) if z>>i&1] for z in g]
        records.append(dict(step=step,site=names[v],label=pal[j],receipt=rec))
    return records

def marked_receiver(out):
    from experiment import save,sample_trace
    tree,rows=w.fixture();(_,_,after,source),=w.cuts(tree,rows)
    h,a,b=tree[1];tree=('G',(a,h,b))
    pal=[5,6,0,1,2,3,4]
    # Regenerate source receipt in the same physical site and label numbering as the remote one.
    names,p,_=w.layout(tree);raw=w.encode(names,rows,pal)
    src=w.engine.atomic(p,[[i for i in range(len(names)) if z>>i&1] for z in raw],pal.index(2),names.index('R'))
    assert w.verify.verify_atomic(src)==(0,True)
    assert src['after']==[[i for i in range(len(names)) if z>>i&1] for z in w.encode(names,after,pal)]
    uncut,cut=[w.run(tree,arm,pal) for arm in (rows,after)]
    def six_at_both(f):
        z=f[pal.index(6)]
        return all(z&(1<<names.index(n)) for n in ('A','B'))
    assert all(six_at_both(f) for f in uncut['path'])
    last=crossings(tree,cut)[-1]
    assert last['step']==cut['steps']==157 and last['site']=='B' and last['label']==6
    assert last['receipt']['trigger'] and last['receipt']['tau_before']==1 and last['receipt']['tau_after']==2
    assert six_at_both(cut['path'][0]) and six_at_both(cut['path'][-2]) and not six_at_both(cut['path'][-1])
    assert not crossings(tree,uncut)
    save(out,'remote_atomic_receipts.json.gz',dict(tree=tree,palette=pal,source=src,remote=last,
        source_state=w.encode(names,rows,pal),uncut=sample_trace(uncut),cut=sample_trace(cut)))
    return dict(uncut_steps=uncut['steps'],cut_steps=cut['steps'],source=['R',2],remote=['B',6],
                remote_final_step=last['step'],both_positive_covers=[1,2],
                remote_label_at_both_throughout_uncut=True)
