"""Build only an offline experiment; Source/data remain byte-identical."""
from pathlib import Path
import subprocess,sys,hashlib,json
here=Path(__file__).resolve().parent;repo=here.parents[3];work=Path(sys.argv[1]);work.mkdir(parents=True,exist_ok=True);headers=work/'headers'
subprocess.run([sys.executable,str(repo/'Tests/ExecutionFixtures.py'),str(headers)],check=True)
changes={
 'HarmonyProfilePools.generated.h': [('inline constexpr auto profileScore1=', 'inline auto profileScore1=')],
 'HarmonyPreferences.generated.h': [('inline constexpr std::array<TemplatePreference,','inline std::array<TemplatePreference,'),('inline constexpr float harmonicPreference','inline float harmonicPreference')],
 'DevelopmentAdapter.h': [('{return s.automaticDevelopment?s.policy.material.movementRetention:std::min(kKeepRatio,keepRatio(s));}', '{return s.automaticDevelopment&&s.profile==composition::ProfileId::johnBarry&&barryAuditRetention>=0?barryAuditRetention:(s.automaticDevelopment?s.policy.material.movementRetention:std::min(kKeepRatio,keepRatio(s)));}')]
}
for name,replacements in changes.items():
 p=headers/name;s=p.read_text()
 for a,b in replacements:assert s.count(a)==1,(name,a);s=s.replace(a,b)
 p.write_text(s)
subprocess.run(['/usr/bin/c++','-std=c++17','-O2','-I'+str(headers),str(here/'probe.cpp'),'-o',str(work/'probe')],check=True)
print(work/'probe')

# Independent reference: unmodified production headers, no catalogue mutation.
reference=work/'reference-headers'
subprocess.run([sys.executable,str(repo/'Tests/ExecutionFixtures.py'),str(reference)],check=True)
s=(here/'probe.cpp').read_text();a=s.index('static void configure');b=s.index('static void applyRetention');s=s[:a]+'static void configure(int){}\n'+s[b:];(work/'reference-probe.cpp').write_text(s)
subprocess.run(['/usr/bin/c++','-std=c++17','-O2','-I'+str(reference),str(work/'reference-probe.cpp'),'-o',str(work/'reference')],check=True)
