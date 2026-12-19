from cover import *
from concurrent.futures import ProcessPoolExecutor
def make(k):
 p=json.loads((base/'data/inputs.json').read_text())[k[1:]]
 r=Study(k,p);core(r)
 partial=k[1]=='p'
 if not partial:
  from limbs import appendages
  from head import head
  appendages(r);head(r)
 generate(r,partial)
 if not partial:
  if os.getenv("PRE"):return
  from face import finish
  finish(k)
if __name__=='__main__':
 with ProcessPoolExecutor(int(os.environ.get('JOBS',2))) as pool:list(pool.map(make,sys.argv[1:]))
