import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Musica quasi assente: corde singole e lunghe. Nelle scene del 1938, del carcere e della lapide solo note basse, poi silenzio.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,3.4),v)
corde(I['soglia']+.6,fine('soglia'),[-9,-2,3,-4],.17);passi(fine('soglia')-1.1,fine('soglia')-.1,.45,.09)
a,b=PA['narra1']
for i,n in enumerate((3,7,10)):put(mus,I['lettere']+a+(b-a)*(0,.36,.72)[i],corda(n,3),.17)
corde(I['tredici']+.5,fine('tredici'),[-9,-2,3,5,7],.15)
penna(I['decreto']+.4,fine('decreto')-1.2,.07);put(eff,fine('decreto')-1.35,tonfo(.35),.4);corde(I['decreto']+.5,fine('decreto'),[-12,-5,0],.15)
n=int(DUR['spagna']*SR);s=np.arange(n)/SR;put(eff,I['spagna'],rum(DUR['spagna'],120,700)[:n]*(.55+.45*np.sin(2*np.pi*.17*s))*inv(n,1,1),.10);corde(I['spagna']+.5,fine('spagna'),[-9,-6,-2,-7,-9],.17)
D_=DUR['ghetto'];put(eff,I['ghetto']+D_*.28,rum(D_*.5,60,260)*inv(int(D_*.5*SR),.4,.3)[:int(D_*.5*SR)],.13);put(eff,I['ghetto']+D_*.80,tonfo(.8),.8);corde(I['ghetto']+.3,fine('ghetto'),[-12,-11],.17)
corde(I['scuola']+.4,fine('scuola'),[-14,-9],.15)
passi(I['carcere']+.2,fine('carcere')-.3,.63,.11);corde(I['carcere']+.5,fine('carcere'),[-16,-14],.15)
put(mus,I['nomi']+.3,corda(-12,3.4),.15)
corde(I['esce']+.7,fine('esce'),[-9,-2,3],.16);put(eff,I['titolo'],fruscio(.8,150,1200),.25);corde(I['titolo']+.6,I['titolo']+2.4,[-9,-2,3],.18)
chiudi()
