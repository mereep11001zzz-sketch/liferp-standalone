from field import *
import subprocess
root=out/'views';jobs=[];movies=[]
for s in 'MF':
 h=90*(s=='F')
 for a in [0,40,90,145,180]:
  for old,code in [(True,'whole'),(False,'front')]:
   if not old:continue
   jobs.append([str(root/f'body-{s}-{a}'),[[s+'13',1,a,0,0,839,0],[s+'base','@1',a,0,0,839,0]],910,1860,686])
   jobs.append([str(root/f'face-{s}-{a}'),[[s+'13',1,a,0,0,1584-h,0],[s+'base','@1',a,0,0,1584-h,0]],268,291,685])
 for f in (158,174,188,208,214,226):
  jobs.append([str(root/f'expression-{s}-{f}'),[[s+'base','@'+str(f),a,0,0,1581-h,0] for a in [0,43,90]],246,300,546])
 for k,a,x,y,z,b,c in [('feet',45,0,-55,104,609,285),('heels',140,0,-35,100,625,280),('back',140,0,0,1190-h,752,780),('hip',45,0,0,813-h*.6,605,630),('knees',33,0,0,500-h*.4,589,479)]:
  jobs.append([str(root/f'{k}-{s}'),[[s+'13',1,a,x,y,z,-16 if k=='feet' else 0],[s+'base','@1',a,x,y,z,-16 if k=='feet' else 0]],b,c,632])
 for f in (1,90,116,158,174,188,208,214,276,308,340,420,444,468,492,536,544,554,574,596,698,706,768):
  if f in (158,174,188,208,214):a,x,y,z,b,c=34,0,0,1556-h,167,148
  elif f in (276,308,340):a,x,y,z,b,c=-37,311-29*(s=='F'),-30,756-52*(s=='F'),237,248
  elif f in (544,554,574,536):a,x,y,z,b,c=42,0,40,582,722,734
  elif f==492:a,x,y,z,b,c=36,0,-20,634,715,786
  elif f in (420,444):a,x,y,z,b,c=0,0,0,865,1085,1790
  elif f==768:a,x,y,z,b,c=66,291,-373,1632-h,635,579
  else:a,x,y,z,b,c=34,0,0,1255-h,688,640
  jobs.append([str(root/f'light-{s}-{f}'),[[s+'base','@'+str(f),a,x,y,z,0]],b,c,600,1.92])
 for f in (276,308,340,380):
  jobs.append([str(root/f'hand-{s}-{f}'),[[s+'base','@'+str(f),a,x*(313-29*(s=='F')),-52 if f==380 else -33,766-51*(s=='F'),0] for x,a in [(1,-56),(1,0),(1,76),(-1,53)]],251,275,406])
for f in [1,90,116,158,208,214,420,468,492,544,554,596]:
 face=f in (158,208,214)
 poses=[]
 for s in 'MF':
  for i in 'AB':
   z=(1580-90*(s=='F')+(-63 if i=='A' else 71)) if face else 899
   poses.append([s+i,'@'+str(f),38 if face else (58 if f!=420 else 0),0,0,z,0])
 jobs.append([str(root/f'people-{f}'),poses,270 if face else 1280,306 if face else 2130,493])
def clip(label,seq,func,width,height,pixels):
 folder=w/label;folder.mkdir(exist_ok=True)
 for ix,f in enumerate(seq):
  movies.append([str(folder/('%04d'%ix)),func(f),width,height,pixels])
def both(f,a,hz,y=0,delta=0,x=0,tilt=0):
 return [[s+'base','@'+str(f),a,x,y,hz-delta*(s=='F'),tilt] for s in 'MF']
clip('01-arm',range(69,148,2),lambda f:both(f,32,1260,delta=84),759,630,490)
clip('02-face',range(150,227,2),lambda f:both(f,33,1569,delta=90),216,251,486)
clip('03-hands',list(range(230,261,2))+list(range(264,295,2))+list(range(296,327,2))+list(range(328,359,2))+list(range(364,401,2)),lambda f:[[s+'base','@'+str(f),-43 if f<328 else -20,311-29*(s=='F'),-43,771-52*(s=='F'),0] for s in 'MF'],267,277,484)
clip('04-support',[i for a in (410,434,458,482) for i in range(a,a+23,2)],lambda f:both(f,0 if f<458 else 52,845),1150,1852,524)
clip('05-seat',range(510,613,2),lambda f:both(f,74,834,0),1110,1860,510)
clip('06-response',range(510,613,2),lambda f:[['Fbase','@'+str(n),40,0,-55,1045,0] for n in (f,f+120)],727,767,540)
clip('07-reach',range(740,799,2),lambda f:both(f,75,915,-210),1090,1990,505)
write(w/'still.json',jobs);write(w/'films.json',movies)
if 'encode' in sys.argv:
 for d in sorted(set(Path(item[0]).parent for item in movies)):
  subprocess.run([os.environ['HLFF'],'-y','-loglevel','error','-framerate','10','-i',str(d/'%04d.png'),'-an','-pix_fmt','yuv420p','-c:v','libx264','-crf','14','-movflags','+faststart',str(out/'motion'/(d.name+'.mp4'))],check=True)
