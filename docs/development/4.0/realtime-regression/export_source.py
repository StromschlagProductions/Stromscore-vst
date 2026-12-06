from pathlib import Path
import subprocess,tarfile,io,sys
ref,directory=sys.argv[1:3];dest=Path(directory);dest.mkdir(exist_ok=True,parents=True)
with tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['git','archive',ref,'Source'])))as archive:
 for member in archive:
  path=Path(member.name);assert path.parts[0]=='Source' and not path.is_absolute() and '..'not in path.parts
  target=dest/path
  if member.isdir():target.mkdir(exist_ok=True,parents=True)
  else:
   assert member.isfile();target.parent.mkdir(exist_ok=True,parents=True);target.write_bytes(archive.extractfile(member).read())
print(subprocess.check_output(['git','rev-parse',ref+':Source'],text=True).strip())
