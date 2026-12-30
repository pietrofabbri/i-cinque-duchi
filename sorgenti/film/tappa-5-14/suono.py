import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['conta']+.3,fine('conta'),[-1,2,6,2],.11)
corde(I['studio']+.3,fine('studio'),[-8,-3,-1,4],.11)
for k in range(int(DUR['studio'])):put(eff,I['studio']+k+.2,fruscio(.03,1800,5200),.12)
s=I['sei'];a,b=PA['church1']
for i,n in enumerate((6,3,10,5,16,8,4,1,-3)):put(mus,s+a+(b-a)*.42*i/9,corda(n,.9),.12)
for i in range(18):put(mus,s+a+(b-a)*(.48+.03*i),corda([3,8,6,11,9,14,12,17,13,18,16,11,13,8,10,5,3,-1][i],.7),.09)
corde(I['regola']+.3,fine('regola'),[4,-1,-5],.12)
corde(I['firma']+.2,fine('firma'),[-1,4],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-5,-1,2,6],.16)
chiudi()
