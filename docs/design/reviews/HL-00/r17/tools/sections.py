from compare import *
from PIL import Image,ImageDraw
palette=['#273D4C','#FFCF86','#D85B49','#62ABC7','#F9B94E','#E9AEAF','#FFE364','#FFFFFF']
def plate(s,name,descs,width,height):
 n=len(descs);res=610;scale=2*res/width
 img=Image.new('RGB',(2*res*n,2*round(res*height/width)),palette[0]);draw=ImageDraw.Draw(img)
 for i,(trial,cut,cx,cy) in enumerate(descs):
  d=work/(s+'z'+trial);r=load(d)
  h={'chest':r.joint-169,'abs':r.h+87,'eyes':r.eye,'knee':r.j['knee.L'][2],'leg':(r.h+r.j['knee.L'][2])*.5}[cut]
  def plot(v,t,col):
   if v[:,2].max()<h or v[:,2].min()>h:return
   for q in plane(v,t,h):
    pts=[((x-cx)*scale+(2*i+1)*res,(cy-y)*scale+img.height*.5) for x,y,z in q]
    if all(2*i*res<x<(2*i+2)*res for x,y in pts):draw.line(pts,fill=palette[col],width=8 if col==7 else 5)
  for _,p in sorted(r.parts.items(),key=lambda a:-a[1]['layer']):
   if p['op']>=0:plot(p['v'].reshape(-1,3),closed(*p['v'].shape[:2]),p['layer'])
  if (d/'bed.npz').exists():
   q=np.load(d/'bed.npz');plot(q['v'],q['t'],6)
  q=np.load(d/'rest.npz');plot(q['v'],q['t'],7)
  x=(2*i+1)*res;draw.line([(x-scale*25,img.height-25),(x+scale*25,img.height-25)],fill='white',width=6)
 img.resize((img.width//2,img.height//2),Image.Resampling.LANCZOS).save(out/'views'/(s+'-cut-'+name+'.png'))
for s in 'MF':
 plate(s,'body',[('','chest',0,-24),('','abs',0,0)],570,412)
 plate(s,'eyes',[('','eyes',0,0)],222,258)
 plate(s,'knee',[('','knee',0,0)],401,214)
 plate(s,'leg',[(n,'leg',0,0) for n in ['fit','thigh','']],473,254)
 plate(s,'waist',[(n,'abs',0,-23) for n in ['covered','low','lean']],502,421)
plate('F','bust',[(n,'chest',0,-19) for n in ['small','','large']],567,441)
