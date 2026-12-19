"""Verify all downloaded payload files including actual LFS bytes. Run from the review folder's parent."""
import csv,sys,hashlib
from pathlib import Path
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
index=Path(__file__).parent/'files.csv'
rows=list(csv.DictReader(index.open(encoding='utf8')))
assert len(set(r['path'] for r in rows))==len(rows)
for row in rows:
 p=base/row['path']
 assert p.resolve().is_relative_to(base.resolve()) and p.is_file(),p
 assert p.stat().st_size==int(row['bytes']),p
 with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 assert h==row['sha256'],p
print('OK',len(rows),sum(int(row['bytes']) for row in rows),'bytes')
