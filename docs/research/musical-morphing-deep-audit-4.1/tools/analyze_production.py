from pathlib import Path
import json,gzip,csv,collections,bisect
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-morphing-deep-audit-4.1';relations=json.loads((D/'evidence/RELATIONS.json').read_text());apps={r['corridor']:r for r in relations};families={f['id']:f for f in json.loads((R/'data/harmony/transitions.json').read_text())['families']}
rows=[];transitions=[];usage=collections.defaultdict(lambda:dict(cases=set(),states=set(),layerEvidence=0,sequenceEvidence=0,groupEvidence=0,stockEvidence=0,notesNearChange=0));examples={}
for case in json.loads((D/'CASES.json').read_text()):
 p=D/'recordings'/case['id'];eventfile=p/'diagnostic/events.csv.gz';statefile=p/'focused/states.jsonl.gz'if(p/'focused/states.jsonl.gz').exists()else p/'diagnostic/states.jsonl.gz'
 if not eventfile.exists()or not statefile.exists():continue
 cfg=case['config'];spq=cfg['sr']*60/cfg['bpm'];duration=cfg['bars']*4*spq
 with gzip.open(eventfile,'rt')as f:events=[tuple(map(int,(r['sample'],r['status'],r['note'],r['value'])))for r in csv.DictReader(f)]
 with gzip.open(statefile,'rt')as f:states=[json.loads(line)for line in f]
 notes=[];ons=collections.defaultdict(collections.deque);cc=collections.defaultdict(list);unmatched=[];counts=[0]*16
 for sample,status,note,value in events:
  ch=status&15;t=status&240
  if t==144 and value:ons[(ch,note)].append((sample,value));counts[ch]+=1
  elif t==128 or(t==144 and not value):
   if ons[(ch,note)]:a,v=ons[(ch,note)].popleft();notes.append(dict(begin=a,end=sample,channel=ch+1,note=note,velocity=v))
   else:unmatched.append((sample,ch,note))
  elif t==176:cc[(ch,note)].append((sample,value))
 gates=[];gaps=[]
 for channel in range(1,10):
  spans=sorted((n['begin'],n['end'])for n in notes if n['channel']==channel and n['end']>n['begin']);merged=[]
  for a,b in spans:
   if merged and a<=merged[-1][1]:merged[-1][1]=max(b,merged[-1][1])
   else:merged.append([a,b])
  gates.append(round(sum(b-a for a,b in merged)/max(1,duration),5));gaps.append(round(max([a-merged[i-1][1]for i,(a,b)in enumerate(merged)if i]+[0])/spq,4))
 zero=[n for n in notes if n['end']==n['begin']];morphchanges=0;motifholds=0;motifchanges=0;sequencecarry=0;commonholds=0;reattacks=0;stylefamilies=set();statesObserved=set();prior=None
 for state in states:
  cid=state['corridor']if state['morph']else 0
  if cid:
   u=usage[cid];u['cases'].add(case['id']);u['states'].add((state['stock'],state['bass']));stylefamilies.add(cid);statesObserved.add((cid,state['stock'],state['bass']));fam=families[apps[cid]['family']]
   if fam.get('layer_states'):
    selected=fam['layer_states'][min(state['stock'],len(fam['layer_states'])-1)]
    desired=selected['sources']
    if selected['group'] and state['layerGroup']==selected['group'] and any(n['materialKind']==8 and state['layers'][n['output']]['source']==n['materialId']and state['layers'][n['output']]['admitted']for n in state['claims']):u['groupEvidence']+=1
    for o,source in enumerate(desired):
     if source and state['layers'][o]['source']==source and state['layers'][o]['admitted'] and any(n['output']==o and n['layer'] and n['materialId']==source for n in state['claims']):u['layerEvidence']+=1
   if fam.get('sequence_states'):
    desired=fam['sequence_states'][min(state['stock'],len(fam['sequence_states'])-1)]
    for o,name in enumerate(['bass','arp','counter']):
     source=desired[name]
     if source and state['sequences'][o]['source']==source and any(n['materialId']==source and n['materialKind']==9 for n in state['claims']):u['sequenceEvidence']+=1
   if fam.get('stock_styles')or fam.get('bass_cells'):u['stockEvidence']+=sum(n['materialKind']in [1,2,7]for n in state['claims'])
  key=lambda s:(s['morph'],s['corridor'],s['stock'],s['bass'],s['customRelation'],s['customHarmonic'],s['harmony'],s.get('type'))
  if prior and key(prior)!=key(state):
   at=state['sample'];near=[e for e in events if at<=e[0]<at+cfg['block']];nowOns=[e for e in near if e[1]&240==144 and e[3]>0]
   held=[n for n in notes if n['channel']in [1,3]and n['begin']<at and n['end']>=at+cfg['block']];commonholds+=len(held)
   re=[(n,e)for n in notes if n['end']>=at and n['end']<at+cfg['block'] and n['channel']in [1,3]for e in nowOns if (e[1]&15)+1==n['channel']and e[2]==n['note']and e[0]==n['end']];reattacks+=len(re)
   previousIDs=[v['identity']for v in prior['voices']];currentIDs=[v['identity']for v in state['voices']]
   motifholds+=sum(a==b and a!='0'for a,b in zip(previousIDs,currentIDs));motifchanges+=sum(a!=b and a!='0'and b!='0'for a,b in zip(previousIDs,currentIDs))
   carry=[i for i,(a,b)in enumerate(zip(prior['sequences'],state['sequences']))if a['source']and a==b];sequencecarry+=len(carry)
   item=dict(case=case['id'],q=state['q'],sample=at,xy=[state['x'],state['y']],z=state['z'],before=key(prior),after=key(state),oldOrigin=prior['wendungTime'],newOrigin=state['wendungTime'],held=[(n['channel'],n['note'],round((n['end']-n['begin'])/spq,3))for n in held],reattacks=[(n['channel'],n['note'])for n,e in re],noteOns=[(e[0],(e[1]&15)+1,e[2],e[3])for e in nowOns],motifs=[previousIDs,currentIDs],sequenceCarries=carry)
   transitions.append(item);morphchanges+=1
   if cid:usage[cid]['notesNearChange']+=len(nowOns)
  prior=state
 maxcc=max([abs(b[1]-a[1])for vs in cc.values()for a,b in zip(vs,vs[1:])]+[0])
 row=dict(id=case['id'],style=cfg['style'],notes=counts[:9],gate=gates,longest_internal_gap_q=gaps,transitions=morphchanges,corridors=sorted(stylefamilies),states=len(statesObserved),held_carriers_at_changes=commonholds,same_sample_rearticulations=reattacks,motif_identity_preserved=motifholds,motif_identity_changed=motifchanges,sequence_phase_preserved=sequencecarry,zero_gates=len(zero),zero_gate_roles=dict(collections.Counter(n['channel']for n in zero)),unmatched_offs=len(unmatched),hanging=sum(len(v)for v in ons.values()),cc_messages=sum(len(v)for v in cc.values()),max_adjacent_cc_step=maxcc,custom_relations=sorted({s['customRelation']for s in states if s['customRelation']!='0'}),custom_harmonic_states=sum(s['customHarmonic']for s in states))
 rows.append(row)
 if case['id']in ['relation-minor_colour_reference','relation-tonic_motion_reference','s2-diagonal','s3-diagonal','s6-diagonal','CUSTOM-Referenz-nodes-field','CUSTOM-Mix8-nodes-field','effective-minor_colour_reference','effective-tonic_motion_reference','CUSTOM-colour-prepared','CUSTOM-colour-unprepared']:examples[case['id']]=dict(input=cfg,notes=notes,zero=zero,transitions=[t for t in transitions if t['case']==case['id']])
 print(case['id'],len(notes),len(stylefamilies),flush=True)
for v in usage.values():v['cases']=sorted(v['cases']);v['states']=sorted(v['states'])
(D/'evidence/PRODUCTION_METRICS.json').write_text(json.dumps(rows,indent=2)+'\n');(D/'evidence/RELATION_USAGE.json').write_text(json.dumps(usage,indent=2)+'\n');(D/'evidence/TRANSITIONS.json').write_text(json.dumps(transitions,indent=2)+'\n');(D/'evidence/MUSICAL_EXAMPLES.json').write_text(json.dumps(examples,indent=2)+'\n')
summary=dict(cases=len(rows),relations_visited=len(usage),families_visited=len({apps[c]['family']for c in usage}),total_note_ons=sum(sum(r['notes'])for r in rows),total_transitions=sum(r['transitions']for r in rows),hanging=sum(r['hanging']for r in rows),unmatched_offs=sum(r['unmatched_offs']for r in rows),zero_gates=sum(r['zero_gates']for r in rows),by_style={str(s):dict(cases=len([r for r in rows if r['style']==s]),relations=sorted({c for r in rows if r['style']==s for c in r['corridors']}),notes=sum(sum(r['notes'])for r in rows if r['style']==s),holds=sum(r['held_carriers_at_changes']for r in rows if r['style']==s),motifs_preserved=sum(r['motif_identity_preserved']for r in rows if r['style']==s),sequence_carry=sum(r['sequence_phase_preserved']for r in rows if r['style']==s))for s in range(12)})
(D/'evidence/SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');print(summary)
