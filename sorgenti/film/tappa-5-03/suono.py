import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['telo']+.3,fine('telo'),[-1,4,6,11],.11)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['stanza']+.3,fine('stanza'),[-8,-1,3,8,6],.11)
c=I['curva'];a,b=PA['newton1'];d,e=PA['newton2']
for q,n in((a,16),(a+(b-a)*.5,11),(b-.9,8),(d,8),(d+(e-d)*.4,4)):put(mus,c+q,corda(n,2.4),.15)
k=I['storto'];a,b=PA['newton3']
for i,n in enumerate((4,5,8,13,18)):put(mus,k+a+(b-a)*(.35+.14*i),corda(n,1.6),.12)
r=I['riga'];a=PA['leonora1'][0]
for q in(.3,1.2,2.0):put(eff,r+a+q,fruscio(.35,1800,5200),.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,11],.16)
chiudi()
