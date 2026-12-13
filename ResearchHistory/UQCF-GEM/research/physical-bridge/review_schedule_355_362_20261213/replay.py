"""Reproduce the frozen, unnumbered PRs. No network, secrets or branch writes."""
import base64, hashlib, io, json, math, os, re, subprocess, sys, tarfile, tempfile, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from fractions import Fraction as Q

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT.relative_to(HERE.parents[4])
PINS = json.loads((HERE/'pins.json').read_text())
TESTS = {
 '355': [('audit','result')],
 '356': [('audit','result')],
 '358': [('paired','result'),('verify','supplement')],
 '359': [('verify_process_phase',None),('study','result'),('boundary','boundary')],
 '360': [('audit','result'),('directional','directional')],
 '361': [('audit','result')],
 '362': [('access','result'),('endpoints','endpoint-result'),('cut','cut-result')]
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git(*args):
    return subprocess.check_output(['git','-C',str(HERE),*args])

def same(a,b,field=''):
    # A metric produced by max(0, float_error) can serialize as integer 0.
    # Only continuous residuals have this exception. Counts stay type-exact.
    if field=='max_errors' and type(a) is dict and type(b) is dict:
        return a.keys()==b.keys() and all(
            type(a[k]) in (int,float) and type(b[k]) in (int,float) and
            0 <= a[k] and 0 <= b[k] and same(float(a[k]),float(b[k])) for k in a)
    if type(a) is not type(b):
        return False
    if type(a) is dict:
        return a.keys()==b.keys() and all(same(v,b[k],k) for k,v in a.items())
    if type(a) is list:
        return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    if type(a) is float:
        return math.isfinite(a) and math.isfinite(b) and abs(a-b)<=1e-9
    return a==b

def unpack(directory):
    for arc in directory.glob('*.b64'):
        raw=base64.b64decode(b''.join(arc.read_bytes().split()),validate=True)
        assert sha(raw) in (directory/'README.md').read_text()
        if arc.name.endswith('zip.b64'):
            z=zipfile.ZipFile(io.BytesIO(raw))
            members=[(f,z.read(f)) for f in z.namelist()]
        else:
            z=tarfile.open(fileobj=io.BytesIO(raw),mode='r:xz')
            members=[(f.name,z.extractfile(f).read()) for f in z if f.isfile()]
        for name,data in members:
            assert Path(name).name==name and not (directory/name).exists()
            (directory/name).write_bytes(data)

def load_sources(tmp):
    prior=None
    for n,p in PINS.items():
        if n!='357':
            if prior:
                assert p['base']==prior
            prior=p['head']
        d=tmp/p['dir']
        d.mkdir()
        prefix=BASE/d.name
        expected={str(prefix/f) for f in p['files']}
        assert set(git('diff','--name-only',p['base'],p['head']).decode().splitlines())==expected
        for f in p['files']:
            rel=str(prefix/f)
            blob=git('show',p['head']+':'+rel)
            (d/f).write_bytes(blob)
            if n!='357':
                assert git('rev-parse',p['head']+':'+rel)==git('rev-parse',PINS['362']['head']+':'+rel)
        unpack(d)
        yield n,d

def manuscript(d):
    md=(d/'README.md').read_text()
    defs=re.findall(r'^\[\^(\d+)\]: ',md,re.M)
    assert list(map(str,range(1,57)))==defs and 'revision 18' in md
    assert all(PINS[n]['head'] in md for n in ('355','356'))
    z=zipfile.ZipFile(next(d.glob('*.docx')))
    assert z.testzip() is None
    w='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    main=ET.fromstring(z.read('word/document.xml'))
    refs=[i.get(w+'id') for i in main.iter(w+'footnoteReference')]
    ids=[i.get(w+'id') for i in ET.fromstring(z.read('word/footnotes.xml')).iter(w+'footnote') if int(i.get(w+'id'))>0]
    assert len(set(ids))==56 and set(ids)==set(refs)==set(defs)
    return dict(footnotes=len(ids),calls=len(refs),markdown_definitions=len(defs),zip_crc='ok')

def controls(data):
    # Selected reconstruction checks independent of the producer implementations.
    def eq(f,v):
        assert abs(f-float(v))<1e-12,(f,v)
    f=data['355/audit']['focus_qutrit']
    assert [f['P1_rank_before'],f['P1_rank_after']]==[1,2]
    eq(f['P1_sharp_probability_before'],Q(5,14))
    eq(f['P1_sharp_probability_after'],Q(29,110))
    eq(data['356/audit']['focus']['selected_pointer_guard'], Q(2*4,3)*Q(1,4))
    p=Q(2,3)*Q(1,2)*Q(1,4)*Q(5,14)/Q(55,56)
    eq(data['358/paired']['focus']['flag'],p)
    eq(data['358/paired']['focus']['reflection_gain'],2*p)
    assert data['358/verify']['mod101_minor_lower_bounds']==[26,69,27]
    f=data['359/study']['focus']
    a,b,c=Q(47,330),Q(81,110),Q(4,33)
    h=Q(27,110)
    det=(a*b-h*h)*c-3*(a*Q(4,55)**2+b*Q(4,165)**2-2*h*Q(4,55)*Q(4,165))
    assert det==Q(f['live_three_copy_weight'])==Q(148,33275)!=Q(f['dephased_three_copy_weight'])
    for t,item in zip([Q(1,5),Q(1,2)],data['360/audit']['focus'],strict=True):
        eq(item['conditional_exact_recovery'],2/(2+3*t))
    survival=Q(7,8)**11
    eq(data['361/audit']['focus'][11]['old_record_exact_recovery'],1-survival)
    eq(data['362/access']['focus']['11']['collective_code'],survival+(1-survival)/6)
    eq(data['362/endpoints']['endpoint_full_probabilities']['11'],data['362/cut']['qutrit_depth_11']['success'])
    for bad in [{},{'x':1,'y':0},{'x':1.1},{'x':float('nan')},{'x':True},{'x':[1.0]}]:
        assert not same({'x':1.0},bad)
    def error(x):
        return {'max_errors':{'raw_phase_pair_distance':x}}
    assert same(error(0),error(3.3306690738754696e-16))
    for value in (1.1e-9, -1e-12, False, float('nan'), '0'):
        assert not same(error(0),error(value))
    assert not same({'counts':{'x':0}},{'counts':{'x':0.0}})
    assert not same([1,2],[1,2,2]) and not same([1,2],[2,1])

def main():
    assert __debug__
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True)
    report={'source':{},'programs':{},'python':sys.version.split()[0]}
    record={}
    with tempfile.TemporaryDirectory() as tmp:
        for n,d in load_sources(Path(tmp)):
            report['source'][n]={x.name:sha(x.read_bytes()) for x in sorted(d.iterdir())}
            if n=='357':
                report['manuscript']=manuscript(d)
                continue
            for script,target in TESTS[n]:
                raw=subprocess.check_output([sys.executable,'-B',script+'.py'],cwd=d,
                    env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'},timeout=240)
                (out/(n+'-'+script+'.json')).write_bytes(raw)
                key=n+'/'+script
                result=record[key]=json.loads(raw)
                info=report['programs'][key]={'sha256':sha(raw)}
                if target:
                    archived=(d/(target+'.json')).read_bytes()
                    info['expected_sha256']=sha(archived)
                    info['byte_equal']=raw==archived
                    assert same(result,json.loads(archived)),key
                else:
                    assert result['status']=='PASS'
                print(key,info.get('byte_equal','PASS'),flush=True)
        controls(record)
        review=HERE/'pr358'
        assert sha((review/'review358.zip').read_bytes())=='53aa7394f6f53c711c455c32df5933823bb4ef75b1e6728d55ac2c6c68563cf2'
        z=zipfile.ZipFile(review/'review358.zip')
        for f in z.namelist():
            assert z.read(f)==(review/f).read_bytes()
        meta=json.loads(z.read('manifest.json'))
        assert meta['proof_commit']==PINS['358']['head'] and meta['proof_sha256']==report['source']['358']['README.md']
        assert json.loads(z.read('verdict.txt'))[0]['verdict']=='ACCEPTED'
        report['selected_checks']='pass'
        (out/'report.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')

if __name__=='__main__':
    main()
