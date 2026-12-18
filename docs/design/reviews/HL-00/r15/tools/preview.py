from display import *
def plan():
 jobs=[]
 for s in 'MF':
  h=1503 if s=='F' else 1593;J=h-204;E=459 if s=='F' else 487
  for zone,seq,width,H,center,cy,angle in [('eye',[1,158,174,208,214],196,155,h-27,-71,12),('jaw',[1,158,188,214],263,269,h-15,-5,57),('knee',[1,492,544],477,492,E-11,-97,87),('arm',[1,90,116],788,510,J-118,0,36)]:
   for cut in ([5] if zone=='eye' else [1,3,5]):
    items=[]
    for f in seq:
     name=stage(s,f,cut,{'eye':'head','jaw':'head','knee':'legs','arm':'chest'}[zone])
     items.append((s,name))
    jobs.append(plate(s+zone+str(cut),items,width,H,center,angle,348,cy))
 return jobs
if __name__=='__main__':(w/'draft.json').write_text(json.dumps(plan()))
