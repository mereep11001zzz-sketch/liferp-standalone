from sections import *
def plates(k):
 r=load(k);s=k[0];d=r.root
 z=902;I=r.I;slots=[]
 for stage in range(1,4):
  pieces={}
  for n,(l,role,_,_,v) in r.m.items():
   if role<0 or not(l<=stage or stage==3 and l in [4,5]):continue
   color={1:3,2:4,3:6,4:5,5:1}[l]
   parts,faces=pieces.setdefault(color,([],[]))
   faces.append(tri(*v.shape[:2])+sum(map(len,parts)));parts.append(v.reshape(-1,3))
  pack={}
  for m,(parts,faces) in pieces.items():pack.update({'v'+str(m):np.vstack(parts),'t'+str(m):np.vstack(faces)})
  np.savez(d/('layer%d.npz'%stage),**pack);slots.append((k,'layer%d'%stage,15))
 slots.append((k,'skin',15));view(s+'-layers',slots,878,1860,z,606)
 for title,w,h,x,y,level in [('shoulder',481,504,93,0,r.J-132),('head',226,285,0,0,I),('lower',402,688,49,0,r.H-274),('hand',207,252,r.j['wrist.L'][0],-57,r.j['wrist.L'][2]-54),('foot',333,302,0,-53,114)]:
  view(s+'-inside-'+title,[(a,b,55 if title in ['hand','foot'] else c)for a,b,c in slots],w,h,level,449,x,y)
 view(s+'-ear',[(k,'skin',a)for a in [80,117,155]],146,192,I-22,440,42,6)
 for a in [0,43,90,180]:
  view(s+'-'+str(a),[(k,'skin',a)],900,1860,z,920)
 view(s+'-relight',[(k,'skin',a)for a in [0,43,90,180]],900,1860,z,442,light=1.98)
 view(s+'-portrait',[(k,'skin',a)for a in [0,43,90,180]],260,344,I-19,570)
 view(s+'-grip',[(k,'poses/%03d'%i,a)for a in [-55,35]for i in [60,64,68,78]],204,257,r.j['wrist.L'][2]-62,330,r.j['wrist.L'][0]-34,-52)
 old=os.environ.get('PREVIOUS')
 if old:
  view(s+'-previous',[(b,n,a)for a in [0,48,90]for b,n in [(str(Path(old)/k),'portrait'),(k,'skin')]],896,1860,z,390)
 for a in [0,48,155]:
  view(s+'-reach'+str(a),[(k,'poses/%03d'%i,a)for i in [0,4,6,11,15,19]],528,528,r.J-63,373,134)
 for a in [0,79]:
  view(s+'-support'+str(a),[(k,'poses/%03d'%i,a)for i in [120,125,133,144,148,159]],709,1140,531,340)
 board([k],['eye','chest','abs','knee','foot'],s+'-cuts.png')
 save(base/('data/'+k+'-anatomy.json'),json.loads((d/'guide.json').read_text()))
def bodies():
 for s in 'MF':
  for a in [0,90,156]:
   view(s+'-people'+str(a),[(s+'z'+q,'skin',a)for q in ['r','t','s','','f','m']],895,1960,938,447)
 view('overview',[(k,'skin',0)for k in ['Mz','Fz']],900,1860,902,705)
 view('four',[(k,'skin',i)for i in [0,90,180,43]for k in ['Mz','Fz']],900,1860,902,358)
if __name__=='__main__':
 for k in sys.argv[1:]:plates(k)
 bodies();flush('display')
