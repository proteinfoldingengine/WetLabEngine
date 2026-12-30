"""Run against the same pinned checkout as check.py."""
from pathlib import Path
import sys, csv, json, hashlib, math
files=[["Tmp/TOE/Round15/challenge15_final_bundle/bullet_cluster_offset_template.csv","6b5800639aeecf79f3bdd37bee3e751b10d5e4e6"],["Tmp/TOE/Round15/challenge15_scoreable/bullet_cluster_tighter_pass_score.json","2d9801af6013c3ba1e08badf4b13628d4261baa5"],["Tmp/TOE/Round15/challenge15_scoreable/bullet_cluster_first_offset_score.json","3ac1f4b8d580bc2292e1c302532f638dd44c7269"],["Tmp/TOE/Round15/challenge15_bullet_hardening/bullet_hardening_packet.json","42f88cc3ecdef47cf2375631d6e4f9427a9a0a12"],["Tmp/TOE/Round15/ROUND15_REPLICATION_GUIDE.md","4005af261cf00b021607dd6e0880fd60ce20ea2d"]]
texts=[]
for path,sha in files:
    raw=(Path(sys.argv[1])/path).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
    texts.append(raw.decode())
rows=list(csv.DictReader(texts[0].splitlines()))
score,first,lock=map(json.loads,texts[1:4])
assert lock['source_lock']['offset_table_support']['page']==8
assert first['verdict']==score['verdict']=='positive_signal'
# Table 2, gas x and y followed by mass x and y in arcmin
table=[(1.06,.84,.26,-.01),(-.73,.10,-.05,0)]
assert len(rows)==2
sx=float(rows[0]['gas_peak_x_kpc'])/1.06
sy=float(rows[0]['gas_peak_y_kpc'])/.84
print('Implied scales',sx,sy)
for row,coords in zip(rows,table):
    for field,q,scale in zip(('gas_peak_x_kpc','gas_peak_y_kpc','mass_peak_x_kpc','mass_peak_y_kpc'),coords,(sx,sy,sx,sy)):
        assert math.isclose(float(row[field]),q*scale,abs_tol=1e-10)
    x,y,u,v=coords
    d=math.hypot((x-u)*sx,(y-v)*sy)
    key=row['component']+'_offset_kpc'
    assert abs(d-score[key])<1e-10 and abs(d-float(row['offset_kpc']))<1e-10
    print(row['component'],round(first[key],1),round(d,3),round(math.hypot(x-u,y-v)*260,3))
