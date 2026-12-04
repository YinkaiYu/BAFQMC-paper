import numpy as np, sys,time
# For each path couple coarse and fine steps by summing the same two increments.
U=float(sys.argv[1]); L=int(sys.argv[2]); nb=int(sys.argv[3]); seed=int(sys.argv[4]); beta=4.; b=96
rng=np.random.default_rng(seed); I=np.eye(9)
P=np.kron(np.eye(3),np.ones((3,3))/3)-np.ones((9,9))/9
Q=np.ones((9,9))/9
def kinetic(l):
 q=np.exp(-3*beta/l)
 return (q*I+(1-q)*P+(q**3-q)*Q).astype(complex)
K=kinetic(L); J=kinetic(L//2)
def measure(M):
 A=I-M
 w=abs(np.linalg.det(A))**-2
 n=2*(np.trace(np.linalg.inv(A),axis1=1,axis2=2).real-9)
 return [w.mean(),(w*n).mean(),w.max()]
records=[]
for block in range(nb):
 F=np.broadcast_to(I,(b,9,9)).astype(complex).copy(); C=F.copy()
 for i in range(L//2):
  p=np.exp(1j*np.sqrt(2*beta*U/L)*rng.normal(size=(2,b,9,1)))
  F=K@(p[1]*(K@(p[0]*F))); C=J@(p[1]*p[0]*C)
 records.append(measure(F)+measure(np.exp(-4e-6)*F))
a=np.array(records); m=a.mean(0); v=m[1]/m[0]; vv=m[4]/m[3]
e=(a[:,1]-v*a[:,0])/m[0]; ee=(a[:,4]-vv*a[:,3])/m[3]
print(U,L,nb*b,'N',v,'se',e.std(ddof=1)/np.sqrt(nb),'coarse',vv,'diff',v-vv,'diffse',(e-ee).std(ddof=1)/np.sqrt(nb),'maxw',a[:,2].max(),flush=True)
