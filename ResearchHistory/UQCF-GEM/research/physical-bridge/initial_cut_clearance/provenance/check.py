"""Run beside the pinned #219 evidence, in its provenance subdirectory."""
from collections import Counter
import json
from pathlib import Path
import sys
BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))
from fixtures import NEW, ROWS27

def run(word, boundary):
    f = (1, 3, 2, 0)
    rows = [set(r) for r in ROWS27[:19]] + [{f.index(z) for z in r} for r in ROWS27[19:]]
    initial = [r.copy() for r in rows]
    parent = {v:u for u,vs in NEW.items() for v in vs}
    owners = {(z,v):v for v,r in enumerate(rows) for z in r}
    fixed_total = len(owners)
    for edit in bytes.fromhex(word)[:boundary]:
        z,v = divmod(edit//2,27)
        if edit%2:
            assert z not in rows[v]
            rows[v].add(z)
        else:
            assert z in rows[v] and z in rows[parent[v]]
            assert all(z not in rows[c] for c in NEW.get(v,()))
            rows[v].remove(z)
            for key, site in owners.items():
                if key[0]==z and site==v:
                    owners[key]=parent[v]
        assert len(owners)==fixed_total and all(z in rows[v] for (z,_),v in owners.items())
    perm={6:7,7:6,10:11,11:10,14:15,15:14}
    iso=all({f[z] for z in r}==rows[perm.get(v,v)] for v,r in enumerate(initial))
    masses=Counter((z,v) for (z,_),v in owners.items())
    return dict(source_owns_initial_unit=owners[2,16]==16,owner_of_initial_source_unit=owners[2,16],
                source_mass=masses[2,16],parent_mass=masses[2,3],source_holds=2 in rows[16],
                bare_isomorphic_to_initial=iso,units=fixed_total)

if __name__=="__main__":
    paths=json.loads((BASE/"paths.json").read_text())["changed_branch"]
    print(json.dumps({name:run(paths[arm],n) for name,arm,n in
                      [("initial","stock",0),("late","stock",108),("omission","held",108)]},indent=2,sort_keys=True))
