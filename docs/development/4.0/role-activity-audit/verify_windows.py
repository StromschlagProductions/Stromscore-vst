import sys,json,xml.etree.ElementTree as ET,hashlib,zipfile,importlib.util,subprocess,re
from pathlib import Path
repo=Path(__file__).resolve().parents[4];base=Path(sys.argv[1]);sha='9c4022c8ad35b89f8880366f41c42ef946633e46'
def single(pattern):
 values=list(base.glob(pattern));assert len(values)==1,(pattern,values);return values[0]
xml=single('checks/**/results.xml');root=ET.parse(xml).getroot();cases=root.findall('.//testcase');assert len(cases)==37,len(cases)
assert not root.findall('.//failure') and not root.findall('.//error') and not root.findall('.//skipped')
assert {'RoleReentry','ProcessorRoleReentry'}.issubset({t.attrib['name'] for t in cases})
inventory=json.loads(single('checks/**/tests.json').read_text(encoding='utf-8-sig'));assert len(inventory['tests'])==37
live=json.loads(single('checks/**/live-results.json').read_text(encoding='utf-8-sig'));assert live['passed'] and len(live['groups'])==9
recorded=single('checks/**/source-trees.txt').read_text(encoding='utf-8-sig').splitlines()
expected=subprocess.check_output(['git','rev-parse',sha,sha+':Source',sha+':data'],cwd=repo,text=True).splitlines();assert recorded==expected,(recorded,expected)
logs='\n'.join(p.read_text(encoding='utf-8-sig',errors='replace') for p in (base/'pluginval').rglob('*.txt'))
assert re.search(r'(?m)^SUCCESS\s*$',logs),logs[-500:]
assert not re.search(r'(?m)(FAILED!!|^\s*\*{3} FAILED|^\s*FAILURE\s*$|!!! Test \d+ failed)',logs)
package=single('package/Stromscore-v4.0-DEV-9c4022c-Windows-VST3.zip');provided=Path(str(package)+'.sha256').read_text(encoding='utf-8-sig').split()[0]
actual=hashlib.sha256(package.read_bytes()).hexdigest();assert actual==provided
spec=importlib.util.spec_from_file_location('release_check',repo/'scripts/validate_release.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.validate(package,'4.0')
with zipfile.ZipFile(package) as z:
 native=z.read('Stromscore.vst3/Contents/x86_64-win/Stromscore.vst3');assert b'4.0 DEV' in native or '4.0 DEV'.encode('utf-16le') in native
 result=dict(build_commit=sha,source_tree=expected[1],data_tree=expected[2],windows_tests=37,new_role_tests=['RoleReentry','ProcessorRoleReentry'],live_groups=9,pluginval='SUCCESS, Strictness 8 (workflow)',package=package.name,sha256=actual,zip_entries=z.namelist(),package_bytes=package.stat().st_size,dev_label=True,crc_x64_version_valid=True)
(base/'verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
