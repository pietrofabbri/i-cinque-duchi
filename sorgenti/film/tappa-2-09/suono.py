import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Due motivi quasi uguali, come i due nomi: una nota di meno e la melodia va altrove.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
f=I['foro'];corde(f+.6,fine('foro'),[-10,-3,2,4,2,-3,-5,-3],.12);passi(f+.8,f+PA['cicerone0'][0]-.5,.42,.12)
for i in range(3):put(eff,f+.2+i*3.6,fruscio(2.6,250,1400),.12)
c=I['caselle'];put(eff,c+.5,fruscio(.6,300,2200),.25);put(eff,c+PA['lettore0'][0]-.25,fruscio(.15,120,700),.4);put(mus,c+PA['lettore0'][0],corda(-8,2),.18);put(eff,c+PA['isabella0'][0]+.3,fruscio(.3,150,900),.35)
n=I['nomi']
for i,k in enumerate([-3,2,4,2]):put(mus,n+.5+i*.45,corda(k,2.4),.14)
for i,k in enumerate([-3,2,1]):put(mus,n+DUR['nomi']*.5+.2+i*.45,corda(k,2.4),.14)
corde(I['posta']+.4,fine('posta'),[-10,-3,1],.11)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
