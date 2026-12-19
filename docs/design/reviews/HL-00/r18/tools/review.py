from boards import *
def scene(k,prefix):
 r=load(k);s=k[0]
 def panel(n,seq,w,h,z,px=340,x=0,y=0):
  view(s+'-'+prefix+n,[(k,'poses/%03d'%i,a)for i,a in seq],w,h,z,px,x,y)
 panel('face',[(0,0),(0,47),(0,90),(93,0),(108,36)],215,277,r.I,348)
 panel('arm',[(0,0),(4,0),(6,0),(11,0),(11,155)],480,532,r.J-90,312,133)
 panel('leg',[(125,0),(133,22),(148,0),(148,89)],627,1024,486,315)
 panel('hand',[(60,0),(68,-45),(68,60),(68,91)],201,261,r.j['wrist.L'][2]-60,310,r.j['wrist.L'][0]-27,-45)
 panel('stand',[(0,a)for a in [0,45,90,180]],892,1860,902,410)
if __name__=='__main__':
 for k in ['Mz','Fz']:scene(k,sys.argv[1])
 flush('review')
