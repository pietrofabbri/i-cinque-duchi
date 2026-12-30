import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
for i,k in enumerate(['alfonsoii0','leonora0','alfonsoii1']):put(mus,I['senti']+PA[k][0]-.1,corda([1,4,8][i],1.8),.14)
corde(I['sedia']+.3,fine('sedia'),[-8,-1,3,6],.10);corde(I['nove']+.3,fine('nove'),[-8,-1,4,3],.09)
q=I['pezzi'];a,b=PA['leonora1'];w=b-a
for n,s in [(1,.18),(4,.36),(11,.54),(8,1.0)]:put(mus,q+a+w*s,corda(n,1.5),.14)
corde(I['firma']+.3,fine('firma'),[-8,-1,4,8],.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,11],.16)
chiudi()
