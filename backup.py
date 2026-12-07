import argparse, shutil, datetime
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('source'); p.add_argument('destination'); a=p.parse_args()
s=Path(a.source).resolve(); d=Path(a.destination).resolve()
if not s.is_dir() or d==s or s in d.parents or d in s.parents: p.error('Choose separate source and destination directories')
d.mkdir(parents=True,exist_ok=True)
out=d/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
shutil.copytree(s,out,symlinks=True)
print(out)
