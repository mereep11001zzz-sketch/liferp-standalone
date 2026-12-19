from forms import *
from trunk import trunk
from limbs import limbs
from head import skull
from cover import bake
def form(key,**changes):
 r=Model(key[0],**changes)
 trunk(r);limbs(r);skull(r)
 return r
def build(key):
 p=json.loads((out/'data/cases.json').read_text())[key[1:].removeprefix('z')]
 bake(form(key,**p),key,3.5,key[1:] in ['','a','b','z','zdeep','zd'])
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(max_workers=int(os.environ.get('JOBS','2'))) as pool:list(pool.map(build,sys.argv[1:]))
