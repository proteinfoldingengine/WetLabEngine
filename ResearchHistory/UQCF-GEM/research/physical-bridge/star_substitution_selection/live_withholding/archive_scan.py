"""Screen registered nested calls for the same first-pass primitive and later donor."""
from collections import Counter
import json
from assay import Experiment, packets, validate_prefix, verifier, worker
from worker import archive, observe


def scan():
    counts=Counter()
    examples=[]
    attempts=[]
    for i,row in enumerate(archive()['records']):
        if row['identity'][0]!='N' or len(row['tree'])!=4 or row['q'][0]==4:
            continue
        counts['applicable_records']+=1
        tree=verifier.frozen(row['tree'])
        s,q=row['start'],row['q']
        base=observe(tree,q,s)
        assert base['path']==row['path']
        e=Experiment()
        baseline=e.run(tree,s,q,calibrate=True)
        assert baseline==row['path']
        ch,par,_=verifier.topology(tree)
        transfers,_=packets(baseline,par)
        pairs={(x,v) for step,(x,v,ids) in transfers.items() if step<=base['boundary'] and ids
               for c,donor,y,sites in e.clearances
               if x==donor and v in worker.vertices(ch,c)[1:] and v not in sites}
        for pair in sorted(pairs):
            counts['positive_earlier_losses_absent_from_later_donor']+=1
            a=Experiment(pair)
            path=a.run(tree,s,q)
            if not a.blocked:
                counts['no_matching_loss_emitter']+=1
                continue
            # Confirm the gate skipped this very first positive withdrawal, not a later call.
            first=next(n for n,z in transfers.items() if z[:2]==pair)
            if path[:first]!=baseline[:first] or path[first:first+1]==baseline[first:first+1]:
                counts['gate_did_not_remove_this_early_loss']+=1
                continue
            if a.error:
                counts['stopped_in_worker']+=1
                counts['error_'+a.error]+=1
                try:
                    validate_prefix(tree,q,path)
                    prefix_valid=True
                except (ValueError,AssertionError):
                    prefix_valid=False
                counts['stopped_with_valid_returned_prefix' if prefix_valid else 'stopped_with_out_of_domain_prefix']+=1
                attempts.append(dict(record=i,identity=row['identity'],loss=pair,edit=first,
                                     emitter=a.blocked[0][0],originals=transfers[first][2],error=a.error,
                                     returned_prefix_valid=prefix_valid))
                continue
            try:
                verifier.path_check(tree,len(s),q,path,s,row['end'])
            except ValueError:
                counts['failed_independent_path_check']+=1
                continue
            changed=any((c,x,y)==(c2,x2,y2) and pair[1] in set(w)-set(v) and pair[0]==x
                        for c,x,y,v in e.clearances for c2,x2,y2,w in a.clearances)
            counts['verified_with_additional_clearance_site' if changed else 'verified_without_that_switch']+=1
            if changed:examples.append([i,list(pair)])
    return dict(counts=dict(counts),examples=examples,attempts=attempts)


if __name__=='__main__':
    print(json.dumps(scan(),sort_keys=True,indent=2))
