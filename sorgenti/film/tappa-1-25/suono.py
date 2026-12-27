import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Un liuto calmo in casa del poeta; di notte solo la Macchia che striscia sulla carta; poi la caccia non riparte.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['casa']+.4,fine('casa'),[-13,-8,-4,-1,-6,-1],.15)
corde(I['canti']+.3,fine('canti'),[-8,-4,-6,-13],.12);put(eff,I['canti']+.2,fruscio(.5,900,4200),.14)
n=I['notte'];corde(n+.3,fine('notte'),[-20,-15],.12);put(eff,n+.7,fruscio(1.9,120,700),.32);put(eff,n+2.7,fruscio(1.2,900,3600),.22);put(eff,n+4.2,fruscio(.8,150,900),.26);put(eff,n+4.6,goccia(.5),.6)
m=I['mattina'];corde(m+.3,fine('mattina'),[-8,-3,-9],.13)
corde(I['falsi']+.4,fine('falsi'),[-13,-9,-6,-1],.12);corde(I['registro']+.3,fine('registro'),[-8,-4],.12);b=I['registro']+PA['paggio1'][1];penna(b-.1,min(b+.8,fine('registro')),.12)
v=I['versioni'];corde(v+.4,fine('versioni'),[-8,-4,-1,-6,-3,1,-4,-1,3],.12)
for i in range(3):put(eff,v+.5+1.4*i,fruscio(.45,700,3200),.20)
corde(I['missione']+.3,fine('missione'),[-13,-8,-4,-1],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
