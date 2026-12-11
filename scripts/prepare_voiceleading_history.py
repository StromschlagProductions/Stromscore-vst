"""Preserve every original v1.9/voice-leading assertion at its feature epoch.

The original test and engine are unmodified git bytes. Current invariants run
separately against the current engine; later authorised musical developments
must not be judged against the obsolete v1.9 accompaniment/CC contract.
"""
from pathlib import Path
import hashlib,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
AFTER="3e961f670"
BEFORE="22be37ee755391f3651d7f5718c2e3d302c722ea"
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
files={name:subprocess.check_output(["git","show",AFTER+":Source/"+name],cwd=ROOT) for name in ("ScoreEngine.h","VoiceLeading.h")}
for name in ("VoiceLeadingTests.cpp","TestSupport.h"):
    files[name]=subprocess.check_output(["git","show",AFTER+":Tests/"+name],cwd=ROOT)
for name,data in files.items():(out/name).write_bytes(data)
(out/"PROVENANCE.json").write_text(json.dumps({
    "feature_after":subprocess.check_output(["git","rev-parse",AFTER],cwd=ROOT,text=True).strip(),
    "reference_before":BEFORE,"test_and_headers_unmodified":True,
    "sha256":{n:hashlib.sha256(b).hexdigest() for n,b in files.items()}
},indent=2)+"\n")
