import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
put(eff,I['lanterna'],fruscio(1.8,30,150),.6);corde(I['lanterna']+1.2,fine('lanterna'),[-8,-4,-1],.11)
corde(I['rampa']+.3,fine('rampa'),[-8,-1,2,6,9],.11);put(eff,I['rampa'],fruscio(DUR['rampa'],150,600),.05)
o=I['orbita'];a,b=PA['korolev1']
for i in range(10):put(mus,o+a+(b-a)*i/9,corda([6,9,13,18,13][i%5],1.0),.09)
corde(I['giri']+.3,fine('giri'),[13,9,6,2],.10)
w=I['onda'];a,b=PA['leonora0']
for i in range(10):put(mus,w+a+(b-a)*.62*i/10,corda([4,11][i%2],1.2),.15*.82**i)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,6,9,13],.16)
chiudi()
