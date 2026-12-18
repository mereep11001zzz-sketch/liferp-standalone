import os,bpy,sys
from pathlib import Path
root=Path(bpy.data.filepath).parent
if root.name=='pilot':root=root.parent
os.environ['HLW']=os.environ['HL13']=str(root)
sys.path.insert(0,str(root/'tools'))
for k in ('field','native'):sys.modules.pop(k,None)
import native
native.rebuild()
