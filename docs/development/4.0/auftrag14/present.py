"""Present existing traces only. No rendering, product changes or MIDI recomposition."""
import csv, io, json, os, zipfile, hashlib
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR', '/tmp/transition14-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

base = Path(__file__).resolve().parent / 'validation'
summary = json.loads((base/'SUMMARY.json').read_text())
roles = ['LF','KF','LB','KB','AR','TU','ST','GS','HM']
raw = zipfile.ZipFile(base/'RAW_TRACES.zip')
def rows(name, suffix):
    return [{k:int(v) for k,v in r.items()} for r in csv.DictReader(io.StringIO(raw.read(name+'-'+suffix+'.csv').decode()))]
def gates(events):
    active, result = {}, []
    for e in events:
        if e['type']: continue
        key=e['channel'],e['note']
        if e['value']: active[key]=e
        else:
            start=active.pop(key)
            result.append(dict(start=start['sample']/48000,end=e['sample']/48000,output=start['output'],note=start['note'],velocity=start['value']))
    return result
def span_union(intervals,lo,hi):
    current=lo; total=longest=0
    for a,b in sorted((max(lo,a),min(hi,b)) for a,b in intervals if b>lo and a<hi):
        longest=max(longest,max(0,a-current));total+=max(0,b-max(a,current));current=max(current,b)
    return total,max(longest,max(0,hi-current))
def note(n): return ['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'][n%12]+str(n//12-1)
selected=['c01-g0','c02-g0','c02-g3','c03-g0','c05-g0','c06-g0','c06-g0-melody','c07-g0','c08-g0','c09-g0','c11-g0','c17-g0']
extra=[]; text=['# Konkrete ausgegebene Noten und rhythmische Einsätze','',
    'Quelle: unveränderte Engine 47ac36e, 100 BPM, 4/4, C als Transpositionsbasis. MIDI 60=C4. '
    'Zeitposition q in Viertelnoten ab Wiedergabebeginn; 1 q=0,6 s. Keine akustische Abnahme. '
    'Vorher/nachher meint hier denselben aktuellen Render vor/nach Materialwechsel, keinen implementierten A/B-Patch.','']
with PdfPages(base/'TRANSITION_TIMELINES.pdf') as pdf:
    for name in selected:
        rec=next(r for r in summary if r['case']==name)
        events=rows(name,'events'); ns=gates(events)
        r=next((r for r in rec['requests'] if 'adopt_sample' in r),rec['requests'][-1])
        req=r['sample']/48000; adopt=r.get('adopt_sample',r['sample'])/48000
        lo=max(0,req-2.4);hi=min(57.6,max(adopt+4.8,req+9.6))
        fig,axes=plt.subplots(4,1,figsize=(12,9),sharex=True,gridspec_kw={'height_ratios':[2.4,1.7,1.6,1.3]})
        for n in ns:
            if n['end']<=lo or n['start']>=hi:continue
            o=n['output']
            if o in (0,1,2,3):
                axes[0].plot([max(lo,n['start']),min(hi,n['end'])],[n['note'],n['note']],color=['#2265a2','#6b9fcd','#aa4325','#d28149'][o],lw=2)
                if lo<=n['start']<=hi: axes[0].plot(n['start'],n['note'],'|',color='black',ms=5)
            axes[1].plot([max(lo,n['start']),min(hi,n['end'])],[o,o],lw=3,alpha=.7)
        axes[0].set_ylabel('LF/KF blau; LB/KB braun\nMIDI-Tonhöhe; | = Note-on')
        axes[1].set_yticks(range(9),roles);axes[1].set_ylabel('Tatsächliche Notengates')
        for controller,color in ((1,'#a53d26'),(11,'#257c63')):
            cc=[e for e in events if e['type']==1 and e['channel']==1 and e['note']==controller and e['sample']/48000<=hi]
            axes[2].step([e['sample']/48000 for e in cc],[e['value'] for e in cc],where='post',label=f'LF Kanal 1: CC{controller}',color=color)
        axes[2].set_ylim(0,130);axes[2].legend(loc='lower left',fontsize=8);axes[2].set_ylabel('CC; keine Audio-Lautheit')
        state=rows(name,'states')
        for field,color in (('harmony','#245b8a'),('custom_id','#ab4728')):
            seq=[e for e in state if e['sample']/48000<=hi]
            ys=[(i, e[field]) for i,e in enumerate(seq)]
            changes=[(seq[i]['sample']/48000,value) for i,value in ys if i==0 or value!=seq[i-1][field]]
            for at,value in changes:
                if lo<=at<=hi:axes[3].text(at,.7 if field=='harmony' else .25,f'{field}={value}',rotation=20,fontsize=7,color=color)
        axes[3].set_ylim(0,1.2);axes[3].set_yticks([]);axes[3].set_xlabel('Zeit in Sekunden; Materialstand aus Block-Snapshots')
        for ax in axes:
            for entry in rec['requests']:
                ax.axvline(entry['sample']/48000,color='#d08a00',ls=':',lw=1)
            ax.axvline(adopt,color='#9d155b',ls='--',lw=1)
            ax.set_xlim(lo,hi);ax.grid(alpha=.2)
        axes[0].set_title(f'{name}: {rec["label"]} / {rec["grid"]}\nOrange: Anforderung; Magenta: Identitätsübernahme bzw. erste nachfolgende Harmonieänderung')
        fig.tight_layout();pdf.savefig(fig);plt.close(fig)
        total,gap=span_union([(n['start'],n['end']) for n in ns],req,adopt)
        metrics=dict(case=name,request_seconds=req,adoption_seconds=adopt,all_roles_longest_silent_gap_wait_seconds=gap,gate_union_wait_seconds=total,roles={})
        for o,role in enumerate(roles):
            sounding,silence=span_union([(n['start'],n['end']) for n in ns if n['output']==o],req,adopt)
            metrics['roles'][role]=dict(sounding_seconds=sounding,longest_silence_seconds=silence)
        extra.append(metrics)
        text += [f'## {name} – {rec["label"]}', '',
          f'Anforderung q={r["quarter"]:g}, beobachtete Übernahme/erste Harmonieänderung q={r.get("adopt_tick",r["tick"])/960:g}; Abstand {r.get("delay_seconds","nicht übernommen")} s.', '',
          f'Harmonie: {r.get("old_harmony_name")} → {r.get("new_harmony_name","keine")} .', '',
          'LF unmittelbar vorher: '+', '.join(f'{note(n)} ({n})' for n in r.get('before_lf',[]))+'.',
          'LF unmittelbar danach: '+', '.join(f'{note(n)} ({n})' for n in r.get('after_lf',[]))+'.',
          'Über die Grenze gehalten: '+', '.join(f'{n["output"]} {note(n["note"])}' for n in r.get('held_keys',[]))+'.',
          'Gleicher physischer Kanal/Ton mit OFF+ON: '+str(r.get('reattacked_keys',[]))+'.', '',
          'Tatsächliche Note-ons im Fenster ±2 q um die Übernahme; relative q, Ton, Velocity:', '',
          '| Rolle | Einsätze |','|---|---|']
        for o in range(9):
            hits=[f'{(e["sample"]/48000-adopt)/.6:+.3f}: {note(e["note"])} v{e["value"]}' for e in events if not e['type'] and e['value'] and e['output']==o and adopt-1.2<=e['sample']/48000<adopt+1.2]
            text.append('| '+roles[o]+' | '+('; '.join(hits) or '–')+' |')
        text += ['',f'Größte vollständige MIDI-Notenstille aller Rollen zwischen Anforderung und Übernahme: {gap:.3f} s. '
          'Einzelrollen dürfen dabei bewusst pausieren; eine Gate-Lücke ist kein Nachweis eines akustischen Lochs (externe Releases).','']
(base/'WAIT_GATES.json').write_text(json.dumps(extra,indent=2)+'\n')
(base/'EXAMPLES.md').write_text('\n'.join(text).rstrip()+'\n')
# No re-encoding: original generated SMFs are packaged unchanged with listening notes.
with zipfile.ZipFile(base/'MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted((base/'midi').iterdir()):z.write(f,f.name)
print('Presentation only: 12 trace figures, note examples, waiting gates and listening ZIP.')
