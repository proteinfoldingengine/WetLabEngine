"""Follow the actual case writer and the two consumers of archived or typed inputs."""
from collections import Counter
import json
import sys
from pinned import certificate, producer, verifier, Pruning


def observed(function,*args):
    tracked={producer.produce.__code__:'producer.produce',
             producer.normalize.__code__:'producer.normalize',
             verifier.verify.__code__:'verifier.verify',
             verifier.path_check.__code__:'verifier.path_check',
             Pruning.aggregate.__code__:'Pruning.aggregate'}
    counters=Counter({n:0 for n in tracked.values()})
    def profile(frame,event,arg):
        if event=='call' and frame.f_code in tracked:
            counters[tracked[frame.f_code]]+=1
    old=sys.getprofile()
    try:
        sys.setprofile(profile)
        answer=function(*args)
    finally:
        sys.setprofile(old)
    return answer,counters


def main():
    frozen=certificate()
    written,writer=observed(producer.produce)
    assert written==frozen
    validation,reader=observed(verifier.verify,written)
    assert validation['status']=='VERIFIED' and validation['cases']==7236
    c=written['cases'][156]
    spec=c['spec']; tree=verifier.SHAPES[spec['tree']]
    initial,expanded,endpoint=c['path']
    reference=producer.normalize(expanded,tree,spec['k'],spec['q'])
    assert reference==[expanded,endpoint]
    # Exercise exactly the official verifier's stored-input equality for this registered case.
    expected=verifier.model(tree,spec['q'],spec['k'],spec['permutation'],spec['mode'])[1]
    assert expected==initial and expected!=expanded
    # Verify the prepared case at the admitted path layer, then submit it to the stock campaign verifier.
    alt_peaks=verifier.path_check(tree,spec['k'],spec['q'],reference,expanded,endpoint)
    prepared=dict(c,start=expanded,path=reference)
    altered=dict(written,cases=list(written['cases']))
    altered['cases'][156]=prepared
    try:
        verifier.verify(altered)
    except ValueError as exc:
        assert str(exc)=='width/start'
        rejection=str(exc)
    else:
        raise AssertionError('registered preparation unexpectedly accepted')
    assert writer['Pruning.aggregate']==reader['Pruning.aggregate']==0
    return dict(production_calls=writer,verification_calls=reader,campaign_rows=validation['cases'],
                certificate_equals_reproduced_document=True,case_keys=sorted(c),factual_start=initial,
                preheld_start=expanded,common_endpoint=endpoint,stock_verifier_row=validation['results'][156],
                prepared_verifier_local_peaks=alt_peaks,prepared_campaign_rejection=rejection)


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
