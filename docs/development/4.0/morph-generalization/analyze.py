"""Read-only authoring/geometry analysis. Never creates playable transition data.

Uses actual profile overrides and chord classes; Z0 structural candidates are not
musical approvals. Component/sequence/performer contexts remain a separate check.
"""
from pathlib import Path
import json,hashlib,copy,collections,csv,math,sys,zipfile
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
FILES=['data/harmony/catalog.json','data/harmony/chord_types.json','data/harmony/profiles.json','data/harmony/arrangements.json','data/herrmann/vocabulary.json','data/goldsmith/vocabulary.json']

def load(p):return json.loads((ROOT/p).read_text())

def topology(pool):
    groups={}
    for t in pool:groups.setdefault(tuple(t['xyz'][:2]),[]).append(t['id'])
    # Same weighted XY metric as stock selection; no Z in this spatial question.
    nodes=[{'xy':list(p),'ids':ids} for p,ids in sorted(groups.items())]
    def clip(poly,ax,ay,c):
        result=[]
        if not poly:return result
        for a,b in zip(poly,poly[1:]+poly[:1]):
            va=ax*a[0]+ay*a[1]-c;vb=ax*b[0]+ay*b[1]-c
            if va<=1.e-12:result.append(a)
            if va*vb<0:
                t=va/(va-vb);result.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
        return result
    edges=set()
    for i,node in enumerate(nodes):
        px,py=node['xy'][0],.7*node['xy'][1];poly=[(0.,0.),(1.,0.),(1.,.7),(0.,.7)]
        lines=[]
        for j,q in enumerate(nodes):
            if i==j:continue
            qx,qy=q['xy'][0],.7*q['xy'][1];ax,ay=qx-px,qy-py;c=(qx*qx+qy*qy-px*px-py*py)/2
            lines.append((j,ax,ay,c));poly=clip(poly,ax,ay,c)
        for j,ax,ay,c in lines:
            if any(math.hypot(a[0]-b[0],a[1]-b[1])>1.e-8 and abs(ax*(a[0]+b[0])/2+ay*(a[1]+b[1])/2-c)<1.e-9 for a,b in zip(poly,poly[1:]+poly[:1])):
                edges.add(tuple(sorted((i,j))))
    # Topological connectivity is checked only for geometric nodes, not a
    # guarantee that a musically suitable interpolation exists on every edge.
    seen={0} if nodes else set()
    while True:
        expanded=seen|{b for a,b in edges if a in seen}|{a for a,b in edges if b in seen}
        if expanded==seen:break
        seen=expanded
    assert len(seen)==len(nodes)
    pairs=set()
    for a,b in edges:
        for x in nodes[a]['ids']:
            for y in nodes[b]['ids']:pairs.add(tuple(sorted((x,y))))
    colocated=[n for n in nodes if len(n['ids'])>1]
    return nodes,sorted(edges),sorted(pairs),colocated

def analyze():
    catalog=load(FILES[0]);types={x['id']:x for x in load(FILES[1])['types']}
    raw={x['id']:x for x in catalog['templates']};profiles=load(FILES[2])['profiles'];arr=load(FILES[3])
    recipes={x['id']:x for x in arr['recipes']};bindings={x['template_id']:x['recipe'] for x in arr['bindings']}
    def period(t):return t.get('period_bars',8)
    def bass(c):return c['root'] if c['bass'] is None else c['bass']
    def pcs(c):return {(c['root']+v)%12 for v in types[c['type']]['intervals']}
    def at(t,bar):
        for c in t['chords']:
            if bar<c['bars']:return c
            bar-=c['bars']
        raise AssertionError('outside declared period')
    def bounds(t):
        out=[0]
        for c in t['chords']:out.append(out[-1]+c['bars'])
        assert out[-1]==period(t)
        return out
    def compare(a,b):
        result={'a':a['id'],'b':b['id'],'xy_distance':round(math.hypot(a['xyz'][0]-b['xyz'][0],.7*(a['xyz'][1]-b['xyz'][1])),8),
                'periods_bars':[period(a),period(b)],'recipe_change':bindings[a['id']]!=bindings[b['id']],
                'authored_geometry':bool(a.get('voicings') or b.get('voicings')),
                'authored_holds':any(v['held'] for t in (a,b) for v in t.get('voicings',[])),
                'requires_runtime_role_and_component_review':True,'musically_approved':False,'fields':[]}
        if period(a)!=period(b):result['structural_class']='different_periods_regular_entry_or_declared_mapping';return result
        cuts=sorted(set(bounds(a)+bounds(b)))
        for begin,end in zip(cuts,cuts[1:]):
            x,y=at(a,begin),at(b,begin);px,py=pcs(x),pcs(y);left,right=sorted(px-py),sorted(py-px)
            guide=bool(len(left)==len(right)==1 and len(px&py)>=2 and min((left[0]-right[0])%12,(right[0]-left[0])%12)<=2)
            result['fields'].append({'bars':[begin,end],'roots':[x['root'],y['root']],'basses':[bass(x),bass(y)],'types':[x['type'],y['type']],
                 'pcs':[sorted(px),sorted(py)],'same_root_bass':x['root']==y['root'] and bass(x)==bass(y),
                 'same_pcs':px==py,'one_voice_candidate':guide,'subset_candidate':px<py or py<px})
        f=result['fields']
        if all(x['same_root_bass'] and x['same_pcs'] for x in f):kind='same_base_chord_fields_only'
        elif all(x['same_root_bass'] and (x['same_pcs'] or x['one_voice_candidate']) for x in f):kind='single_colour_voice_candidate'
        elif all(x['same_root_bass'] for x in f):kind='shared_root_bass_schedule_colour_review'
        else:kind='different_harmonic_schedule_regular_entry_or_declared_mapping'
        result['structural_class']=kind
        return result
    output={'scope':'Static Z0 chord facts and clipped XY Voronoi adjacency; NO render, transition approval, or production topology change.',
            'inputs':{f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES},'catalog_templates':len(raw),'chord_types':len(types),'profiles':[]}
    pools={}
    for p in profiles:
        ids=p.get('score_pool',catalog['pools']['pop_rock' if p.get('base_strategy')=='pop_rock' else 'score'])
        pool=[]
        for i in ids:
            t=copy.deepcopy(raw[i]);override=next((x for x in p.get('score_overrides',[]) if x['template_id']==i),{})
            for k,v in override.items():
                if k!='template_id':t[k]=v
            pool.append(t)
        pools[p['id']]=pool
        by_id={x['id']:x for x in pool};nodes,edges,pairs,colocated=topology(pool)
        comparisons=[compare(by_id[a],by_id[b]) for a,b in pairs]
        output['profiles'].append({'id':p['id'],'name':p['name'],'templates':len(pool),'geometric_nodes':len(nodes),'geometric_edges':len(edges),
             'colocated_materials':colocated,'connected_xy_topology':True,'structural_classes':dict(collections.Counter(x['structural_class'] for x in comparisons)),
             'harmonic_periods':dict(collections.Counter(period(x) for x in pool)),
             'adjacent_pairs':comparisons})
    barry={x['id']:x for x in pools[1]}
    selected=[(30001,30002),(30002,30007),(30010,30026),(30010,30036),(30007,30034),(30029,30030),(30003,30004),(30004,30042),(30018,30001)]
    output['barry_selected']=[compare(barry[a],barry[b]) for a,b in selected]
    herrmann=load(FILES[4])
    output['component_counterexample']={
      'ids':[70051,70053],'base_chords':[raw[i]['chords'] for i in [70051,70053]],
      'actual_layer_bindings':[h for h in herrmann['harmonies'] if h['harmony'] in (70051,70053)],
      'conclusion':'Same base minor chord is NOT the same musical harmony; the separate upper components differ.'}
    output['dark_synth_register_counterexample']={
      'ids':[60017,60018],'base_chords':[raw[i]['chords'] for i in [60017,60018]],
      'voicings':[raw[i]['voicings'] for i in [60017,60018]],
      'conclusion':'Same pitch-class set is not identical authored register/held-voice intent.'}

    for r in output['barry_selected']:
        r['xy_voronoi_adjacent']=any(x['a']==r['a'] and x['b']==r['b'] or x['a']==r['b'] and x['b']==r['a'] for x in output['profiles'][1]['adjacent_pairs'])
    coverage=list(csv.DictReader((ROOT/'docs/development/4.0/barry-morph-p1/results/FIELD_MAP.csv').open()))
    output['accepted_prototype_spatial_coverage']={'scope':'existing measured map: X/Y 0..50 percent, 51x51 points per Z; a corridor count is not MIDI activity',
       'counts':{z:dict(collections.Counter(r['corridor'] for r in coverage if r['z']==z)) for z in sorted({r['z'] for r in coverage})}}
    # Mechanical facts used in the report, not assertions about musical quality.
    assert output['catalog_templates']==403 and len(profiles)==8
    assert next(r for r in output['barry_selected'] if r['a']==30001 and r['b']==30002)['structural_class']=='single_colour_voice_candidate'
    assert not next(r for r in output['barry_selected'] if r['a']==30029 and r['b']==30030)['fields'][1]['same_root_bass']
    return output
if __name__=='__main__':
    result=analyze();encoded=json.dumps(result,ensure_ascii=False,indent=2)+'\n';path=HERE/'STRUCTURAL_AUDIT.zip'
    summary=copy.deepcopy(result)
    for profile in summary['profiles']:
        profile['adjacent_material_pairs']=len(profile['adjacent_pairs']);del profile['adjacent_pairs']
    summary_encoded=json.dumps(summary,ensure_ascii=False,indent=2)+'\n'
    if '--check' in sys.argv:
        with zipfile.ZipFile(path) as archive:assert archive.read('STRUCTURAL_AUDIT.json').decode()==encoded,'analysis output drift'
        assert (HERE/'STRUCTURAL_SUMMARY.json').read_text()==summary_encoded
        print('Read-only audit reproducible; eight profile views, XY adjacency and selected chord facts checked.')
    else:
        with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as archive:
            entry=zipfile.ZipInfo('STRUCTURAL_AUDIT.json',date_time=(2026,12,5,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED;archive.writestr(entry,encoded)
        (HERE/'STRUCTURAL_SUMMARY.json').write_text(summary_encoded)
        print(json.dumps({p['name']:{'templates':p['templates'],'nodes':p['geometric_nodes'],'edges':p['geometric_edges'],'classes':p['structural_classes'],'periods':p['harmonic_periods']} for p in result['profiles']},ensure_ascii=False,indent=2))
        for r in result['barry_selected']:print(r['a'],r['b'],r['structural_class'],'neighbour',r['xy_voronoi_adjacent'])
