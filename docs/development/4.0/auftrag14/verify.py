"""Research artifact checks, not a product qualification/test cycle."""
import csv,io,json,hashlib,zipfile,struct,subprocess
from pathlib import Path

here=Path(__file__).resolve().parent;root=here.parents[3];v=here/'validation'
sha=lambda b:hashlib.sha256(b).hexdigest()
summary=json.loads((v/'SUMMARY.json').read_text());assert len(summary)==75
assert sum(s['bars'] for s in summary)==1800
def read(z,name):
    return [{k:int(v) for k,v in r.items()} for r in csv.DictReader(io.StringIO(z.read(name).decode()))]
def vlq(b,at):
    value=0
    while True:
        byte=b[at];at+=1;value=(value<<7)|(byte&127)
        if byte<128:return value,at
def smf(data):
    assert data[:4]==b'MThd'
    assert struct.unpack('>IHHH',data[4:14])==(6,1,10,960)
    offset=14;tracks=[]
    for track in range(10):
        assert data[offset:offset+4]==b'MTrk'
        size=struct.unpack('>I',data[offset+4:offset+8])[0]
        chunk=data[offset+8:offset+8+size];offset+=8+size
        at=tick=0;events=[];ended=False
        while at<len(chunk):
            delta,at=vlq(chunk,at);tick+=delta
            status=chunk[at];at+=1
            if status==255:
                kind=chunk[at];at+=1;size,at=vlq(chunk,at);at+=size
                if kind==47:assert size==0;ended=True
            else:
                assert status&240 in (128,144,176)
                a,b=chunk[at:at+2];at+=2
                assert a<128 and b<128
                typ=int(status&240==176)
                events.append((tick,typ,(status&15)+1,a,b if status&240!=128 else 0))
        assert at==len(chunk) and ended
        tracks.append(events)
    assert offset==len(data)
    return tracks

with zipfile.ZipFile(v/'RAW_TRACES.zip') as z:
    assert z.testzip() is None
    raw_count=len(z.namelist());assert raw_count>=375
    for rec in summary:
        b=z.read(rec['case']+'-events.csv');assert sha(b)==rec['event_sha256']
        active=set();count=0
        for e in read(z,rec['case']+'-events.csv'):
            if e['type']:continue
            key=e['channel'],e['note']
            if e['value']:assert key not in active;active.add(key);count+=1
            else:assert key in active;active.remove(key)
        assert not active and count==rec['note_ons']
    identical=[]
    for c in (*range(6,14),17):
        hashes={rec['event_sha256'] for rec in summary if rec['case'] in [f'c{c:02}-g{g}' for g in range(4)]}
        assert len(hashes)==1;identical.append(c)
    left=read(z,'c06-g0-events.csv');right=read(z,'c06-g0-smallblock-events.csv')
    assert len(left)==len(right)
    assert all({k:v for k,v in a.items() if k!='sample'}=={k:v for k,v in b.items() if k!='sample'} for a,b in zip(left,right))
    maximum=max(abs(a['sample']-b['sample']) for a,b in zip(left,right));assert maximum==0
    (v/'BLOCK_CHECK.json').write_text(json.dumps(dict(case='c06-g0',blocks=[480,127],ordered_payload_equal=True,events=[len(left),len(right)],maximum_sample_difference=maximum),indent=2)+'\n')
    smfs=sorted((v/'midi').glob('*.mid'));assert len(smfs)==16
    for f in smfs:
        tracks=smf(f.read_bytes());events=read(z,f.stem+'-events.csv')
        for output in range(9):
            expected=[(round(e['sample']/30),e['type'],e['channel'],e['note'],e['value']) for e in events if e['output']==output]
            assert tracks[output+1]==expected,(f.name,output)
    cc=[]
    for case in ('c05-g0','c06-g0','c06-g0-melody'):
        rec=next(s for s in summary if s['case']==case);at=rec['requests'][0]['adopt_sample']
        events=read(z,case+'-events.csv');entry=dict(case=case,adopt_sample=at,lf_controllers={})
        for controller in (1,11):
            own=[e for e in events if e['type']==1 and e['channel']==1 and e['note']==controller]
            before=next(e for e in reversed(own) if e['sample']<at)
            window=[e for e in own if at<=e['sample']<=at+24000]
            entry['lf_controllers'][str(controller)]=dict(last_before=before,first_half_second=window)
        cc.append(entry)
    (v/'CC_BOUNDARIES.json').write_text(json.dumps(cc,indent=2)+'\n')
with zipfile.ZipFile(v/'MIDI_LISTENING.zip') as z:
    assert z.testzip() is None
    assert len(z.namelist())==17
    for f in (v/'midi').iterdir():assert z.read(f.name)==f.read_bytes()

baseline='47ac36e';product=['Source','data','Tests','tools','CMakeLists.txt','.github']
subprocess.run(['git','diff','--exit-code',baseline,'--',*product],cwd=root,check=True,stdout=subprocess.DEVNULL)
tracked_changed=subprocess.check_output(['git','diff','--name-only',baseline],cwd=root,text=True).splitlines()
untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=root,text=True).splitlines()
assert all(p.startswith('docs/development/4.0/auftrag14/') or p=='docs/development/4.0/INVESTIGATION_14.md' for p in tracked_changed+untracked)
trees={p:subprocess.check_output(['git','rev-parse',baseline+':'+p],cwd=root,text=True).strip() for p in product}
checked=dict(base=baseline,renders=75,bars=1800,balanced_physical_ledgers=75,custom_grid_identical_scenarios=identical,
    raw_csv_count=raw_count,zip_crc_valid=True,smf_matches_rounded_production_events=16,maximum_sample_difference_480_127=maximum,
    product_paths_unmodified=True,scope='Research artifacts only; no new product/host/Windows/ASan/export qualification.')
(v/'ARTIFACT_CHECK.json').write_text(json.dumps(checked,indent=2)+'\n')
internal=[
 'docs/research/john-williams/STROMSCORE_John_Williams_Profil_Kanonisch.md',
 'docs/research/john-barry/Stilprofil_John_Barry.txt',
 'docs/research/shared/Musikalisches_Vokabular_Gesamtfassung_2026-11-24.txt',
 'docs/research/jerry-goldsmith/STROMSCORE_Jerry_Goldsmith_Forschung_Konsolidiert.md',
 'docs/research/bernard-herrmann/Spannungsgrammatik_Tiefenrecherche.md',
 'docs/research/bernard-herrmann/STROMSCORE_Bernard_Herrmann_Vokabular_Kanonisch.md',
 'docs/research/ennio-morricone/STROMSCORE_Ennio_Morricone_Nachtrag_Lolita_Lyrik.md',
 'docs/research/ennio-morricone/STROMSCORE_Ennio_Morricone_Vokabular_Kanonisch.md',
 'docs/research/john-carpenter/STROMSCORE_John_Carpenter_Tiefenrecherche_Vertiefung.md']
files=sorted(p for p in here.rglob('*') if p.is_file() and p.name!='MANIFEST.json')+[here.parent/'INVESTIGATION_14.md']
manifest=dict(base=baseline,branch='develop/stromscore-4.0',product_git_objects_unchanged=trees,
    research_sha256={str(p.relative_to(root)):sha(p.read_bytes()) for p in files},
    internal_sources_sha256={p:sha((root/p).read_bytes()) for p in internal})
(v/'MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(checked,ensure_ascii=False))
