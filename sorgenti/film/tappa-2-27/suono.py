import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# L'elenco scorre con piccoli scatti; sulla riga giusta un accordo si ferma. Il SE ha due note: una bassa, una alta.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['vitale']+.6,fine('vitale'),[-10,-6,-3,2,4,6],.13);corde(I['ordine']+.3,fine('ordine'),[-8,-1,3,4],.11)
a,b=PA['isabella0'];z=I['cerca']+a;l=b-a
for i in range(10):put(eff,z+l*(.20+.05*i),fruscio(.06,900,3400),.15)
for n in(2,6,9):put(mus,z+l*.78,corda(n,2.6),.10)
corde(z+l+.8,fine('cerca'),[-3,2,4],.11);corde(I['dubbio']+.3,fine('dubbio'),[-8,-1,3],.11)
a,b=PA['giustiniano1'];z=I['se']+a;l=b-a
put(mus,z+l*.2,corda(-3,2.4),.14);put(mus,z+l*.65,corda(6,2.4),.14);corde(z+l+.1,fine('se'),[2,9],.12)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
