from field import *
if __name__=='__main__':
 folder=Path(sys.argv[1]);part=sys.argv[2];step=float(sys.argv[3])
 r=load(folder)
 v,t=generate(r,part,step)
 np.savez(folder/'outer.npz',v=v,t=t)
 print(part,len(v),len(t))
