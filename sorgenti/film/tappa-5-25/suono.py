import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
put(eff,I['fontana'],fruscio(DUR['fontana'],900,4200),.05);corde(I['fontana']+.3,fine('fontana'),[1,6,8,4],.11)
for i in range(16):put(eff,I['topo']+(i+.5)*DUR['topo']/16,fruscio(.04,1200,4200),.16)
corde(I['topo']+.3,fine('topo'),[1,3,6,2,5],.10)
a,b=PA['shannon1']
for i in range(8):put(mus,I['dritto']+a*.5+(i+.5)*(b-a)*.62/8,corda([1,4,6,8,11,13,16,18][i],1.0),.11)
corde(I['tubi']+.3,fine('tubi'),[-8,1,4,8],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
