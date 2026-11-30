"""Measure boundary-time identifiability from a participant's projected archived history."""
from itertools import groupby
import json
from link import incident
from replay import PALETTE,record


def view(rows,z,indexed):
    if indexed:
        return tuple((i,tuple(row)) for i,row in enumerate(rows) if z in row)
    return incident(rows,z)


def timing(history,target):
    # A participant with no primitive clock sees only changes in its own readout.
    local_word=lambda xs:tuple(k for k,_ in groupby(xs))
    word=local_word(history[:target+1])
    same_word=[i for i in range(len(history)) if local_word(history[:i+1])==word]
    same_snapshot=[i for i,x in enumerate(history) if x==history[target]]
    # Compare available fixed-length windows, with no start sentinel or timestamps.
    for size in range(1,target+2):
        window=history[target+1-size:target+1]
        if sum(history[i+1-size:i+1]==window for i in range(size-1,len(history)))==1:
            break
    else:
        size=None
    return {"same_snapshot":same_snapshot,"same_local_change_history":same_word,
            "unique_synchronous_window_length":size}


if __name__=="__main__":
    doc=record()
    a,b=doc["facts"]["balancing"]
    marks=[a["start"],b["start"],b["end"]]
    assert marks==[0,36,70]
    result={}
    for z in sorted(PALETTE):
        result[z]={}
        for indexed in (False,True):
            history=[view(rows,z,indexed) for rows in doc["path"]]
            result[z]["all_indexed_incident_rows" if indexed else "triple_link"]={
                mark:timing(history,mark) for mark in marks}
    print(json.dumps(result,sort_keys=True,indent=2))
