import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Venti note che sembrano tante: e' sempre la stessa. Il dado truccato batte sei colpi uguali.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['sala']+.6,fine('sala'),[-10,-3,2,4,6],.13);corde(I['accusa']+.3,fine('accusa'),[-8,-1,3,4],.11)
c,d=PA['lucrezia1'];z=I['venti']+c+(d-c)*.35
corde(I['venti']+.2,I['venti']+c,[-3,2],.10)
for i in range(20):put(mus,z+i*.055,corda(4,1.6),.05)
corde(I['venti']+d+.6,fine('venti'),[-10,-3,4],.12)
for i,q in enumerate([.45,.72,.95,1.12]):put(eff,I['fortuna']+q,fruscio(.06,700,2600),.34-.06*i)
corde(I['fortuna']+1.3,fine('fortuna'),[2,6,9],.11)
a,b=PA['isabella1'];z=I['dadi']+a
for i in range(18):put(eff,z+(b-a)*.55*i/18,fruscio(.05,700,2600),.13)
for i in range(6):put(mus,z+(b-a)*(.62+.05*i),corda(9,1.4),.08)
corde(z+(b-a),fine('dadi'),[-3,2],.12);corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
