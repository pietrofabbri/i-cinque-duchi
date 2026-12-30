import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['perso']+.3,fine('perso'),[1,3,6,2,5],.11)
put(eff,I['corsie'],fruscio(DUR['corsie'],90,340),.14);corde(I['corsie']+.3,fine('corsie'),[1,4,8,11],.10)
q=I['strade'];a,b=PA['pacchetto1']
for i,k in enumerate([.42,.50,.60,.74]):put(mus,q+a+(b-a)*k,corda([4,8,1,11][i],1.4),.14)
corde(I['indirizzo']+.3,fine('indirizzo'),[-8,1,4,8],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,11],.16)
chiudi()
