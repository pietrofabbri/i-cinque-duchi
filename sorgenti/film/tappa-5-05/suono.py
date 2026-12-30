import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['fango']+.3,fine('fango'),[-3,4,1,9],.11)
corde(I['stanza']+.3,fine('stanza'),[-8,-2,3,6],.11);put(eff,I['stanza'],fruscio(DUR['stanza'],60,180),.12)
z=I['solitario'];a,b=PA['neumann1']
for i in range(7):put(eff,z+a-.3+i*.16,fruscio(.12,1500,5000),.20)
for i in range(12):put(mus,z+a+(b-a)*(.55+.037*i),corda([4,9,6,13,2,11,8,16,1,9,6,4][i],.9),.09)
f=I['fagioli'];a,b=PA['paggio1']
for i in range(26):put(eff,f+max(0,a-.2)+(b-a)*.92*(i/26+.02*((i*7)%3)),fruscio(.05,900,4200),.22)
corde(I['firma']+.2,fine('firma'),[4,9,8,4],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,9,13],.16)
chiudi()
