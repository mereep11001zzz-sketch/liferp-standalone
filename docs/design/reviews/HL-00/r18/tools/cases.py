from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from stage import *
for s in 'MF':
 clear()
 for i,q in enumerate(['r','t','s','','f','m']):
  k=s+'z'+q
  arm,o,aux,layer=make(k)
  layer.hide_render=layer.hide_viewport=q!=''
 write('people_'+s)
