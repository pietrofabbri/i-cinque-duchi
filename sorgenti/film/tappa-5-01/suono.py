import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
T5=[-8,-1,4,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['nave']+.4,fine('nave'),T5+[-1],.12)
put(eff,I['duca']+PA['alfonsoii1'][1]-.1,fruscio(1.3,40,160),.5)
s=I['legge'];a,b=PA['lettore0'];corde(s+a+.3,fine('legge'),[4,7,11,16,11],.11);put(eff,s+a+.6,fruscio(1.2,900,3800),.10)
corde(I['aula']+.3,fine('aula'),[-5,2,6,9],.11)
p=I['piano']
for i,n in enumerate((4,8,11,16)):put(mus,p+.2+i*.16,corda(n,2.0),.13)
c=I['conto'];a,b=PA['fermi2']
for q,n in((.0,-8),(.36,-5),(.62,-1)):put(mus,c+a+(b-a)*q,corda(n,2.4),.14)
put(mus,c+PA['fermi3'][0],corda(4,3.0),.16)
r=I['riga'];a=PA['leonora0'][0]
for k in(.4,1.3,2.1):put(eff,r+a+k,fruscio(.35,1800,5200),.12)
corde(I['mattina']+.2,fine('mattina'),[4,2,-1,-8],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,11],.17)
chiudi()
