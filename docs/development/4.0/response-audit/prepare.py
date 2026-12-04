"""Read-only historical header snapshots; ablations exist only under /tmp."""
import argparse,subprocess,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('revision');p.add_argument('destination',type=Path);p.add_argument('--ablation',default='none');a=p.parse_args()
repo=Path(__file__).resolve().parents[4];a.destination.mkdir(parents=True,exist_ok=True)
files=subprocess.check_output(['git','ls-tree','-r','--name-only',a.revision,'Source'],cwd=repo,text=True).splitlines()
for name in files:
 if not name.endswith('.h'):continue
 text=subprocess.check_output(['git','show',a.revision+':'+name],cwd=repo).decode('utf-8-sig')
 if name=='Source/ScoreEngine.h':
  needle='class Generator\n{\npublic:';assert needle in text
  text=text.replace(needle,'class Generator\n{\n    friend struct ExecutionTestAccess;\npublic:',1)
  if a.ablation=='entry_off':
   needle='if(entry&&harmonicPlan.valid&&!authored)';assert needle in text
   text=text.replace(needle,'if(false&&entry&&harmonicPlan.valid&&!authored)')
  if a.ablation=='lf_rearticulate':
   needle='if (! existing || (! sameStep && ! extendOnly && !heldPedal))';assert needle in text
   text=text.replace(needle,'if (! existing || (! sameStep && ! extendOnly && !heldPedal) || (existing&&!sameStep&&o==OutPadLong))')
  if a.ablation=='same_id':
   needle='const int previous=current;\n        current = interpretationPick(s,k*7+3);'
   assert needle in text
   text=text.replace(needle,needle+'\n        if(current==previous)return false;')
  if a.ablation=='clock':
   needle='const int previous=current;\n        current = interpretationPick(s,k*7+3);';assert needle in text
   text='#include <iostream>\n'+text.replace(needle,needle+'\n        if(current==previous)std::cout<<"D,"<<time.value<<\',\'<<int(W().id)<<\'\\n\';')
 if name=='Source/CompositionCore.h' and a.ablation=='anchors':
  needle='previous = in.preservePad ? in.pad';assert needle in text
  text=text.replace(needle,'previous = (in.preservePad||(!in.binding.required.n&&!in.binding.preferred.n)) ? in.pad')
 if name=='Source/ScoreEngine.h' and a.ablation=='anchors':
  text=text.replace('if(entry&&harmonicPlan.valid&&!authored)','if(false&&entry&&harmonicPlan.valid&&!authored)')
 out=a.destination/Path(name).relative_to('Source');out.parent.mkdir(parents=True,exist_ok=True);out.write_text(text)
engine=(a.destination/'ScoreEngine.h').read_text()
features=dict(style='inline void selectStyle(' in engine,auto='bool automaticDevelopment=' in engine,
 density='float density =' in engine,custom='bool customField=' in engine,development=(a.destination/'DevelopmentAdapter.h').exists())
(a.destination/'AuditFeatures.h').write_text('\n'.join('#define AUDIT_'+k.upper()+' '+str(int(v)) for k,v in features.items())+'\n')
(a.destination/'SNAPSHOT.json').write_text(json.dumps(dict(revision=a.revision,ablation=a.ablation,features=features),indent=2)+'\n')
